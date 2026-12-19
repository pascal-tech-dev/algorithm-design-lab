"""Topological sorting on directed acyclic graphs.

Lesson 0005 exercise: reverse Full-DFS finish order, and Kahn's in-degree
queue. Both return one topological order, or None when the digraph has a
directed cycle. O(|V| + |E|).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable

from graphs import EdgeKind, dfs
from graphs.graph import Graph


def topological_sort_dfs[V: Hashable](graph: Graph[V]) -> tuple[V, ...] | None:
    """Return one topological order of a directed acyclic graph, or None.

    Raise ValueError if `graph` is undirected. A topological order is a
    property of a directed graph.

    Run `dfs` once. If any classified edge is `EdgeKind.BACK`, the digraph
    has a directed cycle and no topological order exists; return None.
    Otherwise return the reverse of `result.finish`. That sequence is
    reverse postorder: every tail sits before its head.

    The empty digraph returns ().
    """
    if not graph.directed:
        raise ValueError("graph must be directed")

    dfs_result = dfs(graph)
    if EdgeKind.BACK in dfs_result.edges.values():
        return None

    return tuple[V, ...](reversed(dfs_result.finish))


def topological_sort_kahn[V: Hashable](graph: Graph[V]) -> tuple[V, ...] | None:
    """Return one topological order by peeling sources, or None on a cycle.

    Raise ValueError if `graph` is undirected.

    Count in-degrees in one pass over `graph.vertices()` and
    `graph.neighbors`. `Graph.in_degree` rescans every vertex, so a call
    per vertex is quadratic. One adjacency pass stays in O(|V| + |E|).

    Seed a FIFO queue with the in-degree-0 vertices in `graph.vertices()`
    order. Remove from the front. When u→v drops v's remaining in-degree
    to 0, append v at the back, following `graph.neighbors(u)` order.

    Append each removed vertex to the order. The result contains every
    vertex. If the queue empties while some vertex is still absent, a
    directed cycle remains among the leftovers; return None.

    The empty digraph returns ().
    """
    if not graph.directed:
        raise ValueError("graph must be directed")

    indegree = dict.fromkeys(graph.vertices(), 0)
    for u in graph.vertices():
        for v in graph.neighbors(u):
            indegree[v] += 1

    queue = deque[V](v for v in graph.vertices() if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.neighbors(u):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    if len(order) != len(indegree):
        return None
    return tuple[V, ...](order)
