"""Tests for Lesson 0003: connected components and bipartiteness."""

import pytest

from graphs.components import bipartite_check, connected_components
from graphs.graph import Graph


def _assert_partition[V](graph: Graph[V], components: list[frozenset[V]]) -> None:
    vertices = graph.vertices()
    flat: set[V] = set()
    for comp in components:
        assert len(comp) > 0
        assert flat.isdisjoint(comp)
        flat |= set(comp)
    assert flat == set(vertices)

    # Vertices in the same component are mutually reachable (via BFS-sized check)
    label = {v: i for i, comp in enumerate(components) for v in comp}
    for u in vertices:
        for v in graph.neighbors(u):
            assert label[u] == label[v]


def _assert_proper_coloring[V](graph: Graph[V], colors: dict[V, int]) -> None:
    assert set(colors) == set(graph.vertices())
    assert set(colors.values()) <= {0, 1}
    for u in graph.vertices():
        for v in graph.neighbors(u):
            assert colors[u] != colors[v]


def _assert_odd_cycle[V](graph: Graph[V], cycle: list[V]) -> None:
    # Accept either open [v0,...,vk] with edge vk-v0, or closed [v0,...,v0]
    verts = cycle[:-1] if len(cycle) >= 2 and cycle[0] == cycle[-1] else cycle
    assert len(verts) >= 3
    assert len(verts) % 2 == 1  # odd number of vertices = odd length cycle
    assert len(set(verts)) == len(verts)  # simple
    for u, v in zip(verts, verts[1:], strict=False):
        assert graph.has_edge(u, v)
    assert graph.has_edge(verts[-1], verts[0])


class TestConnectedComponents:
    def test_directed_raises(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        with pytest.raises(ValueError):
            connected_components(g)

    def test_empty_graph(self) -> None:
        g: Graph[str] = Graph()
        assert connected_components(g) == []

    def test_all_isolated(self) -> None:
        g: Graph[int] = Graph()
        for v in range(4):
            g.add_vertex(v)
        comps = connected_components(g)
        _assert_partition(g, comps)
        assert sorted(len(c) for c in comps) == [1, 1, 1, 1]

    def test_two_components_and_isolate(self) -> None:
        g: Graph[str] = Graph()
        for u, v in [("A", "B"), ("B", "C"), ("D", "E")]:
            g.add_edge(u, v)
        g.add_vertex("F")

        comps = connected_components(g)
        _assert_partition(g, comps)
        sizes = sorted(len(c) for c in comps)
        assert sizes == [1, 2, 3]
        by_size = {len(c): c for c in comps}
        assert by_size[3] == frozenset({"A", "B", "C"})
        assert by_size[2] == frozenset({"D", "E"})
        assert by_size[1] == frozenset({"F"})

    def test_single_connected_graph(self) -> None:
        g: Graph[int] = Graph()
        for u, v in [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]:
            g.add_edge(u, v)
        comps = connected_components(g)
        assert len(comps) == 1
        assert comps[0] == frozenset({0, 1, 2, 3})


class TestBipartiteCheck:
    def test_directed_raises(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        with pytest.raises(ValueError):
            bipartite_check(g)

    def test_empty_and_single_vertex(self) -> None:
        empty: Graph[str] = Graph()
        res = bipartite_check(empty)
        assert res.is_bipartite is True
        assert res.colors == {}
        assert res.odd_cycle is None

        single: Graph[str] = Graph()
        single.add_vertex("A")
        res = bipartite_check(single)
        assert res.is_bipartite is True
        assert res.colors == {"A": 0} or res.colors == {"A": 1}
        assert res.odd_cycle is None

    def test_tree_is_bipartite(self) -> None:
        g: Graph[str] = Graph()
        for u, v in [("S", "A"), ("S", "B"), ("A", "C"), ("B", "D")]:
            g.add_edge(u, v)
        res = bipartite_check(g)
        assert res.is_bipartite is True
        assert res.odd_cycle is None
        assert res.colors is not None
        _assert_proper_coloring(g, res.colors)

    def test_even_cycle_is_bipartite(self) -> None:
        g: Graph[int] = Graph()
        for i in range(6):
            g.add_edge(i, (i + 1) % 6)
        res = bipartite_check(g)
        assert res.is_bipartite is True
        assert res.colors is not None
        _assert_proper_coloring(g, res.colors)

    def test_triangle_is_not_bipartite(self) -> None:
        g: Graph[str] = Graph()
        for u, v in [("A", "B"), ("B", "C"), ("C", "A")]:
            g.add_edge(u, v)
        res = bipartite_check(g)
        assert res.is_bipartite is False
        assert res.colors is None
        assert res.odd_cycle is not None
        _assert_odd_cycle(g, res.odd_cycle)

    def test_odd_cycle_plus_pendant(self) -> None:
        # C5 with a pendant leaf — still not bipartite
        g: Graph[int] = Graph()
        for i in range(5):
            g.add_edge(i, (i + 1) % 5)
        g.add_edge(0, 99)
        res = bipartite_check(g)
        assert res.is_bipartite is False
        assert res.odd_cycle is not None
        _assert_odd_cycle(g, res.odd_cycle)

    def test_disconnected_mixed_components(self) -> None:
        # Component 1: even cycle (bipartite). Component 2: triangle (not).
        g: Graph[str] = Graph()
        for u, v in [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")]:
            g.add_edge(u, v)
        for u, v in [("X", "Y"), ("Y", "Z"), ("Z", "X")]:
            g.add_edge(u, v)
        res = bipartite_check(g)
        assert res.is_bipartite is False
        assert res.odd_cycle is not None
        _assert_odd_cycle(g, res.odd_cycle)
        # Witness cycle must live entirely inside the triangle component
        verts = (
            res.odd_cycle[:-1]
            if res.odd_cycle[0] == res.odd_cycle[-1]
            else res.odd_cycle
        )
        assert set(verts) <= {"X", "Y", "Z"}
