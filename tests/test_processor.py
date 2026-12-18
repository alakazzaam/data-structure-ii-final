from processing.event_processor import (Event, build_structures, events_between,
                                        load_events, sorted_by_time)


def sample():
    return [Event(300, "U1", "C1", "C2", "EVT3", "fail"),
            Event(100, "U1", "C1", "C3", "EVT1", "success"),
            Event(200, "U2", "C2", "C3", "EVT2", "success")]


def test_sorted_by_time_and_interval():
    evs = sample()
    assert [e.event_id for e in sorted_by_time(evs)] == ["EVT1", "EVT2", "EVT3"]
    heap, *_ = build_structures(evs)
    assert [e.event_id for e in events_between(heap, 150, 300)] == ["EVT2", "EVT3"]
    assert len(heap) == 3 


def test_indexes():
    _, users, comps, events, graph = build_structures(sample())
    assert len(users.search("U1")) == 2
    assert len(comps.search("C3")) == 2
    assert events.search("EVT2")[0].user_id == "U2"
    assert graph.has_node("U2") and graph.kind("C1") == "computer"


def test_load_skips_bad_rows(tmp_path):
    f = tmp_path / "e.csv"
    f.write_text("timestamp,user_id,source_computer,destination_computer,event_type\n"
                 "10,U1,C1,C2,fail\n,U1,C1,C2,x\nabc,U1,C1,C2,x\n08:00:00,U2,C3,C4,success\n")
    events, errors = load_events(str(f))
    assert len(events) == 2 and len(errors) == 2
    assert events[0].event_type == "fail" and events[1].timestamp == 28800


def test_load_lanl_headerless(tmp_path):
    f = tmp_path / "auth.txt"
    f.write_text("5,U1@D,U1@D,C1,C2,Kerberos,Network,LogOn,Success\n")
    events, _ = load_events(str(f))
    assert events[0].user_id == "U1@D" and events[0].event_type == "success"
