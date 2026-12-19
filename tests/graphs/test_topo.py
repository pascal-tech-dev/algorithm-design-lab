"""Tests for Lesson 0005: DAGs and topological sorting."""

import pytest

from graphs.dfs import dfs
from graphs.graph import Graph
from graphs.topo import topological_sort_dfs, topological_sort_kahn


def _assert_topological[V](graph: Graph[V], order: tuple[V, ...] | None) -> None:
    """Every edge points forward, and the ends are a source and a sink."""
    assert order is not None
    vertices = set(graph.vertices())
    assert len(order) == len(vertices)
    assert set(order) == vertices
    index = {vertex: position for position, vertex in enumerate(order)}
    indegree = dict.fromkeys(vertices, 0)
    outdegree = dict.fromkeys(vertices, 0)
    for u in vertices:
        for v in graph.neighbors(u):
            assert index[u] < index[v]
            indegree[v] += 1
            outdegree[u] += 1
    if order:
        assert indegree[order[0]] == 0
        assert outdegree[order[-1]] == 0


def _both[V](graph: Graph[V]) -> tuple[tuple[V, ...], tuple[V, ...]]:
    by_dfs = topological_sort_dfs(graph)
    by_kahn = topological_sort_kahn(graph)
    _assert_topological(graph, by_dfs)
    _assert_topological(graph, by_kahn)
    assert by_dfs is not None
    assert by_kahn is not None
    return by_dfs, by_kahn


def _pin[V](
    graph: Graph[V],
    seeds: tuple[V, ...],
    nbrs: dict[V, tuple[V, ...]],
) -> None:
    graph.vertices = lambda: seeds  # type: ignore[method-assign]
    graph.neighbors = lambda vertex: nbrs[vertex]  # type: ignore[method-assign]


class TestContract:
    def test_undirected_graph_is_rejected(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")
        with pytest.raises(ValueError):
            topological_sort_dfs(g)
        with pytest.raises(ValueError):
            topological_sort_kahn(g)

    def test_empty_digraph(self) -> None:
        g: Graph[str] = Graph(directed=True)
        assert topological_sort_dfs(g) == ()
        assert topological_sort_kahn(g) == ()

    def test_single_vertex(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_vertex("A")
        assert topological_sort_dfs(g) == ("A",)
        assert topological_sort_kahn(g) == ("A",)


class TestAcyclic:
    def test_chain_is_the_unique_order(self) -> None:
        g: Graph[int] = Graph(directed=True)
        for i in range(4):
            g.add_edge(i, i + 1)
        by_dfs, by_kahn = _both(g)
        assert by_dfs == (0, 1, 2, 3, 4)
        assert by_kahn == (0, 1, 2, 3, 4)
        assert by_dfs == tuple(reversed(dfs(g).finish))

    def test_isolated_vertices_may_appear_in_any_order(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for vertex in ("a", "b", "c"):
            g.add_vertex(vertex)
        by_dfs, by_kahn = _both(g)
        assert set(by_dfs) == {"a", "b", "c"}
        assert set(by_kahn) == {"a", "b", "c"}

    def test_chord_is_still_a_dag(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in (("s", "a"), ("a", "t"), ("s", "t")):
            g.add_edge(u, v)
        by_dfs, by_kahn = _both(g)
        assert by_dfs == ("s", "a", "t")
        assert by_kahn == ("s", "a", "t")

    def test_two_components_both_yield_a_valid_order(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("a", "b")
        g.add_edge("c", "d")
        _both(g)

    def test_dfs_method_reverses_finish_and_not_discovery(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("a", "c")
        g.add_edge("b", "c")
        _pin(g, ("a", "b", "c"), {"a": ("c",), "b": ("c",), "c": ()})
        result = dfs(g)
        order = topological_sort_dfs(g)
        assert order == tuple(reversed(result.finish))
        assert order == ("b", "a", "c")
        assert order != tuple(reversed(result.discovery))
        _assert_topological(g, order)

    def test_pinned_diamond_dfs_and_kahn_disagree(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in (("s", "a"), ("s", "b"), ("a", "t"), ("b", "t")):
            g.add_edge(u, v)
        _pin(
            g,
            ("s", "a", "b", "t"),
            {"s": ("a", "b"), "a": ("t",), "b": ("t",), "t": ()},
        )
        by_dfs, by_kahn = _both(g)
        assert by_dfs == ("s", "b", "a", "t")
        assert by_kahn == ("s", "a", "b", "t")
        assert by_dfs == tuple(reversed(dfs(g).finish))

    def test_kahn_counts_edges_in_one_pass(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("s", "a")
        g.add_edge("a", "t")

        def _quadratic(vertex: str) -> int:
            raise AssertionError(
                f"count in-degrees from the adjacency lists, not in_degree({vertex})"
            )

        g.in_degree = _quadratic  # type: ignore[method-assign]
        order = topological_sort_kahn(g)
        _assert_topological(g, order)
        assert order == ("s", "a", "t")


class TestCycles:
    def test_directed_cycle_returns_none(self) -> None:
        g: Graph[int] = Graph(directed=True)
        for i in range(5):
            g.add_edge(i, (i + 1) % 5)
        assert topological_sort_dfs(g) is None
        assert topological_sort_kahn(g) is None

    def test_two_cycle_returns_none(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("B", "A")
        assert topological_sort_dfs(g) is None
        assert topological_sort_kahn(g) is None

    def test_source_into_a_cycle_is_not_a_prefix(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("a", "b")
        g.add_edge("b", "c")
        g.add_edge("c", "b")
        assert topological_sort_dfs(g) is None
        assert topological_sort_kahn(g) is None
