from structures.hash_table import HashTable


def test_insert_and_search():
    t = HashTable()
    t.insert("U101", "EVT1")
    t.insert("U101", "EVT3")
    assert t.search("U101") == ["EVT1", "EVT3"]
    assert t.search("nope") == []


def test_delete():
    t = HashTable()
    t.insert("a", 1)
    assert t.delete("a") is True
    assert t.delete("a") is False
    assert "a" not in t and len(t) == 0


def test_collisions_and_resize():
    t = HashTable(capacity=2)
    for i in range(500):
        t.insert(f"k{i}", i)
    assert len(t) == 500
    assert all(t.search(f"k{i}") == [i] for i in range(500))
    assert len(t.keys()) == 500
