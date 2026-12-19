"""API layer — three data-driven endpoints + the single-page frontend.

  GET /list      -> codebase names           (dropdown #1)
  GET /methods   -> registered analyzers      (dropdown #2, not hardcoded)
  GET /analyze   -> View Payload for ?folder=&method=
  GET /          -> the single-page app

The router contains no DSM- or Python-specific logic; it only orchestrates the
discovery / extraction / analysis registries.
"""
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

import analyzers
import discovery
import extractors

app = FastAPI(title="DSM Explorer")
STATIC = Path(__file__).parent / "static"


@app.get("/list")
def list_codebases():
    return {"codebases": discovery.list_codebases()}


@app.get("/methods")
def list_methods():
    return {"methods": analyzers.methods()}


@app.get("/analyze")
def analyze(folder: str = Query(...), method: str = Query("dsm")):
    target = discovery.resolve_codebase(folder)
    if target is None:
        raise HTTPException(status_code=404, detail="unknown codebase")
    if method not in analyzers.ANALYZERS:          # untrusted param -> default, never crash
        method = "dsm"
    graph = extractors.build_graph(target)
    return {"codebase": folder, "method": method, **analyzers.run(method, graph, target)}


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")
