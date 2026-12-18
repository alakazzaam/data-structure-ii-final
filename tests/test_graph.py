from structures.graph import Graph


def make():
    g = Graph()
    g.add_edge("U101", "PC001")
    g.add_edge("U101", "PC002")
    g.add_edge("U102", "PC001")
    g.add_edge("U103", "PC009") 
    return g


def test_edges_undirected_no_duplicates():
    g = make()
    assert g.add_edge("PC001", "U101") is False
    assert "U101" in g.neighbors("PC001")
    assert g.edge_count() == 4 and g.node_count() == 6


def test_bfs_levels():
    g = make()
    depths = {n: d for n, d, _ in g.bfs("U101")}
    assert depths == {"U101": 0, "PC001": 1, "PC002": 1, "U102": 2}


def test_bfs_max_depth_and_missing():
    g = make()
    assert {n for n, _, _ in g.bfs("U101", max_depth=1)} == {"U101", "PC001", "PC002"}
    assert g.bfs("zzz") == []


def test_dfs_order_and_reachability():
    g = Graph()
    g.add_edge("a", "b")
    g.add_edge("b", "c")
    g.add_edge("a", "d")
    assert [n for n, _, _ in g.dfs("a")] == ["a", "b", "c", "d"]
    g2 = make()
    assert {n for n, _, _ in g2.dfs("U101")} == {n for n, _, _ in g2.bfs("U101")}
    assert g2.dfs("zzz") == []
