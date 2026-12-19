"""Codebase discovery + folder validation.

CODEBASES_ROOT holds one subfolder per codebase. The same scan powers the
dropdown (/list) and the security check in /analyze: the `folder` query param
is untrusted URL input, so we resolve it and confirm it is a direct child of
the root before touching the filesystem (blocks ../ traversal).
"""
import os
from pathlib import Path

ROOT = Path(os.environ.get("CODEBASES_ROOT", "codebases")).resolve()


def list_codebases() -> list[str]:
    if not ROOT.is_dir():
        return []
    return sorted(
        p.name for p in ROOT.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )


def resolve_codebase(folder: str) -> Path | None:
    if not folder:
        return None
    target = (ROOT / folder).resolve()
    if target.parent == ROOT and target.is_dir():
        return target
    return None
