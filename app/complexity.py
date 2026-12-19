"""Local complexity metrics: Halstead, McCabe CC, SLOC, Maintainability Index.

One generic tree-sitter pass per function, driven by a small per-language
config. Cross-language Halstead is heuristic by necessity: a leaf token counts
as an *operand* if it looks like an identifier or literal, otherwise as an
*operator* (keyword / punctuation / symbol). CC counts decision nodes; logical
operators (&&, ||, and, or) are included as decision tokens. LSLOC approximates
logical lines by counting `*_statement` nodes.
"""
import math

from ts_extractors import _parser, _text, _walk

LANGS = {
    "python": {
        "mod": "tree_sitter_python", "exts": {".py"},
        "func": {"function_definition"},
        "decision": {"if_statement", "elif_clause", "for_statement", "while_statement",
                     "except_clause", "conditional_expression", "and", "or"},
        "comment": {"comment"},
    },
    "javascript": {
        "mod": "tree_sitter_javascript", "exts": {".js", ".jsx", ".mjs", ".cjs"},
        "func": {"function_declaration", "function_expression", "arrow_function",
                 "method_definition", "generator_function_declaration"},
        "decision": {"if_statement", "for_statement", "for_in_statement", "while_statement",
                     "do_statement", "switch_case", "switch_default", "catch_clause",
                     "ternary_expression", "&&", "||"},
        "comment": {"comment"},
    },
    "java": {
        "mod": "tree_sitter_java", "exts": {".java"},
        "func": {"method_declaration", "constructor_declaration"},
        "decision": {"if_statement", "for_statement", "enhanced_for_statement", "while_statement",
                     "do_statement", "switch_label", "catch_clause", "ternary_expression", "&&", "||"},
        "comment": {"line_comment", "block_comment", "comment"},
    },
    "cpp": {
        "mod": "tree_sitter_cpp",
        "exts": {".cpp", ".cc", ".cxx", ".c", ".h", ".hpp", ".hh", ".hxx", ".inl"},
        "func": {"function_definition"},
        "decision": {"if_statement", "for_statement", "while_statement", "do_statement",
                     "case_statement", "catch_clause", "conditional_expression", "&&", "||"},
        "comment": {"comment"},
    },
}
EXT_LANG = {ext: name for name, cfg in LANGS.items() for ext in cfg["exts"]}

_OPERAND_TYPES = {"number", "integer", "float", "string", "true", "false", "none", "null", "this"}


def _is_operand(ntype: str) -> bool:
    return ntype == "identifier" or ntype.endswith("literal") or ntype in _OPERAND_TYPES


def _halstead_tokens(node, cfg):
    """Yield (is_operand, node) for each token, treating literals as atomic."""
    stack = [node]
    while stack:
        n = stack.pop()
        if n.type in cfg["comment"]:
            continue
        if _is_operand(n.type):
            yield True, n            # don't descend into a literal/identifier
        elif not n.children:
            yield False, n           # punctuation / keyword / operator leaf
        else:
            stack.extend(n.children)


def _metrics(node, src: bytes, cfg) -> dict:
    cc, lsloc = 1, 0
    for n in _walk(node):
        if n.type in cfg["decision"]:
            cc += 1                       # CC = 1 + decision points
        if n.type.endswith("_statement"):
            lsloc += 1                    # LSLOC = count of statement nodes
    ops, opnds = {}, {}
    for is_operand, n in _halstead_tokens(node, cfg):
        txt = _text(n, src).strip()
        if not txt:
            continue
        bucket = opnds if is_operand else ops
        bucket[txt] = bucket.get(txt, 0) + 1

    # Halstead: n1/n2 = distinct operators/operands; N1/N2 = totals; N = N1+N2, n = n1+n2
    n1, n2 = len(ops), len(opnds)
    total_ops, total_opnds = sum(ops.values()), sum(opnds.values())    # N1, N2
    big_n, little_n = total_ops + total_opnds, max(n1 + n2, 1)         # N, n
    lsloc = max(lsloc, 1)
    volume = big_n * math.log2(little_n) if little_n > 1 else 0.0       # V = N * log2(n)
    difficulty = (n1 / 2) * (total_opnds / n2) if n2 else 0.0          # D = (n1/2) * (N2/n2)
    effort = difficulty * volume                                       # E = D * V
    # MI = max(0, (171 - 5.2*ln(V) - 0.23*CC - 16.2*ln(LSLOC)) * 100/171)
    mi = max(0.0, (171 - 5.2 * math.log(max(volume, 1)) - 0.23 * cc
                   - 16.2 * math.log(lsloc)) * 100 / 171)
    return {
        "cc": cc, "sloc": lsloc,
        "n1": n1, "n2": n2, "N1": total_ops, "N2": total_opnds,
        "volume": round(volume, 1), "difficulty": round(difficulty, 2),
        "effort": round(effort, 1), "bugs": round(volume / 3000, 3), "mi": round(mi, 1),  # B = V/3000
    }


def _func_name(node, src: bytes) -> str:
    nm = node.child_by_field_name("name")
    if nm:
        return _text(nm, src)
    decl = node.child_by_field_name("declarator")
    if decl:
        return _text(decl, src).split("(")[0].strip()[:60]
    return "(anonymous)"


def analyze_file(path, root) -> dict | None:
    """Return {'mi': file-level MI, 'funcs': [per-function metric dicts]} or None."""
    lang = EXT_LANG.get(path.suffix)
    if lang is None:
        return None
    cfg = LANGS[lang]
    parser = _parser(cfg["mod"])
    if parser is None:
        return None
    src = path.read_bytes()
    root_node = parser.parse(src).root_node

    funcs = []
    for n in _walk(root_node):
        if n.type in cfg["func"]:
            m = _metrics(n, src, cfg)
            m["name"] = _func_name(n, src)
            funcs.append(m)

    file_mi = (round(sum(f["mi"] for f in funcs) / len(funcs), 1) if funcs
               else _metrics(root_node, src, cfg)["mi"])
    return {"mi": file_mi, "funcs": funcs}
