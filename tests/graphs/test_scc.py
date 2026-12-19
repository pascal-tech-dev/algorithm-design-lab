"""Tests for Lesson 0006: strongly connected components."""

import pytest

from graphs.bfs import bfs
from graphs.dfs import has_cycle
from graphs.graph import Graph
from graphs.scc import condensation, strongly_connected_components
from graphs.topo import topological_sort_kahn


def _reach[V](graph: Graph[V], source: V) -> set[V]:
    return set(bfs(graph, source).order)


def _assert_scc[V](
    graph: Graph[V],
    components: list[frozenset[V]],
) -> None:
    vertices = set(graph.vertices())
    flat: set[V] = set()
    for component in components:
        assert component
        assert flat.isdisjoint(component)
        flat |= set(component)
    assert flat == vertices

    reverse = graph.transpose()
    for component in components:
        root = next(iter(component))
        mutual = _reach(graph, root) & _reach(reverse, root)
        assert mutual == set(component)
        for vertex in component:
            assert _reach(graph, vertex) & _reach(reverse, vertex) == set(component)

    condensed = condensation(graph)
    index = {
        component: position for position, component in enumerate(components)
    }
    assert set(condensed.vertices()) == set(components)
    for component in components:
        for successor in condensed.neighbors(component):
            assert index[component] < index[successor]

    expected: set[tuple[frozenset[V], frozenset[V]]] = set()
    label = {vertex: component for component in components for vertex in component}
    for u in vertices:
        for v in graph.neighbors(u):
            if label[u] != label[v]:
                expected.add((label[u], label[v]))
    actual = {
        (u, v)
        for u in condensed.vertices()
        for v in condensed.neighbors(u)
    }
    assert actual == expected
    assert condensed.directed
    assert has_cycle(condensed) is False
    assert topological_sort_kahn(condensed) is not None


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
            strongly_connected_components(g)
        with pytest.raises(ValueError):
            condensation(g)

    def test_empty_digraph(self) -> None:
        g: Graph[str] = Graph(directed=True)
        assert strongly_connected_components(g) == []
        condensed = condensation(g)
        assert condensed.directed
        assert condensed.vertex_count() == 0
        assert condensed.edge_count() == 0

    def test_single_vertex(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_vertex("A")
        components = strongly_connected_components(g)
        assert components == [frozenset({"A"})]
        _assert_scc(g, components)


class TestComponents:
    def test_chain_is_all_singletons(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("a", "b")
        g.add_edge("b", "c")
        _pin(g, ("c", "b", "a"), {"c": (), "b": ("c",), "a": ("b",)})

        real_transpose = g.transpose

        def pinned_transpose() -> Graph[str]:
            reverse = real_transpose()
            reverse.vertices = lambda: ("c", "b", "a")  # type: ignore[method-assign]
            nbrs = {
                vertex: tuple(reverse.neighbors(vertex))
                for vertex in reverse.vertices()
            }
            reverse.neighbors = lambda vertex: nbrs[vertex]  # type: ignore[method-assign]
            return reverse

        g.transpose = pinned_transpose  # type: ignore[method-assign]
        components = strongly_connected_components(g)
        assert set(components) == {
            frozenset({"a"}),
            frozenset({"b"}),
            frozenset({"c"}),
        }
        _assert_scc(g, components)

    def test_cycle_is_one_component(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in (("a", "b"), ("b", "c"), ("c", "a")):
            g.add_edge(u, v)
        components = strongly_connected_components(g)
        assert components == [frozenset({"a", "b", "c"})]
        _assert_scc(g, components)

    def test_two_cycle_is_one_component(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("B", "A")
        components = strongly_connected_components(g)
        assert set(components) == {frozenset({"A", "B"})}
        _assert_scc(g, components)

    def test_cycle_with_a_tail(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in (("a", "b"), ("b", "a"), ("b", "c")):
            g.add_edge(u, v)
        components = strongly_connected_components(g)
        assert set(components) == {frozenset({"a", "b"}), frozenset({"c"})}
        _assert_scc(g, components)
        condensed = condensation(g)
        assert condensed.has_edge(frozenset({"a", "b"}), frozenset({"c"}))
        assert condensed.edge_count() == 1

    def test_two_cycles_joined_one_way(self) -> None:
        g: Graph[int] = Graph(directed=True)
        for u, v in ((0, 1), (1, 0), (1, 2), (2, 3), (3, 2)):
            g.add_edge(u, v)
        components = strongly_connected_components(g)
        assert set(components) == {frozenset({0, 1}), frozenset({2, 3})}
        _assert_scc(g, components)

    def test_isolated_vertices_are_separate_components(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_vertex("x")
        g.add_vertex("y")
        components = strongly_connected_components(g)
        assert set(components) == {frozenset({"x"}), frozenset({"y"})}
        _assert_scc(g, components)

    def test_dag_condensation_keeps_every_edge(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in (("s", "a"), ("s", "b"), ("a", "t"), ("b", "t")):
            g.add_edge(u, v)
        components = strongly_connected_components(g)
        assert set(components) == {
            frozenset({vertex}) for vertex in ("s", "a", "b", "t")
        }
        _assert_scc(g, components)
        assert condensation(g).edge_count() == 4
