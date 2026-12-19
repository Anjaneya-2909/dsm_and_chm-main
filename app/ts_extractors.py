"""Tree-sitter extractors: JavaScript, Java, C++.

Same contract as the Python extractor — parse files, resolve internal
references, emit a Normalized Graph, register by extension. Each parser is
loaded lazily and cached; if a grammar isn't installed the extractor returns an
empty graph instead of crashing, so the app still boots Python-only.

  JS   — ES `import`/`export ... from`, `require()`, dynamic `import()`;
         relative specifiers resolved to internal files (bare specs = external).
  Java — `import x.y.Z;`, wildcard `import x.y.*;`, `import static x.y.Z.m;`;
         nodes are fully-qualified types (package + filename).
  C++  — `#include "..."` (internal) resolved against the includer dir / repo;
         `#include <...>` treated as external. Nodes are files.
"""
import posixpath
from pathlib import Path

from extractors import register
from graph import Graph, Node

_PARSERS: dict = {}


def _parser(modname: str):
    if modname not in _PARSERS:
        try:
            import importlib
            from tree_sitter import Language, Parser
            lang = Language(importlib.import_module(modname).language())
            try:
                _PARSERS[modname] = Parser(lang)
            except TypeError:                      # older binding API
                p = Parser(); p.language = lang
                _PARSERS[modname] = p
        except Exception:
            _PARSERS[modname] = None
    return _PARSERS[modname]


def _walk(node):
    stack = [node]
    while stack:
        n = stack.pop()
        yield n
        stack.extend(n.children)


def _text(node, src: bytes) -> str:
    return src[node.start_byte:node.end_byte].decode("utf-8", "ignore")


def _unquote(s: str) -> str:
    return s.strip().strip("\"'`<>")


# --------------------------------------------------------------------------- #
# JavaScript
# --------------------------------------------------------------------------- #

def _js_specs(root, src: bytes) -> list[str]:
    out = []
    for n in _walk(root):
        if n.type in ("import_statement", "export_statement"):
            s = n.child_by_field_name("source")
            if s:
                out.append(_unquote(_text(s, src)))
        elif n.type == "call_expression":
            fn = n.child_by_field_name("function")
            if fn and _text(fn, src) in ("require", "import"):
                args = n.child_by_field_name("arguments")
                if args:
                    for c in args.named_children:
                        if c.type in ("string", "template_string"):
                            out.append(_unquote(_text(c, src)))
                            break
    return out


def _resolve_js(importer_rel: str, spec: str, by_noext: dict) -> str | None:
    if not spec.startswith("."):
        return None                                # bare specifier = external
    target = posixpath.normpath(posixpath.join(posixpath.dirname(importer_rel), spec))
    if target in by_noext:
        return by_noext[target]
    for ext in (".js", ".jsx", ".mjs", ".cjs"):
        if target.endswith(ext) and target[:-len(ext)] in by_noext:
            return by_noext[target[:-len(ext)]]
    idx = posixpath.join(target, "index")
    return by_noext.get(idx)


@register(".js", ".jsx", ".mjs", ".cjs")
def javascript_extractor(files: list[Path], root: Path) -> Graph:
    parser = _parser("tree_sitter_javascript")
    g = Graph()
    if parser is None:
        return g
    by_noext: dict[str, str] = {}
    for f in files:
        mid = f.relative_to(root).with_suffix("").as_posix()
        parent = posixpath.dirname(mid)
        g.add_node(Node(mid, Path(mid).name, "module", parent, f.relative_to(root).as_posix()))
        by_noext[mid] = mid
    for f in files:
        rel = f.relative_to(root).as_posix()
        mid = f.relative_to(root).with_suffix("").as_posix()
        tree = parser.parse(f.read_bytes())
        agg: dict[str, int] = {}
        for spec in _js_specs(tree.root_node, f.read_bytes()):
            tgt = _resolve_js(rel, spec, by_noext)
            if tgt and tgt != mid:
                agg[tgt] = agg.get(tgt, 0) + 1
        for tgt, w in agg.items():
            g.add_edge(mid, tgt, w)
    return g


# --------------------------------------------------------------------------- #
# Java
# --------------------------------------------------------------------------- #

def _java_package(root, src: bytes) -> str:
    for c in root.children:
        if c.type == "package_declaration":
            return _text(c, src)[len("package"):].strip().rstrip(";").strip()
    return ""


def _java_imports(root, src: bytes) -> list[str]:
    out = []
    for c in root.children:
        if c.type == "import_declaration":
            t = _text(c, src).strip().rstrip(";").strip()[len("import"):].strip()
            if t.startswith("static"):
                t = t[len("static"):].strip()
            out.append(t)
    return out


def _resolve_java(imp: str, fqn_map: dict, pkg_types: dict) -> list[str]:
    if imp.endswith(".*"):
        return list(pkg_types.get(imp[:-2], []))
    if imp in fqn_map:
        return [imp]
    parent = imp.rsplit(".", 1)[0]                 # static import: drop member
    return [parent] if parent in fqn_map else []


@register(".java")
def java_extractor(files: list[Path], root: Path) -> Graph:
    parser = _parser("tree_sitter_java")
    g = Graph()
    if parser is None:
        return g
    fqn_map: dict[str, Path] = {}
    pkg_types: dict[str, list[str]] = {}
    parsed: dict[Path, tuple] = {}
    for f in files:
        src = f.read_bytes()
        tree = parser.parse(src)
        pkg = _java_package(tree.root_node, src)
        fqn = f"{pkg}.{f.stem}" if pkg else f.stem
        fqn_map[fqn] = f
        pkg_types.setdefault(pkg, []).append(fqn)
        parsed[f] = (fqn, tree, src)
        g.add_node(Node(fqn, f.stem, "type", pkg, f.relative_to(root).as_posix()))
    for f, (fqn, tree, src) in parsed.items():
        agg: dict[str, int] = {}
        for imp in _java_imports(tree.root_node, src):
            for tgt in _resolve_java(imp, fqn_map, pkg_types):
                if tgt != fqn:
                    agg[tgt] = agg.get(tgt, 0) + 1
        for tgt, w in agg.items():
            g.add_edge(fqn, tgt, w)
    return g


# --------------------------------------------------------------------------- #
# C++
# --------------------------------------------------------------------------- #

def _cpp_includes(root, src: bytes) -> list[tuple[str, bool]]:
    out = []
    for n in _walk(root):
        if n.type == "preproc_include":
            p = n.child_by_field_name("path")
            if p:
                is_system = p.type == "system_lib_string"
                out.append((_unquote(_text(p, src)), is_system))
    return out


def _resolve_cpp(includer_rel: str, inc: str, is_system: bool, relset: set) -> str | None:
    if not is_system:
        local = posixpath.normpath(posixpath.join(posixpath.dirname(includer_rel), inc))
        if local in relset:
            return local
    if inc in relset:                              # relative to repo root
        return inc
    for rel in relset:                             # under some include dir
        if rel.endswith("/" + inc):
            return rel
    return None


@register(".cpp", ".cc", ".cxx", ".c", ".h", ".hpp", ".hh", ".hxx", ".inl")
def cpp_extractor(files: list[Path], root: Path) -> Graph:
    parser = _parser("tree_sitter_cpp")
    g = Graph()
    if parser is None:
        return g
    relset = {f.relative_to(root).as_posix() for f in files}
    for f in files:
        rel = f.relative_to(root).as_posix()
        g.add_node(Node(rel, f.name, "file", posixpath.dirname(rel), rel))
    for f in files:
        rel = f.relative_to(root).as_posix()
        tree = parser.parse(f.read_bytes())
        agg: dict[str, int] = {}
        for inc, is_system in _cpp_includes(tree.root_node, f.read_bytes()):
            tgt = _resolve_cpp(rel, inc, is_system, relset)
            if tgt and tgt != rel:
                agg[tgt] = agg.get(tgt, 0) + 1
        for tgt, w in agg.items():
            g.add_edge(rel, tgt, w)
    return g
