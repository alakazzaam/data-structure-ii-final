import csv
import random

random.seed(42)
rows = []
for _ in range(6000):
    ts = random.randint(0, 86399)
    u = f"U{random.randint(1, 60)}"
    src = f"C{random.randint(1, 40)}"
    dst = f"C{random.randint(1, 40)}"
    rows.append([ts, u, src, dst, "fail" if random.random() < 0.1 else "success"])
random.shuffle(rows)
rows[10] = ["", "U1", "C1", "C2", "success"]     
rows[500] = ["abc", "U2", "C3", "C4", "fail"]   
with open("data/events.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["timestamp", "user_id", "source_computer", "destination_computer", "event_type"])
    w.writerows(rows)
