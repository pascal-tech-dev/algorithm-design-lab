"""Tests for Lesson 0004: depth-first search and edge classification."""

from graphs.components import connected_components
from graphs.dfs import DFSResult, EdgeKind, dfs, has_cycle
from graphs.graph import Graph


def _oracle[V](result: DFSResult[V], u: V, v: V) -> EdgeKind:
    """Edge class implied by clocks and parent pointers (Erickson 6.1)."""
    pu, fu = result.pre[u], result.post[u]
    pv, fv = result.pre[v], result.post[v]
    if result.parents[v] == u and pu < pv < fv < fu:
        return EdgeKind.TREE
    if pu < pv < fv < fu:
        return EdgeKind.FORWARD
    if pv < pu < fu < fv:
        return EdgeKind.BACK
    if fv < pu:
        return EdgeKind.CROSS
    raise AssertionError(
        f"impossible interval for {(u, v)}: [{pu}, {fu}] vs [{pv}, {fv}]"
    )


def _root[V](result: DFSResult[V], v: V) -> V:
    seen: set[V] = set()
    cur = v
    while result.parents[cur] is not None:
        assert cur not in seen
        seen.add(cur)
        parent = result.parents[cur]
        assert parent is not None
        cur = parent
    return cur


def _assert_dfs_invariants[V](graph: Graph[V], result: DFSResult[V]) -> None:
    vertices = set(graph.vertices())
    n = len(vertices)
    assert set(result.pre) == vertices
    assert set(result.post) == vertices
    assert set(result.parents) == vertices

    stamps = [*result.pre.values(), *result.post.values()]
    assert sorted(stamps) == list(range(2 * n))
    for v in vertices:
        assert result.pre[v] < result.post[v]

    for u in vertices:
        for v in vertices:
            if u == v:
                continue
            pu, fu = result.pre[u], result.post[u]
            pv, fv = result.pre[v], result.post[v]
            nested = (pu < pv and fv < fu) or (pv < pu and fu < fv)
            disjoint = fu < pv or fv < pu
            assert nested or disjoint

    roots = [v for v, parent in result.parents.items() if parent is None]
    tree_edges = {
        (parent, v) for v, parent in result.parents.items() if parent is not None
    }
    assert len(tree_edges) == n - len(roots)
    for parent, v in tree_edges:
        assert graph.has_edge(parent, v)
        assert result.pre[parent] < result.pre[v] < result.post[v] < result.post[parent]
        assert result.edges[(parent, v)] == EdgeKind.TREE
        assert _root(result, v) in roots

    if n:
        assert result.parents[result.discovery[0]] is None
        assert result.parents[result.finish[-1]] is None
    assert result.discovery == tuple(sorted(vertices, key=result.pre.__getitem__))
    assert result.finish == tuple(sorted(vertices, key=result.post.__getitem__))

    expected_directed: set[tuple[V, V]] = set()
    expected_undirected: set[frozenset[V]] = set()
    for u in vertices:
        for v in vertices:
            if u != v and graph.has_edge(u, v):
                if graph.directed:
                    expected_directed.add((u, v))
                else:
                    expected_undirected.add(frozenset((u, v)))

    if graph.directed:
        assert set(result.edges) == expected_directed
    else:
        assert {frozenset(edge) for edge in result.edges} == expected_undirected
        assert len(result.edges) == len(expected_undirected)
        assert set(result.edges.values()) <= {EdgeKind.TREE, EdgeKind.BACK}

    for (u, v), kind in result.edges.items():
        assert graph.has_edge(u, v)
        assert kind == _oracle(result, u, v)

    assert has_cycle(graph) == (EdgeKind.BACK in result.edges.values())


class TestDFSStructure:
    def test_empty_graph(self) -> None:
        g: Graph[str] = Graph()
        res = dfs(g)
        assert res.pre == {}
        assert res.post == {}
        assert res.parents == {}
        assert res.discovery == ()
        assert res.finish == ()
        assert res.edges == {}
        assert has_cycle(g) is False

    def test_single_vertex(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("A")
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        assert res.pre == {"A": 0}
        assert res.post == {"A": 1}
        assert res.parents == {"A": None}
        assert res.edges == {}
        assert has_cycle(g) is False

    def test_two_isolated_vertices_are_two_roots(self) -> None:
        g: Graph[int] = Graph()
        g.add_vertex(1)
        g.add_vertex(2)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        assert sum(parent is None for parent in res.parents.values()) == 2
        assert res.edges == {}
        assert has_cycle(g) is False


class TestUndirected:
    def test_forest_matches_components_and_has_no_back_edge(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")
        g.add_edge("B", "C")
        g.add_edge("D", "E")
        g.add_vertex("F")

        res = dfs(g)
        _assert_dfs_invariants(g, res)

        groups: dict[str, set[str]] = {}
        for v in res.parents:
            groups.setdefault(_root(res, v), set()).add(v)
        assert {frozenset(members) for members in groups.values()} == set(
            connected_components(g)
        )
        assert set(res.edges.values()) == {EdgeKind.TREE}
        assert has_cycle(g) is False

    def test_single_edge_does_not_count_the_parent_return(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        assert list(res.edges.values()) == [EdgeKind.TREE]
        assert has_cycle(g) is False

    def test_triangle_has_one_back_edge(self) -> None:
        g: Graph[str] = Graph()
        for u, v in [("A", "B"), ("B", "C"), ("C", "A")]:
            g.add_edge(u, v)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        kinds = list(res.edges.values())
        assert kinds.count(EdgeKind.TREE) == 2
        assert kinds.count(EdgeKind.BACK) == 1
        assert has_cycle(g) is True


class TestDirected:
    def test_path_has_no_back_or_forward_edge(self) -> None:
        g: Graph[int] = Graph(directed=True)
        for i in range(5):
            g.add_edge(i, i + 1)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        assert EdgeKind.BACK not in res.edges.values()
        assert EdgeKind.FORWARD not in res.edges.values()
        assert has_cycle(g) is False

    def test_cycle_has_exactly_one_back_edge(self) -> None:
        g: Graph[int] = Graph(directed=True)
        n = 5
        for i in range(n):
            g.add_edge(i, (i + 1) % n)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        kinds = list(res.edges.values())
        assert kinds.count(EdgeKind.BACK) == 1
        assert kinds.count(EdgeKind.TREE) == n - 1
        assert EdgeKind.FORWARD not in kinds
        assert EdgeKind.CROSS not in kinds
        assert sum(parent is None for parent in res.parents.values()) == 1
        assert has_cycle(g) is True

    def test_two_cycle_is_a_real_back_edge(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("B", "A")
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        kinds = list(res.edges.values())
        assert kinds.count(EdgeKind.TREE) == 1
        assert kinds.count(EdgeKind.BACK) == 1
        assert has_cycle(g) is True

    def test_dag_chord_is_forward_or_cross_never_back(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in [("s", "a"), ("a", "t"), ("s", "t")]:
            g.add_edge(u, v)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        kinds = set(res.edges.values())
        assert EdgeKind.BACK not in kinds
        assert kinds & {EdgeKind.FORWARD, EdgeKind.CROSS}
        assert has_cycle(g) is False

    def test_edges_into_a_finished_vertex_are_cross(self) -> None:
        g: Graph[int] = Graph(directed=True)
        g.add_edge(0, 2)
        g.add_edge(1, 2)
        res = dfs(g)
        _assert_dfs_invariants(g, res)
        kinds = set(res.edges.values())
        assert EdgeKind.CROSS in kinds
        assert EdgeKind.BACK not in kinds
        assert EdgeKind.FORWARD not in kinds
        assert has_cycle(g) is False

    def test_pinned_scan_matches_the_lesson_figure(self) -> None:
        g: Graph[str] = Graph(directed=True)
        for u, v in [
            ("s", "u"),
            ("u", "v"),
            ("v", "t"),
            ("v", "u"),
            ("s", "v"),
            ("s", "w"),
            ("w", "t"),
        ]:
            g.add_edge(u, v)

        seeds = ("s", "u", "v", "t", "w")
        nbrs = {
            "s": ("u", "v", "w"),
            "u": ("v",),
            "v": ("t", "u"),
            "t": (),
            "w": ("t",),
        }
        g.vertices = lambda: seeds  # type: ignore[method-assign]
        g.neighbors = lambda vertex: nbrs[vertex]  # type: ignore[method-assign]

        res = dfs(g)
        _assert_dfs_invariants(g, res)
        assert res.pre == {"s": 0, "u": 1, "v": 2, "t": 3, "w": 7}
        assert res.post == {"s": 9, "u": 6, "v": 5, "t": 4, "w": 8}
        assert res.parents == {"s": None, "u": "s", "v": "u", "t": "v", "w": "s"}
        assert res.discovery == ("s", "u", "v", "t", "w")
        assert res.finish == ("t", "v", "u", "w", "s")
        assert res.edges == {
            ("s", "u"): EdgeKind.TREE,
            ("u", "v"): EdgeKind.TREE,
            ("v", "t"): EdgeKind.TREE,
            ("v", "u"): EdgeKind.BACK,
            ("s", "v"): EdgeKind.FORWARD,
            ("s", "w"): EdgeKind.TREE,
            ("w", "t"): EdgeKind.CROSS,
        }
        assert has_cycle(g) is True
