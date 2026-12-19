"""Normalized dependency graph — the language-agnostic contract.

Every extractor (Python today, Java/C++/JS later) emits this shape, and every
analyzer (DSM today, others later) consumes it. Nothing downstream knows what
language produced it.
"""
from dataclasses import dataclass


@dataclass
class Node:
    id: str            # stable unique id (e.g. dotted module path)
    label: str         # display name (last path segment)
    kind: str = "module"
    group: str = ""    # parent container, for optional hierarchy
    path: str = ""     # source file, relative to the codebase root (for joins)


@dataclass
class Edge:
    src: str
    dst: str
    weight: int = 1    # coupling strength (number of referenced symbols)
    kind: str = "import"


class Graph:
    def __init__(self):
        self.nodes: dict[str, Node] = {}
        self.edges: dict[tuple[str, str], Edge] = {}

    def add_node(self, node: Node) -> None:
        self.nodes.setdefault(node.id, node)

    def add_edge(self, src: str, dst: str, weight: int = 1, kind: str = "import") -> None:
        if src == dst:
            return
        key = (src, dst)
        if key in self.edges:
            self.edges[key].weight += weight
        else:
            self.edges[key] = Edge(src, dst, weight, kind)

    def merge(self, other: "Graph") -> None:
        for n in other.nodes.values():
            self.add_node(n)
        for e in other.edges.values():
            self.add_edge(e.src, e.dst, e.weight, e.kind)
