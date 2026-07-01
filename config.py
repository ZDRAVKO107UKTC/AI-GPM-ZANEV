# -*- coding: utf-8 -*-
"""Конфигурация. Всичко се override-ва през environment променливи (виж README)."""
import json
import os

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")

# Модел по подразбиране за екипа. Препоръка за код: qwen2.5-coder. По-лек: llama3.1 / qwen3:8b.
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder")

REQUEST_TIMEOUT = int(os.environ.get("OLLAMA_TIMEOUT", "900"))
TEMPERATURE = float(os.environ.get("OLLAMA_TEMPERATURE", "0.45"))

# Колко агента да работят ЕДНОВРЕМЕННО. На един локален GPU реалната
# паралелност е ограничена — 3–4 е разумно. Сложи 1 за най-малко натоварване.
MAX_PARALLEL = int(os.environ.get("MAX_PARALLEL", "4"))

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", os.path.join(os.path.dirname(__file__), "generated"))


# ---------------------------------------------------------------------------
# Множество модели — различни LLM-и за различни отдели/агенти
# ---------------------------------------------------------------------------
def _parse_json_env(name):
    """Чете env променлива като JSON обект. Празно/невалидно -> {}."""
    raw = os.environ.get(name, "").strip()
    if not raw:
        return {}
    try:
        val = json.loads(raw)
        return val if isinstance(val, dict) else {}
    except (ValueError, TypeError):
        return {}


def _parse_list_env(name):
    """Чете env променлива като списък, разделен със запетаи. Празно -> []."""
    raw = os.environ.get(name, "").strip()
    return [x.strip() for x in raw.split(",") if x.strip()] if raw else []


# Модели по отдел, напр. OLLAMA_DEPT_MODELS='{"Frontend":"qwen2.5-coder","Документация":"llama3.1"}'
DEPT_MODELS = _parse_json_env("OLLAMA_DEPT_MODELS")

# „Wild" режим: когато нищо не е избрано изрично, всеки отдел автоматично ползва
# най-силния МОДЕЛ, който е инсталиран за него (виж roster.SUGGESTED_DEPT_MODELS).
# Изключи с AUTO_BEST=0, за да ползваш само MODEL навсякъде.
AUTO_BEST = os.environ.get("AUTO_BEST", "1").strip().lower() not in ("0", "false", "no", "")

# ---------------------------------------------------------------------------
# Ансамбъл режим — няколко модела отговарят на една задача, съдия избира/слива
# ---------------------------------------------------------------------------
# напр. OLLAMA_ENSEMBLE="qwen2.5-coder,llama3.1,deepseek-coder"
ENSEMBLE_MODELS = _parse_list_env("OLLAMA_ENSEMBLE")
# Моделът-съдия, който слива най-доброто от ансамбъла. По подразбиране = MODEL.
JUDGE_MODEL = os.environ.get("OLLAMA_JUDGE_MODEL", "").strip() or MODEL

# ---------------------------------------------------------------------------
# Итеративно подобрение — ревю → поправка за кодовите агенти
# ---------------------------------------------------------------------------
# Колко кръга ревю+поправка да минат кодовите лийдове (0 = изключено).
REFINE_ROUNDS = int(os.environ.get("REFINE_ROUNDS", "1"))
# Моделът-рецензент за ревюто. По подразбиране = JUDGE_MODEL.
REVIEW_MODEL = os.environ.get("OLLAMA_REVIEW_MODEL", "").strip() or JUDGE_MODEL
