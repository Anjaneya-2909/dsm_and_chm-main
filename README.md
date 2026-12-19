# DSM Explorer

A lean web app that renders a **Dependency Structure Matrix** for a codebase.
Point it at a folder of codebases (one subfolder each), pick one from the
dropdown, and read its internal dependency structure as a scale-to-fit matrix:
triangular = layered, red squares = cycles.

## Architecture (two frozen contracts, pluggable ends)

```
languages ──► Normalized Graph ──► methods ──► View Payload ──► renderers
(extractors)    (graph.py)        (analyzers)                   (index.html)
```

- **extractors.py** / **ts_extractors.py** — `EXTRACTORS` registry keyed by file
  extension. Python uses the stdlib `ast`; JavaScript, Java, and C++ use
  tree-sitter. Add a language = one `extract(files, root)` fn + `@register`.
- **analyzers.py** — `ANALYZERS` registry keyed by method id. `dsm` is the first.
  Add a method = one fn + `@register`; it auto-appears in the dropdown.
- **index.html** — `RENDERERS` keyed by `view`. The frontend never references
  "DSM"; it renders whatever `view` the payload names.

## Languages

| Language | Parser | Dependency source |
|---|---|---|
| Python | stdlib `ast` | `import` / `from … import`, relative imports, submodule vs symbol |
| JavaScript | tree-sitter | ES `import`/`export … from`, `require()`, dynamic `import()` |
| Java | tree-sitter | `import x.y.Z;`, wildcard `import x.y.*;`, `import static …` |
| C++ | tree-sitter | `#include "…"` (internal); `#include <…>` treated as external |

All four edge sets are import/include-level (not full call graphs). Sample
codebases for each live under `codebases/`.

## Endpoints

| Endpoint | Returns |
|---|---|
| `GET /list` | codebase folder names |
| `GET /methods` | registered analyzers `[{id,label,view}]` |
| `GET /analyze?folder=X&method=dsm` | the View Payload |
| `GET /` | the single-page app |

## Run with Docker

```bash
docker compose up --build
# open http://localhost:8000
```

Codebases live in `./codebases` (mounted to `/codebases`). Drop in a new
subfolder and it appears in the dropdown — no rebuild.

## Run locally (no Docker)

```bash
pip install -r requirements.txt
cd app
CODEBASES_ROOT=../codebases uvicorn main:app --reload
# open http://localhost:8000
```

## Pattern warnings

The DSM method also flags the code-structure patterns from the original article
(`patterns.py`). The header shows an issue count; clicking it opens a panel, and
clicking a finding highlights the implicated cells on the matrix.

| Pattern | Detection | Severity |
|---|---|---|
| Dependency cycle | SCC with >2 members | high |
| Mutual dependency | SCC of exactly 2 (A ↔ B) | medium |
| Too many responsibilities (god) | high fan-out (depends on many) | medium |
| Central coupler | high fan-in **and** fan-out | high |
| Popular element | high fan-in (used by many) | info |
| Layered (clean) | zero cycles | good |

Degree thresholds are statistical outliers (`mean + 2σ`) with an absolute floor
(`patterns.FAN_FLOOR`), so small codebases aren't flagged like monoliths.

## Legend

- **blue** — A depends on B (lower-left)
- **green** — A is used by B (upper-right)
- **dark** — mutual (A ↔ B)
- **red square** — dependency cycle (strongly connected component)
- **more saturated cell** — stronger coupling (more imported symbols)
