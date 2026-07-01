# -*- coding: utf-8 -*-
"""FastAPI сървър за 40-агентната компания."""
import json
import os
import uuid
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse, Response, StreamingResponse
from pydantic import BaseModel

import config
import roster
from orchestrator import run_org
from ollama_client import check_ollama

app = FastAPI(title="Дипломна Софтуерна Компания")
BASE_DIR = Path(__file__).resolve().parent
os.makedirs(config.OUTPUT_DIR, exist_ok=True)


class GenerateRequest(BaseModel):
    topic: str
    requirements: str = ""
    default_model: str | None = None          # моделът по подразбиране за всички
    dept_models: dict = {}                      # {отдел: модел}
    agent_models: dict = {}                     # {agent_id: модел}
    ensemble_models: list = []                  # модели за ансамбъл режим
    judge_model: str | None = None             # съдия за ансамбъла
    review_model: str | None = None            # рецензент за подобренията
    refine_rounds: int | None = None           # кръгове ревю+поправка


@app.get("/", response_class=HTMLResponse)
def index():
    for path in (BASE_DIR / "index.html", BASE_DIR / "static" / "index.html"):
        if path.exists():
            return path.read_text(encoding="utf-8")
    return HTMLResponse("<h1>Index file not found</h1>", status_code=500)


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/api/health")
def health():
    available, message, models = check_ollama()
    has_model = any(config.MODEL.split(":")[0] in m for m in models)

    # роли по отдели в реда на DEPT_ORDER
    depts = []
    for dept in roster.DEPT_ORDER:
        members = [
            {"id": aid, "name": a["name"], "role": a["role"]}
            for aid, a in roster.AGENTS.items() if a["dept"] == dept
        ]
        depts.append({"name": dept, "emoji": roster.DEPT_EMOJI.get(dept, ""), "members": members})

    return {
        "ollama": available, "message": message,
        "model": config.MODEL, "model_installed": has_model, "models": models,
        "max_parallel": config.MAX_PARALLEL,
        "total": roster.TOTAL_AGENTS,
        "total_depts": roster.TOTAL_DEPTS,
        "departments": depts,
        "phases": [{"name": p[0], "count": len(p[2])} for p in roster.PHASES],
        # настройки по подразбиране за множеството модели (UI ги предзарежда)
        "dept_models": config.DEPT_MODELS,
        "ensemble_models": config.ENSEMBLE_MODELS,
        "judge_model": config.JUDGE_MODEL,
        "review_model": config.REVIEW_MODEL,
        "refine_rounds": config.REFINE_ROUNDS,
        # „Wild" пресет — препоръчителни модели по отдел (списъци по предпочитание)
        "auto_best": config.AUTO_BEST,
        "suggested_dept_models": roster.SUGGESTED_DEPT_MODELS,
        "suggested_ensemble": roster.SUGGESTED_ENSEMBLE,
        "suggested_judge": roster.SUGGESTED_JUDGE,
    }


@app.post("/api/generate")
def generate(req: GenerateRequest):
    project_id = uuid.uuid4().hex[:8]

    options = {
        "default_model": req.default_model,
        "overrides": {
            "default": req.default_model,
            "depts": req.dept_models,
            "agents": req.agent_models,
        },
        "ensemble_models": req.ensemble_models,
        "judge_model": req.judge_model,
        "review_model": req.review_model,
        "refine_rounds": req.refine_rounds,
    }

    def stream():
        try:
            for event in run_org(project_id, req.topic.strip(), req.requirements.strip(), options):
                yield json.dumps(event, ensure_ascii=False) + "\n"
        except Exception as e:  # noqa: BLE001
            yield json.dumps({"type": "error", "message": str(e)}, ensure_ascii=False) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson")


@app.get("/api/download/{project_id}")
def download(project_id: str):
    safe = "".join(c for c in project_id if c.isalnum())
    zip_path = os.path.join(config.OUTPUT_DIR, f"{safe}.zip")
    if not os.path.exists(zip_path):
        return {"error": "Проектът не е намерен."}
    return FileResponse(zip_path, filename=f"diplomna-{safe}.zip", media_type="application/zip")


if __name__ == "__main__":
    import uvicorn
    print("\n  Дипломна Софтуерна Компания (40 агента) -> http://localhost:8000\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)
