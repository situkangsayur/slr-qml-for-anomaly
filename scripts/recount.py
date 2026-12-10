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
for name, pred in (("QA >= 3.0", lambda t: t >= 3.0), ("QA < 3.0", lambda t: t < 3.0)):
    sub = [q for q in qa if pred(float(q["total"]))]
    print(f"{name}: quantum better in {sum(q['outcome'] == 'quantum_better' for q in sub)} of {len(sub)}")
