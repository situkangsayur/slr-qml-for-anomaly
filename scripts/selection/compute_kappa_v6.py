#!/usr/bin/env python3
"""Generate stratified random sample for human validation (SEGRESS / LLM4SCREENLIT)
and compute percentage agreement, Cohen's kappa, and missed-study rate once rated.

Usage:
  python3 compute_kappa_v6.py sample   -> writes screening-validation-sample-v6.csv (50 stratified records)
  python3 compute_kappa_v6.py score    -> computes agreement and Cohen's kappa from screening-validation-sample-v6.csv
"""
import csv
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
MASTER = HERE / "master-studies-selected-v6.csv"
SAMPLE = HERE / "screening-validation-sample-v6.csv"
SEED = 20261128


def make_sample():
    rows = list(csv.DictReader(open(MASTER, encoding="utf-8")))
    sel = [r for r in rows if r.get("pk_decision") == "select"]
    exc = [r for r in rows if r.get("pk_decision") != "select"]
    rng = random.Random(SEED)
    # 20% of 253 Stage-3 pool ~= 51 records: 20 selected + 31 excluded (stratified)
    pick_sel = rng.sample(sel, min(20, len(sel)))
    pick_exc = rng.sample(exc, min(31, len(exc)))
    picked = pick_sel + pick_exc
    rng.shuffle(picked)

    fields = [
        "sid", "rid_v6", "year", "venue", "title", "doi",
        "agent_decision", "agent_code",
        "human_rater_1", "human_rater_2", "final_decision", "notes",
    ]
    with open(SAMPLE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in picked:
            dec = "select" if r.get("pk_decision") == "select" else "exclude"
            code = "IC1-IC4" if dec == "select" else (r.get("pk_code") or r.get("pk_decision") or "")
            w.writerow({
                "sid": r.get("sid", ""),
                "rid_v6": r.get("rid", "") if dec == "select" else "",
                "year": r.get("year", ""),
                "venue": r.get("venue", ""),
                "title": r.get("title", ""),
                "doi": r.get("doi", ""),
                "agent_decision": dec,
                "agent_code": code,
                "human_rater_1": "",
                "human_rater_2": "",
                "final_decision": "",
                "notes": "",
            })
    print(f"Wrote {SAMPLE.name}: {len(picked)} records (seed={SEED}: {len(pick_sel)} select + {len(pick_exc)} exclude).")


def cohen_kappa(y1, y2):
    n = len(y1)
    assert n > 0 and n == len(y2)
    po = sum(a == b for a, b in zip(y1, y2)) / n
    labels = sorted(set(y1) | set(y2))
    pe = sum((y1.count(c) / n) * (y2.count(c) / n) for c in labels)
    kappa = 1.0 if pe == 1.0 else (po - pe) / (1.0 - pe)
    return po, kappa


def score():
    rows = [
        r for r in csv.DictReader(open(SAMPLE, encoding="utf-8"))
        if r.get("human_rater_1", "").strip() in ("select", "exclude")
    ]
    if not rows:
        print("No rated rows found in screening-validation-sample-v6.csv yet.")
        return
    ag = [r["agent_decision"].strip() for r in rows]
    h1 = [r["human_rater_1"].strip() for r in rows]
    po1, k1 = cohen_kappa(ag, h1)
    missed = sum(a == "exclude" and h == "select" for a, h in zip(ag, h1))
    fp = sum(a == "select" and h == "exclude" for a, h in zip(ag, h1))
    print(f"Agent vs Rater 1 (n={len(rows)}): agreement={100*po1:.1f}%, Cohen's kappa={k1:.3f}, missed={missed}, false_pos={fp}")

    both = [r for r in rows if r.get("human_rater_2", "").strip() in ("select", "exclude")]
    if both:
        po12, k12 = cohen_kappa(
            [r["human_rater_1"].strip() for r in both],
            [r["human_rater_2"].strip() for r in both],
        )
        print(f"Rater 1 vs Rater 2 (n={len(both)}): agreement={100*po12:.1f}%, Cohen's kappa={k12:.3f}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sample"
    {"sample": make_sample, "score": score}[cmd]()
