#!/usr/bin/env python3
"""SLR v6: relabel the 52 selected primary studies contiguously as R001..R052.

No selection decisions change from v5 (52 selected studies: 18 crypto, 9 ledger,
15 finance, 10 cyber). Removes the seven skipped identifiers (R024, R035, R036,
R040, R051, R053, R058) left after v5 EC5/EC3 pruning and records the exact
v5 -> v6 mapping in rid-map-v5-to-v6.json.
"""
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "master-studies-selected-v5.csv"
DST = HERE / "master-studies-selected-v6.csv"
MAP_OUT = HERE / "rid-map-v5-to-v6.json"
STATS_OUT = HERE / "selection-stats-v6.json"

with open(SRC, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

selected = [r for r in rows if r.get("pk_decision") == "select"]
assert len(selected) == 52, f"Expected 52 selected studies, got {len(selected)}"

# Sort selected studies by their v5 rid order so relabeling is monotonic
selected_sorted = sorted(selected, key=lambda r: int(r["rid"][1:]))
sid_to_new_rid = {}
v5_to_v6 = {}
for idx, r in enumerate(selected_sorted, start=1):
    new_rid = f"R{idx:03d}"
    sid_to_new_rid[r["sid"]] = new_rid
    v5_to_v6[r["rid"]] = {"v6_rid": new_rid, "sid": r["sid"], "title": r["title"]}

for r in rows:
    if r.get("pk_decision") == "select":
        r["rid"] = sid_to_new_rid[r["sid"]]

with open(DST, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

MAP_OUT.write_text(json.dumps(v5_to_v6, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Copy v5 stats and note contiguous relabeling
stats = json.loads((HERE / "selection-stats-v5.json").read_text(encoding="utf-8"))
stats["version"] = "v6"
stats["rids_contiguous"] = "R001..R052"
stats["selected_domains"] = dict(collections.Counter(r["domain"] for r in selected_sorted))
STATS_OUT.write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

changed = [(k, v["v6_rid"]) for k, v in v5_to_v6.items() if k != v["v6_rid"]]
print(f"Wrote {DST.name}: 52 selected studies relabeled R001..R052 ({len(changed)} IDs shifted).")
print("Sample shifts:", changed[:5], "...", changed[-5:])
