"""Extraction layer — language-agnostic via a registry.

The core (`build_graph`) knows nothing about any language. It groups files by
extension, dispatches each group to its registered extractor, and merges the
results. Adding a language = write one `extract(files, root) -> Graph` function
and `@register(".ext")` it. Nothing else in the system changes.

Python is implemented with the stdlib `ast` (zero dependencies). Other
languages would plug in here the same way (e.g. tree-sitter for Java/C++/JS).
"""
import ast
from pathlib import Path

from graph import Graph, Node

# extension -> extractor(files: list[Path], root: Path) -> Graph
EXTRACTORS: dict[str, callable] = {}


def register(*exts: str):
    def deco(fn):
        for e in exts:
            EXTRACTORS[e] = fn
        return fn
    return deco


def build_graph(root: Path) -> Graph:
    graph = Graph()
    by_fn: dict[callable, list[Path]] = {}
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXTRACTORS:
            continue
        rel = p.relative_to(root)
        if any(part.startswith(".") or part == "__pycache__" for part in rel.parts):
            continue
        by_fn.setdefault(EXTRACTORS[p.suffix], []).append(p)
    for fn, files in by_fn.items():
        graph.merge(fn(files, root))
    return graph


# --------------------------------------------------------------------------- #
# Python extractor
# --------------------------------------------------------------------------- #

def _module_name(path: Path, root: Path) -> str:
    rel = path.relative_to(root).with_suffix("")
    parts = list(rel.parts)
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def _resolve_dotted(name: str, modmap: dict) -> str | None:
    """Longest internal prefix of a dotted name (import a.b.c)."""
    parts = name.split(".")
    while parts:
        cand = ".".join(parts)
        if cand in modmap:
            return cand
        parts.pop()
    return None


def _relative_base(mod: str, is_pkg: bool, level: int) -> list[str] | None:
    """Absolute base package for a relative import (from ..x import y)."""
    pkg = mod if is_pkg else ".".join(mod.split(".")[:-1])
    parts = pkg.split(".") if pkg else []
    up = level - 1
    if up > len(parts):
        return None
    return parts[: len(parts) - up]


def _imports(node, mod: str, is_pkg: bool, modmap: dict) -> list[tuple[str, int]]:
    out: list[tuple[str, int]] = []
    if isinstance(node, ast.Import):
        for a in node.names:
            tgt = _resolve_dotted(a.name, modmap)
            if tgt:
                out.append((tgt, 1))
    elif isinstance(node, ast.ImportFrom):
        if node.level and node.level > 0:           # relative import
            base_parts = _relative_base(mod, is_pkg, node.level)
            if base_parts is None:
                return out
            if node.module:
                base_parts = base_parts + node.module.split(".")
            base = ".".join(base_parts)
        else:                                        # absolute: from a.b import ...
            base = node.module or ""
        base_internal = base in modmap
        for a in node.names:
            if a.name == "*":
                if base_internal:
                    out.append((base, 1))
                continue
            sub = (base + "." + a.name) if base else a.name
            if sub in modmap:                        # imported a submodule
                out.append((sub, 1))
            elif base_internal:                      # imported a symbol from base
                out.append((base, 1))
    return out


@register(".py")
def python_extractor(files: list[Path], root: Path) -> Graph:
    g = Graph()
    modmap: dict[str, tuple[Path, bool]] = {}
    for f in files:
        mod = _module_name(f, root)
        if mod:
            modmap[mod] = (f, f.name == "__init__.py")

    for mod, (f, _is_pkg) in modmap.items():
        g.add_node(Node(
            id=mod,
            label=mod.split(".")[-1],
            kind="module",
            group=".".join(mod.split(".")[:-1]),
            path=f.relative_to(root).as_posix(),
        ))

    for mod, (f, is_pkg) in modmap.items():
        try:
            tree = ast.parse(f.read_text(encoding="utf-8", errors="ignore"))
        except SyntaxError:
            continue
        agg: dict[str, int] = {}
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for tgt, w in _imports(node, mod, is_pkg, modmap):
                    if tgt != mod:
                        agg[tgt] = agg.get(tgt, 0) + w
        for tgt, w in agg.items():
            g.add_edge(mod, tgt, w)
    return g


# Registering the tree-sitter extractors (JavaScript, Java, C++) is a side
# effect of importing this module. Done last, after `register` is defined.
import ts_extractors  # noqa: E402,F401
