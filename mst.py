from __future__ import annotations

import heapq
from typing import Tuple


Node = str
Edge = Tuple[int, Node, Node]


class UnionFind:
    def __init__(self, nodes: list[Node]) -> None:
        self.parent: dict[Node, Node] = {node: node for node in nodes}
        self.rank: dict[Node, int] = {node: 0 for node in nodes}

    def find(self, node: Node) -> Node:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, a: Node, b: Node) -> bool:
        root_a, root_b = self.find(a), self.find(b)

        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1

        return True


def build_graph(edges: list[Edge]) -> dict[Node, list[tuple[int, Node]]]:
    graph: dict[Node, list[tuple[int, Node]]] = {}

    for weight, u, v in edges:
        graph.setdefault(u, []).append((weight, v))
        graph.setdefault(v, []).append((weight, u))

    return graph


def kruskal_mst(nodes: list[Node], edges: list[Edge]) -> tuple[list[Edge], int]:
    """
    Kruskal's algorithm:
    - Sort all edges globally by weight
    - Add the next lightest edge if it does not form a cycle
    """
    uf = UnionFind(nodes)
    mst_edges: list[Edge] = []
    total_weight = 0

    for weight, u, v in sorted(edges):
        if uf.union(u, v):
            mst_edges.append((weight, u, v))
            total_weight += weight

        if len(mst_edges) == len(nodes) - 1:
            break

    return mst_edges, total_weight


def prim_mst(start: Node, graph: dict[Node, list[tuple[int, Node]]]) -> tuple[list[Edge], int]:
    """
    Prim's algorithm:
    - Start at one node
    - Repeatedly take the lightest edge from the visited set to an unvisited node
    """
    visited: set[Node] = {start}
    heap: list[tuple[int, Node, Node]] = [(w, start, v) for w, v in graph[start]]
    heapq.heapify(heap)
    mst_edges: list[Edge] = []
    total_weight = 0

    while heap and len(visited) < len(graph):
        weight, u, v = heapq.heappop(heap)

        if v in visited:
            continue

        visited.add(v)
        mst_edges.append((weight, u, v))
        total_weight += weight

        for next_weight, neighbor in graph[v]:
            if neighbor not in visited:
                heapq.heappush(heap, (next_weight, v, neighbor))

    if len(visited) != len(graph):
        raise ValueError("Graph is not connected; MST cannot be formed.")

    return mst_edges, total_weight


def print_mst(title: str, mst_edges: list[Edge], total_weight: int) -> None:
    print(f"\n{title}")
    print("-" * len(title))

    for weight, u, v in mst_edges:
        print(f"  {u} -- {v} : {weight}")

    print(f"  Total weight: {total_weight}")


def main() -> None:
    nodes: list[Node] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]

    edges: list[Edge] = [
        (51, "A", "C"),
        (83, "B", "H"),
        (71, "B", "K"),
        (62, "C", "D"),
        (22, "C", "G"),
        (13, "C", "I"),
        (14, "D", "G"),
        (48, "E", "N"),
        (61, "F", "E"),
        (59, "G", "N"),
        (43, "H", "D"),
        (91, "H", "E"),
        (26, "H", "F"),
        ( 7, "H", "M"),
        (37, "I", "E"),
        (19, "J", "B"),
        (32, "J", "L"),
        (42, "K", "L"),
        (73, "L", "C"),
        (34, "L", "M"),
        (20, "M", "E"),
    ]

    graph = build_graph(edges)

    kruskal_edges, kruskal_weight = kruskal_mst(nodes, edges)
    prim_edges, prim_weight = prim_mst("H", graph)

    print_mst("Kruskal MST", kruskal_edges, kruskal_weight)
    print_mst("Prim MST", prim_edges, prim_weight)

    print(f"\nBoth algorithms agree: {kruskal_weight == prim_weight}")


if __name__ == "__main__":
    main()