"""Strongly connected components and the condensation DAG.

Lesson 0006 exercise: Kosaraju's two-pass search, then the condensation.
Both run in O(|V| + |E|) on a directed graph.
"""

from __future__ import annotations

from collections.abc import Hashable

from graphs import dfs
from graphs.graph import Graph


def strongly_connected_components[V: Hashable](
    graph: Graph[V],
) -> list[frozenset[V]]:
    """Partition `graph` into strongly connected components.

    Raise ValueError if `graph` is undirected. Strong connectivity is a
    property of a directed graph.

    Kosaraju, in the order this lab uses:
    1. `finish = dfs(graph).finish` is increasing exit order.
    2. Search `graph.transpose()`, starting seeds in reverse `finish`
       order. `dfs(transpose)` seeds in `vertices()` order, which is the
       wrong order, so write this sweep directly.
    3. Each search in step 2 reaches exactly one component.

    Return the components in the order step 2 discovers them. That order
    is a topological order of the condensation. The empty digraph returns
    []. A DAG returns one singleton per vertex.
    """
    if not graph.directed:
        raise ValueError("graph must be directed")

    dfs_result = dfs(graph)
    finish = dfs_result.finish
    transpose = graph.transpose()
    visited: set[V] = set()
    components: list[frozenset[V]] = []

    def visit(u: V, component: set[V]) -> None:
        visited.add(u)
        component.add(u)
        for v in transpose.neighbors(u):
            if v not in visited:
                visit(v, component)

    for seed in reversed(finish):
        if seed not in visited:
            component: set[V] = set()
            visit(seed, component)
            components.append(frozenset(component))

    return components


def condensation[V: Hashable](graph: Graph[V]) -> Graph[frozenset[V]]:
    """Return the condensation of `graph`: one vertex per strong component.

    Raise ValueError if `graph` is undirected.

    Each component is a frozenset, which is hashable, so it can be a
    vertex. Add a directed edge from component A to component B when
    A != B and `graph` has an edge from some vertex of A to some vertex
    of B. `Graph` is simple, so parallel edges collapse and there are no
    self-loops. The result is a DAG.

    The empty digraph returns an empty directed graph.
    """
    if not graph.directed:
        raise ValueError("graph must be directe")

    components = strongly_connected_components(graph)

    label: dict[V, frozenset[V]] = {}
    for component in components:
        for v in component:
            label[v] = component

    result = Graph[V](directed=True)
    for component in components:
        result.add_vertex(component)

    for u in graph.vertices():
        for v in graph.neighbors(u):
            if label[u] != label[v]:
                result.add_edge(label[u], label[v])

    return result
