def print_traversal_tree(graph, start, max_depth=2, max_children=6, method="bfs"):

    order = graph.dfs(start, max_depth) if method == "dfs" else graph.bfs(start, max_depth)
    if not order:
        print(f"'{start}' is not in the graph.")
        return
    children = {}
    for node, _, parent in order:
        if parent is not None:
            children.setdefault(parent, []).append(node)

    def show(node, prefix, is_last, is_root=False):
        label = f"{node} ({graph.kind(node)}, {graph.degree(node)} links)"
        if is_root:
            print(label)
        else:
            print(prefix + ("── " if is_last else "── ") + label)
        kids = children.get(node, [])
        shown, hidden = kids[:max_children], len(kids) - max_children
        child_prefix = "" if is_root else prefix + ("    " if is_last else "│   ")
        for i, k in enumerate(shown):
            show(k, child_prefix, i == len(shown) - 1 and hidden <= 0)
        if hidden > 0:
            print(child_prefix + f"── ... and {hidden} more")

    show(start, "", True, is_root=True)
    print(f"\n{method.upper()} reached {len(order)} nodes within {max_depth} step(s).")


def event_histogram(events, buckets=12, width=40):
    from processing.event_processor import format_time
    if not events:
        return
    lo = min(e.timestamp for e in events)
    hi = max(e.timestamp for e in events)
    size = max(1, (hi - lo + 1 + buckets - 1) // buckets)
    counts = [0] * buckets
    for e in events:
        counts[min((e.timestamp - lo) // size, buckets - 1)] += 1
    peak = max(counts)
    for i, c in enumerate(counts):
        label = format_time(lo + i * size)
        print(f"{label:>10} | {'#' * round(c / peak * width):<{width}} {c}")
