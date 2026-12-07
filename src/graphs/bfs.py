"""Breadth-First Search (BFS) and unweighted shortest paths.

Lesson 0002 exercise: implement BFS traversal, parent-pointer shortest-path
reconstruction, and single-pair unweighted shortest path in O(|V| + |E|) time.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from dataclasses import dataclass

from graphs.graph import Graph


@dataclass(frozen=True)
class BFSResult[V: Hashable]:
    """Output of a Breadth-First Search from `source`.

    Attributes:
        source: Starting vertex of the search.
        order: Reachable vertices in exact BFS dequeue (non-decreasing distance) order.
        distances: Map from each reachable vertex v to its shortest-path distance
            delta(source, v) in number of edges.
        parents: Map from each reachable vertex v to the vertex that discovered it
            (parents[source] is None).
    """

    source: V
    order: tuple[V, ...]
    distances: dict[V, int]
    parents: dict[V, V | None]


def bfs[V: Hashable](graph: Graph[V], source: V) -> BFSResult[V]:
    """Run Breadth-First Search on `graph` starting from `source`.

    Works on both undirected and directed graphs in O(|V| + |E|) time.
    Only vertices reachable from `source` appear in `order`, `distances`,
    and `parents`.

    Raises:
        KeyError: If `source` is not a vertex in `graph`.
    """
    if source not in graph.vertices():
        raise KeyError("")

    q: deque[V] = deque[V]()
    q.append(source)

    order: list[V] = []
    distances: dict[V, int] = {source: 0}
    parents: dict[V, V | None] = {source: None}
    while q:
        current = q.popleft()
        order.append(current)
        for v in graph.neighbors(current):
            if v not in distances:
                distances[v] = distances[current] + 1
                parents[v] = current
                q.append(v)
    return BFSResult[V](
        source=source, order=tuple[V, ...](order), distances=distances, parents=parents
    )


def reconstruct_path[V: Hashable](
    result: BFSResult[V],
    target: V,
) -> list[V] | None:
    """Reconstruct a shortest path from `result.source` to `target`.

    Walks `result.parents` backward from `target` to `result.source`, then reverses.
    Returns `[result.source]` if `target == result.source`, or `None` if `target`
    was not reached during the search.
    """
    if target not in result.parents:
        return None
    path: list[V] = [target]
    parent = result.parents[target]
    while parent is not None:
        path.append(parent)
        parent = result.parents[parent]
    path.reverse()
    return path


def shortest_path[V: Hashable](
    graph: Graph[V],
    source: V,
    target: V,
) -> list[V] | None:
    """Return a minimum-edge path `[source, ..., target]`, or `None` if unreachable.

    Raises:
        KeyError: If `source` or `target` is not a vertex in `graph`.
    """
    if source not in graph.vertices() or target not in graph.vertices():
        raise KeyError("error")
    bfs_result = bfs(graph, source)
    return reconstruct_path(bfs_result, target)
