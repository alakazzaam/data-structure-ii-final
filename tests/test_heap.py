import random
from structures.min_heap import MinHeap


def test_extract_in_sorted_order():
    data = [random.randint(0, 1000) for _ in range(300)]
    h = MinHeap()
    for x in data:
        h.insert(x)
    assert [h.extract_min() for _ in range(len(data))] == sorted(data)


def test_peek_does_not_remove():
    h = MinHeap([5, 3, 8])
    assert h.peek() == 3 and len(h) == 3


def test_build_heap_and_key():
    h = MinHeap([(3, "c"), (1, "a"), (2, "b")], key=lambda t: t[0])
    assert h.extract_min() == (1, "a")


def test_empty_raises():
    h = MinHeap()
    for fn in (h.peek, h.extract_min):
        try:
            fn()
            assert False
        except IndexError:
            pass


def test_copy_is_independent():
    h = MinHeap([2, 1])
    c = h.copy()
    c.extract_min()
    assert len(h) == 2 and len(c) == 1
