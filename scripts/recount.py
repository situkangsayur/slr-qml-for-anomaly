#!/usr/bin/env python3
"""Recompute the headline counts of the review from the CSV files in this repository.

Usage: python3 scripts/recount.py   (run from the repository root)
"""
import collections
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(name):
    with open(ROOT / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


studies = load("selected-studies.csv")
qa = load("qa-scores.csv")
lfl = load("like-for-like.csv")
print("Selected studies:", len(studies))
print("By domain:", dict(collections.Counter(s["domain"] for s in studies)))
print("By RQ:", dict(collections.Counter(s["rq"] for s in studies)))

rq3 = [s for s in studies if s["rq"] == "RQ3"]
print("Fraud and intrusion outcomes:", dict(collections.Counter(s["outcome_vs_classical"] for s in rq3)))
for flag in ("all", "unflagged"):
    sub = [q for q in qa if q["domain"] != "ledger" and (flag == "all" or q["integrity_flag"] == "no")]
    wins = sum(q["outcome"] == "quantum_better" for q in sub)
    print(f"Fraud/intrusion with a baseline ({flag}): quantum better in {wins} of {len(sub)}")
for level in ("yes", "partial", "no"):
    sub = [q for q in qa if q["domain"] != "ledger" and q["matching_level"] == level]
    print(f"  matching={level}: {sum(q['outcome'] == 'quantum_better' for q in sub)} of {len(sub)}")

print("Like-for-like pairs:", len(lfl), dict(collections.Counter(r["winner"] for r in lfl)),
      "matched:", sum(r["matched"] == "yes" for r in lfl))
emp = [s for s in studies if s["study_type"] == "empirical"]
print("Empirical QML studies:", len(emp), "trainability measured:",
      sum(s["trainability_evidence"] == "measured" for s in emp))

items = ("QA1", "QA2", "QA3", "QA4", "QA5")
for i in items:
    print(f"{i} mean: {sum(float(q[i]) for q in qa) / len(qa):.3f}")
print(f"QA total mean: {sum(float(q['total']) for q in qa) / len(qa):.3f}")
print("Empirical QML studies with a classical baseline:", len(qa),
      dict(collections.Counter(q["outcome"] for q in qa)))
led = [q for q in qa if q["domain"] == "ledger"]
print(f"Ledger studies with a baseline: {len(led)}, quantum better in {sum(q['outcome'] == 'quantum_better' for q in led)}")
for thr in (2.5, 3.0, 3.5):
    for flag in ("all", "unflagged"):
        base = [q for q in qa if flag == "all" or q["integrity_flag"] == "no"]
        hi = [q for q in base if float(q["total"]) >= thr]
        lo = [q for q in base if float(q["total"]) < thr]
        f = lambda sub: f"{sum(q['outcome'] == 'quantum_better' for q in sub)} of {len(sub)}"
        print(f"QA threshold {thr} ({flag}): quantum better {f(hi)} at or above, {f(lo)} below")
print("Trainability x outcome (empirical QML studies):")
for ev in ("measured", "discussed", "none"):
    print(" ", ev, dict(collections.Counter(s["outcome_vs_classical"] for s in emp if s["trainability_evidence"] == ev)))
print("Matching level x outcome (studies with a baseline):")
for level in ("yes", "partial", "no"):
    for flag in ("all", "unflagged"):
        sub = [q for q in qa if q["matching_level"] == level and (flag == "all" or q["integrity_flag"] == "no")]
        print(f"  {level} ({flag}): n={len(sub)}", dict(collections.Counter(q["outcome"] for q in sub)))
wsc = load("within-study-comparisons.csv")
for setting in ("S", "S+D", "D", "L"):
    sub = [w for w in wsc if w["setting"] == setting]
    print(f"Within-study setting {setting}: n={len(sub)}", dict(collections.Counter(w["winner"] for w in sub)))
ec4 = load("ec4-full-text-not-retrieved.csv")
print("EC4 list:", len(ec4))
