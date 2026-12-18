import random
import time

from processing.event_processor import Event, build_structures, event_sort_key
from structures.min_heap import MinHeap


def make_events(n, seed=1):
    rnd = random.Random(seed)
    users, comps = max(50, n // 50), max(30, n // 100)
    return [Event(rnd.randint(0, 86399), f"U{rnd.randint(1, users)}",
                  f"C{rnd.randint(1, comps)}", f"C{rnd.randint(1, comps)}", f"EVT{i + 1:05d}")
            for i in range(n)]


def _time(fn):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t


def run_scaling_benchmark(sizes=(1000, 5000, 10000, 50000), lookups=100):
    print(f"\nTimes in seconds. Hash/linear columns = up to {lookups} user lookups.\n")
    head = f"{'Events':>7} | {'Heap':>8} {'sorted()':>9} | {'Hash':>8} {'Linear':>8} | {'BFS':>8} {'DFS':>8}"
    print(head)
    print("-" * len(head))
    for n in sizes:
        events = make_events(n)

        def heap_sort():
            h = MinHeap(key=event_sort_key)
            for e in events:
                h.insert(e)
            while not h.is_empty():
                h.extract_min()

        _, user_index, _, _, graph = build_structures(events)
        all_users = sorted({e.user_id for e in events})
        users = random.Random(2).sample(all_users, min(lookups, len(all_users)))
        start = users[0]
        t_heap = _time(heap_sort)
        t_sort = _time(lambda: sorted(events, key=event_sort_key))
        t_hash = _time(lambda: [user_index.search(u) for u in users])
        t_lin = _time(lambda: [[e for e in events if e.user_id == u] for u in users])
        t_bfs = _time(lambda: graph.bfs(start))
        t_dfs = _time(lambda: graph.dfs(start))
        print(f"{n:>7} | {t_heap:>8.4f} {t_sort:>9.4f} | {t_hash:>8.4f} {t_lin:>8.4f} | "
              f"{t_bfs:>8.4f} {t_dfs:>8.4f}")
