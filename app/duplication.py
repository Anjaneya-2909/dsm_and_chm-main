"""Token-level duplication detection via Rabin–Karp rolling hashes.

Each file is tokenized with tree-sitter (comments ignored). A window of W tokens
slides over the stream; windows that recur (verified by token equality, so hash
collisions don't create false positives) mark their tokens as duplicated. We
report a per-file duplicated-token ratio, the overall rate, and clone pairs.

This is window-based, not full clone-cluster extraction — it captures Type-1/2
copy-paste duplication at near-linear cost, and is intentionally simple.
"""
from ts_extractors import _parser, _text, _walk
from complexity import EXT_LANG, LANGS

WINDOW = 20
BASE = 257
MOD = 1_000_000_007


def _tokens(path) -> list[str] | None:
    lang = EXT_LANG.get(path.suffix)
    if lang is None:
        return None
    cfg = LANGS[lang]
    parser = _parser(cfg["mod"])
    if parser is None:
        return None
    src = path.read_bytes()
    out = []
    for n in _walk(parser.parse(src).root_node):
        if n.children or n.type in cfg["comment"]:
            continue
        txt = _text(n, src).strip()
        if txt:
            out.append(txt)
    return out


def _hash(window: list[str]) -> int:
    h = 0
    for tok in window:
        h = (h * BASE + (hash(tok) % MOD)) % MOD
    return h


def detect(files, root) -> dict:
    toks = {}
    for f in files:
        t = _tokens(f)
        if t:
            toks[f.relative_to(root).as_posix()] = t

    index: dict[int, list[tuple[str, int]]] = {}
    for path, ts in toks.items():
        for i in range(len(ts) - WINDOW + 1):
            index.setdefault(_hash(ts[i:i + WINDOW]), []).append((path, i))

    dup = {p: set() for p in toks}
    pairs: dict[tuple[str, str], int] = {}
    for occ in index.values():
        if len(occ) < 2:
            continue
        for a in range(len(occ)):
            pa, ia = occ[a]
            for b in range(a + 1, len(occ)):
                pb, ib = occ[b]
                if toks[pa][ia:ia + WINDOW] != toks[pb][ib:ib + WINDOW]:
                    continue                      # hash collision, not a real match
                dup[pa].update(range(ia, ia + WINDOW))
                dup[pb].update(range(ib, ib + WINDOW))
                if pa != pb:
                    pairs[tuple(sorted((pa, pb)))] = pairs.get(tuple(sorted((pa, pb))), 0) + 1

    total = sum(len(t) for t in toks.values())
    dup_total = sum(len(s) for s in dup.values())
    return {
        "by_file": {p: round(len(dup[p]) / max(len(toks[p]), 1), 3) for p in toks},
        "rate": round(dup_total / max(total, 1), 3),
        "pairs": sorted(({"a": a, "b": b, "windows": c} for (a, b), c in pairs.items()),
                        key=lambda x: -x["windows"])[:20],
        "clusters": len(pairs),
    }
