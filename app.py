import sys

from processing.event_processor import (load_events, build_structures, format_time,
                                        parse_timestamp, sorted_by_time, events_between)
from processing.benchmark import run_scaling_benchmark
from visualization.graph_view import print_traversal_tree, event_histogram


def print_events(events, limit=30):
    print(f"{'Event ID':<10} {'Time':<12} {'User':<14} {'Source':<12} {'Destination':<12} {'Type':<8}")
    print("-" * 70)
    for e in events[:limit]:
        print(f"{e.event_id:<10} {format_time(e.timestamp):<12} {e.user_id:<14} "
              f"{e.source_computer:<12} {e.destination_computer:<12} {e.event_type:<8}")
    if len(events) > limit:
        print(f"... and {len(events) - limit} more")


def dashboard(events, graph):
    users = {e.user_id for e in events}
    comps = {c for e in events for c in (e.source_computer, e.destination_computer)}
    print(f"\nTotal events:     {len(events)}")
    print(f"Unique users:     {len(users)}")
    print(f"Unique computers: {len(comps)}")
    print(f"Graph:            {graph.node_count()} nodes, {graph.edge_count()} edges")
    types = {}
    for e in events:
        if e.event_type:
            types[e.event_type] = types.get(e.event_type, 0) + 1
    if types:
        print("Event types:      " + ", ".join(f"{k}: {v}" for k, v in sorted(types.items())))
    print("\nEvents over time:")
    event_histogram(events)


def explore_chronological(heap):
    n = ask_int("How many earliest events to show? [10]: ", 10)
    work = heap.copy() 
    out = []
    while not work.is_empty() and len(out) < n:
        out.append(work.extract_min())
    print()
    print_events(out, limit=n)


def search(user_index, computer_index, event_index):
    key = input("Enter user ID, computer ID or event ID: ").strip()
    results = (user_index.search(key) or computer_index.search(key)
               or event_index.search(key) or event_index.search(key.upper()))
    if not results:
        print("No events found.")
        return
    ordered = sorted_by_time(results)  
    print(f"\n{len(ordered)} event(s) for '{key}':\n")
    print_events(ordered)


def time_interval(heap):
    try:
        start = parse_timestamp(input("Start (HH:MM:SS or seconds): "))
        end = parse_timestamp(input("End   (HH:MM:SS or seconds): "))
    except ValueError:
        print("Invalid time.")
        return
    found = events_between(heap, start, end)
    print(f"\n{len(found)} event(s) between {format_time(start)} and {format_time(end)}:\n")
    print_events(found)


def relationships(graph):
    start = input("Enter user ID or computer ID: ").strip()
    if not graph.has_node(start):
        print("Not found in graph.")
        return
    method = "dfs" if input("Method - [b]fs or [d]fs? [b]: ").strip().lower().startswith("d") else "bfs"
    depth = ask_int("Depth (1-4) [2]: ", 2)
    print()
    print_traversal_tree(graph, start, max_depth=depth, method=method)


def ask_int(prompt, default):
    try:
        return int(input(prompt).strip() or default)
    except ValueError:
        return default


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/events.csv"
    try:
        events, errors = load_events(path)
    except (OSError, ValueError) as exc:
        print(f"Could not load '{path}': {exc}")
        return
    print(f"Loaded {len(events)} events from {path}.")
    if errors:
        print(f"{len(errors)} invalid row(s) skipped, e.g.: {errors[0]}")
    heap, user_index, computer_index, event_index, graph = build_structures(events)

    menu = ("\n=== Digital Forensics Engine ===\n"
            "1) Dashboard\n2) Chronological events\n3) Search (user / computer / event ID)\n"
            "4) Time interval\n5) Relationship explorer (BFS / DFS)\n"
            "6) Performance benchmark\n0) Quit\n> ")
    while True:
        choice = input(menu).strip()
        if choice == "1":
            dashboard(events, graph)
        elif choice == "2":
            explore_chronological(heap)
        elif choice == "3":
            search(user_index, computer_index, event_index)
        elif choice == "4":
            time_interval(heap)
        elif choice == "5":
            relationships(graph)
        elif choice == "6":
            run_scaling_benchmark()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
