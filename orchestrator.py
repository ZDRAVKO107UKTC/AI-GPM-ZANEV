# -*- coding: utf-8 -*-
"""Оркестраторът — мозъкът на компанията.

Върви по фазите от roster.PHASES. Агентите в една фаза работят паралелно
(до MAX_PARALLEL нишки). Между фазите се сглобяват "контекстни пакети"
(spec, design_brief, data_model, codebase, inventory), които следващите
агенти получават — така отделите се координират, вместо да работят слепи.

run_org() е генератор: yield-ва събития (NDJSON), които сървърът праща на
браузъра в реално време.
"""
import os
import re
import queue
import shutil
import zipfile
from concurrent.futures import ThreadPoolExecutor

import config
import roster
from ollama_client import chat, chat_stream, check_ollama

CORE_CODE_FILES = {"index.html", "style.css", "script.js", "app.py", "requirements.txt", "schema.sql"}

_FENCE_RE = re.compile(r"^```[a-zA-Z0-9_+\-./]*\s*\n(.*)\n```\s*$", re.DOTALL)


# ---------------------------------------------------------------------------
# Помощни — парсване и запис
# ---------------------------------------------------------------------------
def _strip_fences(text):
    m = _FENCE_RE.match(text.strip())
    return m.group(1) if m else text


def _safe_path(name):
    name = name.strip().replace("\\", "/").lstrip("/")
    parts = [p for p in name.split("/") if p not in ("", ".", "..")]
    return "/".join(parts)


def _clean_filename(name):
    name = (name or "").strip()
    if not name:
        return ""
    name = name.splitlines()[0].strip()
    name = name.removeprefix("###FILE:").strip()
    name = re.sub(r"\s*###\s*$", "", name)
    name = name.strip("`\"'")
    name = re.sub(r"^```[a-zA-Z0-9_+\-./]*\s*", "", name)
    name = re.sub(r"\s*```$", "", name)
    return name


def parse_files(text):
    out = {}
    lines = (text or "").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("###FILE:"):
            name = _safe_path(_clean_filename(stripped))
            i += 1
            content_lines = []
            while i < len(lines) and lines[i].strip() != "###END###":
                content_lines.append(lines[i])
                i += 1
            if name:
                out[name] = _strip_fences("\n".join(content_lines)).strip() + "\n"
        else:
            i += 1
    return out


def _write(proj_dir, rel, content):
    path = os.path.join(proj_dir, rel)
    os.makedirs(os.path.dirname(path) or proj_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def _trunc(text, n):
    text = text or ""
    return text if len(text) <= n else text[:n] + "\n…(съкратено)…"


def _first_line(text):
    for ln in (text or "").splitlines():
        ln = ln.strip().lstrip("#").strip()
        if ln:
            return ln[:160]
    return "(готово)"


# ---------------------------------------------------------------------------
# Контекст за един агент
# ---------------------------------------------------------------------------
def _build_messages(agent, brief, bundles, outputs):
    parts = [brief]
    for need in agent.get("needs", []):
        if need.startswith("out:"):
            other = outputs.get(need[4:], "")
            if other:
                parts.append(f"### Изход от колега ({need[4:]}):\n{_trunc(other, 2500)}")
        elif need in bundles and bundles[need]:
            label = {
                "spec": "Спецификация на проекта",
                "design_brief": "Дизайн насоки",
                "data_model": "Модел на данните",
                "codebase": "Текущ код на проекта",
                "inventory": "Налични файлове в проекта",
            }.get(need, need)
            parts.append(f"### {label}:\n{_trunc(bundles[need], 3500)}")
    system = (
        f"Ти си {agent['name']} — {agent['role']} в софтуерна компания, която прави "
        f"уебсайтове за студентски дипломни работи. Отговаряй на български.\n"
        f"Твоята задача: {agent['task']}"
    )
    if agent["produces"] == "files":
        system += roster.FILE_FORMAT
    else:
        system += "\n\nВърни само съдържанието на документа в Markdown (без ограждения)."
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": "\n\n".join(parts)},
    ]


def _out_format(agent):
    """Инструкцията за формат на изхода според типа продукт на агента."""
    if agent["produces"] == "files":
        return roster.FILE_FORMAT
    return "\n\nВърни само финалния документ в Markdown (без ограждения)."


# ---------------------------------------------------------------------------
# Ансамбъл — няколко модела отговарят, съдия слива най-доброто
# ---------------------------------------------------------------------------
def _judge_messages(agent, base_messages, candidates):
    listing = "\n\n".join(
        f"=== ВАРИАНТ {i + 1} (модел {m}) ===\n{_trunc(t, 4000)}"
        for i, (m, t) in enumerate(candidates))
    system = (
        "Ти си старши технически редактор. Получаваш няколко варианта на един и същ "
        "резултат, изготвени от различни модели. Слей най-доброто от всички в ЕДИН "
        "финален, консистентен и пълен вариант — без да коментираш и без да обясняваш "
        "избора си. Върни само крайния резултат." + _out_format(agent))
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": base_messages[1]["content"] + "\n\n" + listing},
    ]


# ---------------------------------------------------------------------------
# Итеративно подобрение — ревю и поправка
# ---------------------------------------------------------------------------
def _review_messages(agent, text):
    system = (
        "Ти си взискателен ревюър. Прегледай резултата на колега за грешки, липси, "
        "несъответствия и възможни подобрения. Дай кратък списък с КОНКРЕТНИ проблеми и "
        "препоръки на български. Не преписвай целия резултат.")
    user = f"Задача на колегата: {agent['task']}\n\nНеговият резултат:\n{_trunc(text, 6000)}"
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]


def _revise_messages(agent, base_messages, text, review):
    return list(base_messages) + [
        {"role": "assistant", "content": text},
        {"role": "user", "content": (
            "Ето ревю на твоя резултат:\n" + review +
            "\n\nПоправи описаните проблеми и върни ПЪЛНИЯ резултат отново в същия формат.")},
    ]


# ---------------------------------------------------------------------------
# Главната оркестрация
# ---------------------------------------------------------------------------
def run_org(project_id, topic, requirements, options=None):
    options = options or {}
    overrides = options.get("overrides") or {}
    default_model = options.get("default_model")
    ensemble_models = options.get("ensemble_models") or []
    judge_model = options.get("judge_model") or config.JUDGE_MODEL
    review_model = options.get("review_model") or config.REVIEW_MODEL
    try:
        refine_rounds = int(options.get("refine_rounds", config.REFINE_ROUNDS))
    except (TypeError, ValueError):
        refine_rounds = config.REFINE_ROUNDS

    # Кои модели са реално инсталирани — за адаптивния „Wild" избор по отдел.
    _ok, _msg, _installed = check_ollama()
    available = set(_installed)

    proj_dir = os.path.join(config.OUTPUT_DIR, project_id)
    if os.path.exists(proj_dir):
        shutil.rmtree(proj_dir)
    os.makedirs(proj_dir, exist_ok=True)

    brief = (f"Тема на дипломната работа: {topic}\n"
             f"Изисквания: {requirements or '(няма допълнителни)'}")

    bundles = {}                 # агрегирани контексти между фазите
    outputs = {}                 # id -> пълен текст
    code_files = {}              # име -> съдържание (за codebase пакета)
    inventory = []               # списък с всички записани файлове

    q = queue.Queue()

    def stream_to_tail(agent_id, messages, model, temperature):
        """Стриймва отговор и праща 'жив' преглед в опашката; връща пълния текст."""
        parts, emitted = [], 0
        for chunk in chat_stream(messages, model=model, temperature=temperature):
            parts.append(chunk)
            buf = "".join(parts)
            if len(buf) - emitted >= 110:        # тротлинг на "живия" преглед
                emitted = len(buf)
                q.put({"type": "agent_tail", "id": agent_id,
                       "text": buf[-90:].replace("\n", " ")})
        return "".join(parts)

    def worker(agent_id):
        agent = roster.AGENTS[agent_id]
        try:
            q.put({"type": "agent_start", "id": agent_id})
            model = roster.resolve_model(agent_id, agent, overrides, default_model, available)
            q.put({"type": "agent_model", "id": agent_id, "model": model})
            messages = _build_messages(agent, brief, bundles, outputs)
            temp = agent.get("temp")

            # --- 1) генериране: ансамбъл (ако е включен) или единичен модел ---
            if agent.get("ensemble") and len(ensemble_models) >= 2:
                q.put({"type": "info", "id": agent_id,
                       "message": f"{agent['name']}: ансамбъл от {len(ensemble_models)} модела."})
                candidates = []
                for m in ensemble_models:
                    q.put({"type": "agent_tail", "id": agent_id, "text": f"⚙ вариант: {m}…"})
                    candidates.append((m, chat(messages, model=m, temperature=temp)))
                q.put({"type": "agent_tail", "id": agent_id, "text": f"⚖ съдия ({judge_model}) слива…"})
                text = stream_to_tail(agent_id, _judge_messages(agent, messages, candidates),
                                      judge_model, 0.2)
            else:
                text = stream_to_tail(agent_id, messages, model, temp)

            # --- 2) итеративно подобрение: ревю → поправка (само за флагнати агенти) ---
            if agent.get("refine") and refine_rounds > 0:
                for r in range(refine_rounds):
                    q.put({"type": "info", "id": agent_id,
                           "message": f"{agent['name']}: ревю кръг {r + 1}/{refine_rounds} ({review_model})."})
                    review = chat(_review_messages(agent, text), model=review_model, temperature=0.2)
                    q.put({"type": "agent_tail", "id": agent_id, "text": "✎ поправя след ревю…"})
                    text = stream_to_tail(agent_id, _revise_messages(agent, messages, text, review),
                                          model, temp)

            outputs[agent_id] = text

            produced = []
            if agent["produces"] == "files":
                parsed = parse_files(text)
                if not parsed:                        # моделът не спази формата
                    parsed = {f"raw/{agent_id}.txt": text}
                    q.put({"type": "warning", "id": agent_id,
                           "message": f"{agent['name']}: изходът не беше във формат за файлове — запазен суров."})
                for name, content in parsed.items():
                    _write(proj_dir, name, content)
                    inventory.append(name)
                    produced.append(name)
                    if os.path.basename(name) in CORE_CODE_FILES:
                        code_files[os.path.basename(name)] = content
            else:
                _write(proj_dir, agent["out"], text + "\n")
                inventory.append(agent["out"])
                produced.append(agent["out"])

            q.put({"type": "agent_done", "id": agent_id, "model": model,
                   "summary": _first_line(text), "files": produced,
                   "output": _trunc(text, 6000)})
        except Exception as e:  # noqa: BLE001
            q.put({"type": "agent_error", "id": agent_id, "message": str(e)})

    def run_phase(agent_ids, max_workers):
        workers = max_workers or config.MAX_PARALLEL
        with ThreadPoolExecutor(max_workers=workers) as ex:
            for aid in agent_ids:
                ex.submit(worker, aid)
            done = 0
            while done < len(agent_ids):
                ev = q.get()
                yield ev
                if ev["type"] in ("agent_done", "agent_error"):
                    done += 1

    # ---- старт ----
    yield {"type": "meta", "total": roster.TOTAL_AGENTS, "phases": len(roster.PHASES)}
    yield {"type": "system", "message": f"Компанията започва работа по: {topic}"}

    for idx, (pname, mw, ids) in enumerate(roster.PHASES):
        yield {"type": "phase", "index": idx, "name": pname, "count": len(ids)}
        yield from run_phase(ids, mw)

        # ---- сглобяване на контекст за следващите фази ----
        if pname == "Ръководство":
            bundles["spec"] = "\n\n".join(
                outputs.get(k, "") for k in ("cto", "pm", "architect"))
        elif pname == "Анализ и дизайн":
            bundles["design_brief"] = "\n\n".join(
                outputs.get(k, "") for k in ("ui_designer", "design_system", "ux_lead"))
        elif pname == "Модел на данните":
            bundles["data_model"] = outputs.get("db_architect", "")
        elif pname == "Разработка":
            bundles["codebase"] = "\n\n".join(
                f"--- {n} ---\n{_trunc(c, 1800)}" for n, c in code_files.items()) or "(няма)"
        # инвентарът се обновява динамично
        bundles["inventory"] = "\n".join(sorted(set(inventory))) or "(още няма)"

    # ---- сглобяване на DOCUMENTATION.md от главите на дипломната ----
    chapters = ["docs/00-uvod.md", "docs/10-teoria.md",
                "docs/20-tehnicheska.md", "docs/30-rakovodstvo.md"]
    doc_parts = [f"# Дипломна работа: {topic}\n"]
    for ch in chapters:
        p = os.path.join(proj_dir, ch)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                doc_parts.append(f.read().strip())
    _write(proj_dir, "DOCUMENTATION.md", "\n\n---\n\n".join(doc_parts) + "\n")
    inventory.append("DOCUMENTATION.md")
    yield {"type": "assembled", "file": "DOCUMENTATION.md",
           "message": "Документацията на дипломната е сглобена от 4-те глави."}

    # ---- опаковане ----
    zip_path = os.path.join(config.OUTPUT_DIR, f"{project_id}.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _d, files in os.walk(proj_dir):
            for fn in files:
                full = os.path.join(root, fn)
                z.write(full, os.path.relpath(full, proj_dir))

    tree = sorted(os.path.relpath(os.path.join(r, f), proj_dir)
                  for r, _d, fs in os.walk(proj_dir) for f in fs)
    yield {"type": "done", "project_id": project_id,
           "file_count": len(tree), "tree": tree,
           "download": f"/api/download/{project_id}"}
