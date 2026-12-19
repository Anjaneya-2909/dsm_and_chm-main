"""Code-structure pattern detection — the warnings from the DSM article.

Each detector reads data the DSM view already has (node degrees + SCC blocks)
and returns warnings that reference node positions, so the frontend can list
them and highlight the implicated cells. Thresholds are relative (statistical
outliers) with an absolute floor, so a small algorithm isn't flagged like a
monolith.
"""
import statistics

FAN_FLOOR = 6  # never flag "depends on / used by many" below this many modules


def _threshold(values) -> float:
    vals = list(values)
    if len(vals) < 2:
        return FAN_FLOOR
    return max(FAN_FLOOR, statistics.mean(vals) + 2 * statistics.pstdev(vals))


def detect(G, order: list[str], index: dict, blocks: list[dict]) -> list[dict]:
    label = {nid: G.nodes[nid]["label"] for nid in order}
    warnings: list[dict] = []

    # Cycles / mutual dependency (from the SCC blocks the matrix already shows)
    for b in blocks:
        members = order[b["start"]: b["end"] + 1]
        idxs = list(range(b["start"], b["end"] + 1))
        if len(members) == 2:
            warnings.append({
                "type": "mutual", "severity": "medium", "nodes": idxs,
                "message": f"Mutual dependency: {label[members[0]]} ↔ {label[members[1]]}",
            })
        else:
            names = ", ".join(label[m] for m in members)
            warnings.append({
                "type": "cycle", "severity": "high", "nodes": idxs,
                "message": f"Dependency cycle among {len(members)} modules: {names}",
            })

    # Degree outliers: god component / popular hub / central coupler
    out_deg = {n: G.out_degree(n) for n in order}
    in_deg = {n: G.in_degree(n) for n in order}
    out_t, in_t = _threshold(out_deg.values()), _threshold(in_deg.values())
    for n in order:
        hi_out, hi_in, i = out_deg[n] >= out_t, in_deg[n] >= in_t, index[n]
        if hi_out and hi_in:
            warnings.append({
                "type": "coupler", "severity": "high", "nodes": [i],
                "message": f"Central coupler: {label[n]} (uses {out_deg[n]}, used by {in_deg[n]})",
            })
        elif hi_out:
            warnings.append({
                "type": "god", "severity": "medium", "nodes": [i],
                "message": f"Too many responsibilities: {label[n]} depends on {out_deg[n]} modules",
            })
        elif hi_in:
            warnings.append({
                "type": "hub", "severity": "info", "nodes": [i],
                "message": f"Popular: {label[n]} is used by {in_deg[n]} modules",
            })

    if not blocks:
        warnings.append({
            "type": "layered", "severity": "good", "nodes": [],
            "message": "No cycles — structure is fully layered.",
        })
    return warnings
