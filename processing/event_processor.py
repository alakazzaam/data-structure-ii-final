
import csv
from dataclasses import dataclass

from structures.min_heap import MinHeap
from structures.hash_table import HashTable
from structures.graph import Graph


@dataclass
class Event:
    timestamp: int
    user_id: str
    source_computer: str
    destination_computer: str
    event_id: str
    event_type: str = ""  


def event_sort_key(e):
    return (e.timestamp, e.event_id)


def sorted_by_time(events):
    heap = MinHeap(events, key=event_sort_key)
    out = []
    while not heap.is_empty():
        out.append(heap.extract_min())
    return out


def events_between(heap, start, end):
    work = heap.copy()
    out = []
    while not work.is_empty() and work.peek().timestamp <= end:
        e = work.extract_min()
        if e.timestamp >= start:
            out.append(e)
    return out


def parse_timestamp(text):
    text = text.strip()
    if ":" in text:
        h, m, s = (int(p) for p in text.split(":"))
        return h * 3600 + m * 60 + s
    return int(text)


def format_time(seconds):
    days, rem = divmod(seconds, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    base = f"{h:02d}:{m:02d}:{s:02d}"
    return f"d{days} {base}" if days else base


REQUIRED = ["timestamp", "user_id", "source_computer", "destination_computer"]


def load_events(path):
    events, errors = [], []
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        raise ValueError("CSV file is empty")
    try:
        parse_timestamp(rows[0][0])
        headerless = True
        start = 0
    except (ValueError, IndexError):
        headerless = False
        start = 1
        header = [h.strip().lower() for h in rows[0]]
        missing = [c for c in REQUIRED if c not in header]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        idx = {c: header.index(c) for c in REQUIRED}
        type_col = header.index("event_type") if "event_type" in header else None

    for line_no, row in enumerate(rows[start:], start=start + 1):
        try:
            if headerless:
                ts, user, src, dst = row[0], row[1], row[3], row[4]
                etype = row[8].strip().lower() if len(row) > 8 else ""
            else:
                ts, user, src, dst = (row[idx[c]] for c in REQUIRED)
                etype = row[type_col].strip().lower() if type_col is not None and type_col < len(row) else ""
            user, src, dst = user.strip(), src.strip(), dst.strip()
            if not (ts.strip() and user and src and dst):
                raise ValueError("empty required field")
            timestamp = parse_timestamp(ts)
        except (ValueError, IndexError) as exc:
            errors.append(f"line {line_no}: skipped ({exc})")
            continue
        event_id = f"EVT{len(events) + 1:05d}"
        events.append(Event(timestamp, user, src, dst, event_id, etype))
    return events, errors


def build_structures(events):
    heap = MinHeap(key=event_sort_key)
    user_index = HashTable()
    computer_index = HashTable()
    event_index = HashTable()
    graph = Graph()

    for e in events:
        heap.insert(e)
        user_index.insert(e.user_id, e)
        event_index.insert(e.event_id, e)
        computer_index.insert(e.source_computer, e)
        if e.destination_computer != e.source_computer:
            computer_index.insert(e.destination_computer, e)
        graph.add_node(e.user_id, "user")
        graph.add_node(e.source_computer, "computer")
        graph.add_node(e.destination_computer, "computer")
        graph.add_edge(e.user_id, e.source_computer)
        graph.add_edge(e.user_id, e.destination_computer)
    return heap, user_index, computer_index, event_index, graph
