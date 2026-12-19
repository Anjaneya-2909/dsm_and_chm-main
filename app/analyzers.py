"""Analysis layer — method-agnostic via a registry.

Each analyzer takes the Normalized Graph and returns a View Payload:
    { "view": <renderer key>, "layout": {...}, "meta": {...} }

DSM is just the first registered method. Add a method = write one function and
`@register(id, label, view)` it; it then appears in /methods (so the frontend
dropdown is data-driven) and is selectable in /analyze. If it reuses an
existing `view`, the frontend needs no change at all.
"""
import networkx as nx

import patterns
from graph import Graph

# id -> {"id", "label", "view", "fn"}
ANALYZERS: dict[str, dict] = {}


def register(method_id: str, label: str, view: str):
    def deco(fn):
        ANALYZERS[method_id] = {"id": method_id, "label": label, "view": view, "fn": fn}
        return fn
    return deco


def methods() -> list[dict]:
    return [{"id": a["id"], "label": a["label"], "view": a["view"]} for a in ANALYZERS.values()]


def run(method_id: str, graph: Graph, root) -> dict:
    return ANALYZERS[method_id]["fn"](graph, root)


def _to_nx(graph: Graph) -> nx.DiGraph:
    G = nx.DiGraph()
    for n in graph.nodes.values():
        G.add_node(n.id, label=n.label, group=n.group)
    for e in graph.edges.values():
        G.add_edge(e.src, e.dst, weight=e.weight)
    return G


@register("dsm", "Dependency Matrix", "matrix")
def dsm(graph: Graph, root) -> dict:
    G = _to_nx(graph)
    sccs = list(nx.strongly_connected_components(G))
    cond = nx.condensation(G, scc=sccs)

    # Topological sort orders dependers before dependees; reverse it so that
    # low-level (depended-upon) nodes get the small indices. Dependency edges
    # then land in the lower-left triangle and a layered codebase reads as a
    # clean triangular matrix.
    order_ids: list[str] = []
    blocks: list[dict] = []
    for comp in reversed(list(nx.topological_sort(cond))):
        members = sorted(cond.nodes[comp]["members"])
        start = len(order_ids)
        order_ids.extend(members)
        if len(members) > 1:                      # a real cycle (SCC) -> red block
            blocks.append({"start": start, "end": len(order_ids) - 1, "kind": "cycle"})

    index = {nid: i for i, nid in enumerate(order_ids)}
    nodes_out = [
        {"id": nid, "label": G.nodes[nid]["label"], "group": G.nodes[nid].get("group", "")}
        for nid in order_ids
    ]
    cells = [
        {"row": index[e.src], "col": index[e.dst], "weight": e.weight}
        for e in graph.edges.values()
        if e.src in index and e.dst in index
    ]
    warnings = patterns.detect(G, order_ids, index, blocks)
    return {
        "view": "matrix",
        "layout": {"nodes": nodes_out, "cells": cells, "blocks": blocks},
        "warnings": warnings,
        "meta": {"nodes": len(nodes_out), "edges": len(cells), "cycles": len(blocks)},
    }


def _collect(root, exts):
    files = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in exts:
            continue
        rel = p.relative_to(root)
        if any(part.startswith(".") or part == "__pycache__" for part in rel.parts):
            continue
        files.append(p)
    return files


# Structured tooltips: {desc, formula, where[], note} — rendered as a description
# line, a monospace formula box, a variable legend, and a note.
_MI_TIP = {
    "desc": "Maintainability Index (0-100, higher is better).",
    "formula": "MI = max(0, (171 - 5.2*ln(V) - 0.23*CC - 16.2*ln(L)) * 100 / 171)",
    "where": ["V = Halstead Volume", "CC = Cyclomatic Complexity", "L = Logical Lines of Code",
              "ln = natural logarithm", "171, 5.2, 0.23, 16.2 = standard MI coefficients"],
    "note": "Bands:  >=85 good   ·   65-84 moderate   ·   <65 refactor",
}

_MODULE_COLUMNS = [
    {"key": "module", "label": "Module",
     "tip": {"desc": "Source file / program unit (a node in the dependency graph)."}},
    {"key": "mi", "label": "Maintainability Index",
     "tip": {**_MI_TIP, "desc": "Per-file Maintainability Index (the mean of its functions')."}},
    {"key": "deg_in", "label": "Incoming Dependencies",
     "tip": {"desc": "In-degree: modules that import or use this one. High = popular, widely reused.",
             "formula": "deg_in(m) = count of modules x with edge  x -> m"}},
    {"key": "deg_out", "label": "Outgoing Dependencies",
     "tip": {"desc": "Out-degree: distinct modules this one imports or uses. High = many responsibilities.",
             "formula": "deg_out(m) = count of modules x with edge  m -> x"}},
    {"key": "instability", "label": "Instability",
     "tip": {"desc": "Martin's instability.",
             "formula": "I = deg_out / (deg_in + deg_out)",
             "note": "0 = stable (only depended upon)  ·  1 = unstable (only depends on others)"}},
    {"key": "community", "label": "Cluster",
     "tip": {"desc": "Louvain cluster id — a detected subsystem. Modules sharing an id are grouped "
                     "by maximizing modularity Q over the dependency graph."}},
    {"key": "dup", "label": "Duplication",
     "tip": {"desc": "Per-file duplication ratio (0-1).",
             "formula": "duplicated tokens / total tokens",
             "note": "A duplicate is a 20-token window whose Rabin-Karp rolling hash matches elsewhere."}},
]

_FUNCTION_COLUMNS = [
    {"key": "function", "label": "Function", "tip": {"desc": "Function or method name."}},
    {"key": "file", "label": "File", "tip": {"desc": "Source file containing the function."}},
    {"key": "sloc", "label": "Logical Lines of Code",
     "tip": {"desc": "Executable statement nodes (whitespace- and comment-invariant).",
             "note": "Used as L in the Maintainability Index."}},
    {"key": "cc", "label": "Cyclomatic Complexity",
     "tip": {"desc": "McCabe complexity: independent paths through the control-flow graph.",
             "formula": "M = E - N + 2P   (= 1 + decision points)",
             "where": ["E = control-flow edges", "N = nodes", "P = connected components",
                       "decision points = if, for, while, case, catch, ternary, and/or"],
             "note": "Bands:  1-10 low  ·  11-20 moderate  ·  21-40 high  ·  >40 very high"}},
    {"key": "n1", "label": "Distinct Operators (n1)",
     "tip": {"desc": "Number of unique operators (keywords, punctuation, symbols). Halstead input."}},
    {"key": "n2", "label": "Distinct Operands (n2)",
     "tip": {"desc": "Number of unique operands (identifiers and literals). Halstead input."}},
    {"key": "N1", "label": "Total Operators (N1)",
     "tip": {"desc": "Total operator occurrences, with repetition. Halstead input."}},
    {"key": "N2", "label": "Total Operands (N2)",
     "tip": {"desc": "Total operand occurrences, with repetition. Halstead input."}},
    {"key": "volume", "label": "Halstead Volume",
     "tip": {"desc": "Program size in bits.",
             "formula": "V = N * log2(n)",
             "where": ["n1 = distinct operators (keywords/symbols)",
                       "n2 = distinct operands (identifiers/literals)",
                       "N1 = total operator occurrences",
                       "N2 = total operand occurrences",
                       "N = N1 + N2  (program length)",
                       "n = n1 + n2  (vocabulary)",
                       "log2 = base-2 logarithm"]}},
    {"key": "difficulty", "label": "Halstead Difficulty",
     "tip": {"desc": "How error-prone the code is to write or understand.",
             "formula": "D = (n1 / 2) * (N2 / n2)",
             "where": ["n1 = distinct operators", "n2 = distinct operands",
                       "N2 = total operand occurrences"]}},
    {"key": "effort", "label": "Halstead Effort",
     "tip": {"desc": "Mental effort to write or understand the code.",
             "formula": "E = D * V",
             "where": ["D = Halstead Difficulty = (n1 / 2) * (N2 / n2)",
                       "V = Halstead Volume = N * log2(n)"]}},
    {"key": "bugs", "label": "Estimated Bugs",
     "tip": {"desc": "Halstead estimate of latent errors.",
             "formula": "B = V / 3000",
             "where": ["V = Halstead Volume"]}},
    {"key": "mi", "label": "Maintainability Index", "tip": _MI_TIP},
]


@register("chm", "Code Health (CHM)", "table")
def chm(graph: Graph, root) -> dict:
    """Code Health Meter: per-module 6-D signature (MI, deg-, deg+, density,
    Louvain cluster, duplication) + per-function complexity. No matrix — tables."""
    import complexity
    import duplication

    G = _to_nx(graph)
    n = G.number_of_nodes()
    density = round(nx.density(G), 4) if n > 1 else 0.0
    undirected = G.to_undirected()
    communities = nx.community.louvain_communities(undirected, seed=42) if G.number_of_edges() else []
    community_of = {v: i for i, c in enumerate(communities) for v in c}
    modularity = round(nx.community.modularity(undirected, communities), 3) if communities else 0.0
    cyclic_sccs = [c for c in nx.strongly_connected_components(G) if len(c) > 1]

    files = _collect(root, set(complexity.EXT_LANG))
    comp = {}
    for f in files:
        result = complexity.analyze_file(f, root)
        if result:
            comp[f.relative_to(root).as_posix()] = result
    dup = duplication.detect(files, root)

    module_rows = []
    for node in graph.nodes.values():
        din, dout = G.in_degree(node.id), G.out_degree(node.id)
        instability = round(dout / (din + dout), 3) if (din + dout) else 0.0
        mi = comp.get(node.path, {}).get("mi", "")
        module_rows.append([node.label, mi, din, dout, instability,
                            community_of.get(node.id, 0), dup["by_file"].get(node.path, 0.0)])

    func_rows = [
        [fn["name"], path, fn["sloc"], fn["cc"], fn["n1"], fn["n2"], fn["N1"], fn["N2"],
         fn["volume"], fn["difficulty"], fn["effort"], fn["bugs"], fn["mi"]]
        for path, result in comp.items() for fn in result["funcs"]
    ]

    mis = [r["mi"] for r in comp.values()]
    summary = [
        {"label": "Modules", "value": n,
         "tip": {"desc": "Number of program units (dependency-graph nodes)."}},
        {"label": "Functions", "value": len(func_rows),
         "tip": {"desc": "Number of functions/methods analyzed."}},
        {"label": "Average Maintainability Index", "value": round(sum(mis) / len(mis), 1) if mis else 0.0,
         "tip": {"desc": "Mean over files of the Maintainability Index.",
                 "formula": "MI = max(0, (171 - 5.2*ln(V) - 0.23*CC - 16.2*ln(L)) * 100 / 171)",
                 "where": ["V = Halstead Volume", "CC = Cyclomatic Complexity", "L = Logical Lines of Code",
                           "ln = natural logarithm"]}},
        {"label": "Modularity", "value": modularity,
         "tip": {"desc": "Louvain modularity — how cleanly the graph splits into cohesive communities.",
                 "formula": "Q = (1 / 2m) * SUM over all module pairs (i, j) of "
                            "[ A_ij - (k_i * k_j) / 2m ] * same(i, j)",
                 "where": ["i, j = any two modules",
                           "A_ij = 1 if module i depends on module j, else 0",
                           "k_i = degree of module i (number of edges touching it)",
                           "m = total number of edges in the graph",
                           "same(i, j) = 1 if i and j are in the same cluster, else 0"],
                 "note": "Reads as: the fraction of edges that fall inside clusters, minus the "
                         "fraction expected if edges were placed at random. "
                         "Range -0.5 to 1; above 0.4 = well-formed modules."}},
        {"label": "Density", "value": density,
         "tip": {"desc": "Graph density — coupling tightness.",
                 "formula": "density = E / (N * (N - 1))",
                 "where": ["E = edges", "N = nodes"],
                 "note": "Low = loosely coupled  ·  high = tightly coupled"}},
        {"label": "Duplication", "value": f'{round(dup["rate"] * 100, 1)}%',
         "tip": {"desc": "Overall duplication across the codebase.",
                 "formula": "duplicated tokens / total tokens",
                 "note": "Rabin-Karp 20-token-window matching."}},
        {"label": "Cycles", "value": len(cyclic_sccs),
         "tip": {"desc": "Number of dependency cycles.",
                 "formula": "strongly connected components with > 1 module"}},
    ]
    return {
        "view": "table",
        "summary": summary,
        "tables": [
            {"id": "modules", "title": "Modules", "rows": module_rows, "columns": _MODULE_COLUMNS},
            {"id": "functions", "title": "Functions", "rows": func_rows, "columns": _FUNCTION_COLUMNS},
        ],
        "meta": {"nodes": n, "edges": G.number_of_edges(),
                 "functions": len(func_rows), "cycles": len(cyclic_sccs)},
    }
