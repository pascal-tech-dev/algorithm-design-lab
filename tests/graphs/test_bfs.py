"""Tests for Lesson 0002: Breadth-First Search and unweighted shortest paths."""

import pytest

from graphs.bfs import bfs, reconstruct_path, shortest_path
from graphs.graph import Graph


def _assert_valid_path[V](graph: Graph[V], path: list[V], source: V, target: V) -> None:
    assert path[0] == source
    assert path[-1] == target
    for u, v in zip(path, path[1:], strict=False):
        assert graph.has_edge(u, v)


class TestBFSUndirected:
    def test_single_vertex_graph(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("S")

        res = bfs(g, "S")
        assert res.source == "S"
        assert res.order == ("S",)
        assert res.distances == {"S": 0}
        assert res.parents == {"S": None}
        assert reconstruct_path(res, "S") == ["S"]

    def test_missing_source_raises_key_error(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("A")
        with pytest.raises(KeyError):
            bfs(g, "MISSING")

    def test_layers_distances_and_non_decreasing_order(self) -> None:
        # S connected to A, B (L1); A-B (same layer); A-C, B-C, B-D (L2); C-T (L3)
        # X-Y is a disconnected component.
        g: Graph[str] = Graph()
        for u, v in [
            ("S", "A"),
            ("S", "B"),
            ("A", "B"),
            ("A", "C"),
            ("B", "C"),
            ("B", "D"),
            ("C", "T"),
            ("X", "Y"),
        ]:
            g.add_edge(u, v)

        res = bfs(g, "S")

        assert res.distances == {
            "S": 0,
            "A": 1,
            "B": 1,
            "C": 2,
            "D": 2,
            "T": 3,
        }
        # Disconnected component must not appear
        assert "X" not in res.distances
        assert "Y" not in res.parents

        # Discovery order must visit vertices in non-decreasing distance order
        assert len(res.order) == 6
        assert set(res.order) == set(res.distances)
        ordered_dists = [res.distances[v] for v in res.order]
        assert ordered_dists == sorted(ordered_dists)

        # Undirected BFS layer property: for every reachable edge {u, v}, |d[u]-d[v]|<=1
        for u in res.distances:
            for v in g.neighbors(u):
                assert abs(res.distances[u] - res.distances[v]) <= 1

        # Parent-pointer tree invariant: each non-source points to an earlier layer
        assert res.parents["S"] is None
        for v, dist in res.distances.items():
            if v != "S":
                p = res.parents[v]
                assert p is not None
                assert g.has_edge(p, v)
                assert res.distances[p] == dist - 1

    def test_cycle_does_not_loop_infinitely(self) -> None:
        g: Graph[int] = Graph()
        for i in range(6):
            g.add_edge(i, (i + 1) % 6)

        res = bfs(g, 0)
        assert res.distances == {0: 0, 1: 1, 5: 1, 2: 2, 4: 2, 3: 3}
        assert len(res.order) == 6


class TestBFSDirected:
    def test_directed_reachability_and_back_edge_layer_jump(self) -> None:
        # 0 -> 1 -> 2 -> 3, plus back-edge 3 -> 0 (jumps back 3 layers!)
        # 4 -> 0 cannot be reached from 0.
        g: Graph[int] = Graph(directed=True)
        for u, v in [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0)]:
            g.add_edge(u, v)

        res = bfs(g, 0)
        assert res.distances == {0: 0, 1: 1, 2: 2, 3: 3}
        assert res.order == (0, 1, 2, 3)
        assert 4 not in res.distances

        # Directed layer property: for reachable u and edge (u, v), d[v] <= d[u]+1
        for u in res.distances:
            for v in g.neighbors(u):
                assert res.distances[v] <= res.distances[u] + 1


class TestShortestPath:
    def test_shortest_path_picks_minimum_hop_route(self) -> None:
        # Two routes from S to T:
        #   long:  S - A - B - C - T (4 edges)
        #   short: S - X - T         (2 edges)
        g: Graph[str] = Graph()
        for u, v in [
            ("S", "A"),
            ("A", "B"),
            ("B", "C"),
            ("C", "T"),
            ("S", "X"),
            ("X", "T"),
        ]:
            g.add_edge(u, v)

        path = shortest_path(g, "S", "T")
        assert path == ["S", "X", "T"]
        _assert_valid_path(g, path, "S", "T")

    def test_shortest_path_same_source_and_target(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("S")
        assert shortest_path(g, "S", "S") == ["S"]

    def test_shortest_path_unreachable_returns_none(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_vertex("C")

        assert shortest_path(g, "B", "A") is None
        assert shortest_path(g, "A", "C") is None

        res = bfs(g, "A")
        assert reconstruct_path(res, "C") is None

    def test_shortest_path_missing_endpoint_raises_key_error(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")

        with pytest.raises(KeyError):
            shortest_path(g, "MISSING", "A")
        with pytest.raises(KeyError):
            shortest_path(g, "A", "MISSING")

    def test_multiple_equal_shortest_paths_returns_any_optimal_one(self) -> None:
        # Diamond: S - A - T and S - B - T (both length 2)
        g: Graph[str] = Graph()
        for u, v in [("S", "A"), ("S", "B"), ("A", "T"), ("B", "T")]:
            g.add_edge(u, v)

        path = shortest_path(g, "S", "T")
        assert path is not None
        assert len(path) == 3  # 2 edges
        _assert_valid_path(g, path, "S", "T")
