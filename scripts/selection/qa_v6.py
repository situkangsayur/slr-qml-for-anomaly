#!/usr/bin/env python3
"""SLR v6: transparent QA1-QA5 coding and sensitivity analysis for the 24
empirical QML studies with a classical baseline, plus like-for-like-v6.csv.

Scoring rubric (matches Section II.B.4 of main.tex):
  QA1 (Same family, features, split):
      1.0 = same family run in the paper on the same features and split (S / S+D)
      0.5 = different family on same split (D) or same family with split/test caveat
      0.0 = literature-copied baseline (L) or non-learned/rule-based comparator
  QA2 (Classical baseline tuned with stated search):
      1.0 = stated search/sweep on classical baseline(s)
      0.5 = partial tuning (e.g., CV/grid on one classical baseline only)
      0.0 = default/fixed/unreported classical tuning
  QA3 (Imbalance-aware metric):
      1.0 = PR-AUC / AUPRC / MCC / recall at fixed precision
      0.5 = F1 / macro-F1 / balanced accuracy / precision+recall reported
      0.0 = accuracy or ROC-AUC only
  QA4 (Hardware noise modeled or real hardware used):
      1.0 = gate-noise model or real quantum hardware (IBM, IonQ, D-Wave, CIM)
      0.5 = finite-shot sampling or estimation-error emulation only
      0.0 = noiseless statevector simulator or classical quantum-inspired only
  QA5 (Effect size or statistical test reported):
      1.0 = formal statistical test (Wilcoxon, McNemar, t-test, ANOVA) or bootstrap CI
      0.5 = multi-seed dispersion without formal test/CI
      0.0 = single-run point estimate only
"""
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
sel = {
    r["sid"]: r
    for r in csv.DictReader(open(HERE / "master-studies-selected-v6.csv", encoding="utf-8"))
    if r["pk_decision"] == "select"
}
tp = {
    r["sid"]: r
    for r in csv.DictReader(open(HERE / "trainability-performance.csv", encoding="utf-8"))
}
sid2key = json.load(open(HERE.parent / "slr-paper" / "sid2key.json", encoding="utf-8"))

# Exact verified QA1..QA5 per sid (24 empirical studies with a classical baseline)
# Cross-checked against trainability-performance.csv and all 24 full-text PDFs.
QA_SCORES = {
    # sid:   (QA1, QA2, QA3, QA4, QA5, note)
    "S009": (1.0, 1.0, 1.0, 1.0, 1.0, "Tuned GBDT/SVM; AUPRC+MCC; depolarizing noise; bootstrap 95% CI"),
    "S023": (1.0, 1.0, 0.5, 0.5, 0.0, "Tuned PCA IDS; F1/P/R; estimation-error emulation; no stat test"),
    "S029": (1.0, 0.0, 1.0, 0.0, 0.0, "Untuned GraphSAGE; PR-AUC/F1; noiseless Qiskit; no stat test"),
    "S034": (0.0, 0.0, 0.5, 1.0, 0.0, "Non-learned Louvain/SA; recall reported; CIM optical hardware"),
    "S046": (0.5, 1.0, 0.5, 1.0, 0.0, "Different family tuned XGB/RF (diff. feature count); bal. acc.; ibm_cairo noise"),
    "S050": (1.0, 1.0, 0.5, 0.5, 1.0, "Swept WGAN-GP; F1; shot sampling; 1,000-sample bootstrap 95% CI"),
    "S103": (0.0, 0.0, 1.0, 1.0, 0.0, "Literature-copied CAE; AP/F1; IBM FakeCairo noise"),
    "S106": (0.0, 0.0, 0.5, 1.0, 0.0, "Literature-copied baselines; F1; IonQ noise + IonQ Aria-1"),
    "S166": (1.0, 0.0, 0.5, 0.0, 1.0, "Default DNN; F1/P/R; noiseless PennyLane; Wilcoxon + ANOVA + eta^2"),
    "S167": (0.0, 0.0, 0.5, 1.0, 1.0, "Rule-based static analyzers; F1/P/R; depolarizing noise; McNemar"),
    "S169": (0.5, 0.0, 0.5, 1.0, 1.0, "Different family default ML; F1/P/R; 6 noise channels; t-test p-values"),
    "S170": (1.0, 0.0, 0.5, 0.0, 0.0, "Fixed-setting RNN/CNN; F1/P/R; noiseless PennyLane (Gaussian input noise only)"),
    "S172": (1.0, 0.0, 0.0, 0.0, 0.0, "LSTM tuning n.r.; AUC/acc; noiseless PennyLane"),
    "S231": (0.5, 1.0, 0.5, 0.0, 1.0, "Tuned 5-fold grid ML/GAT (diff. family); F1; statevector; 5x2 CV t-test + 95% CI"),
    "S235": (0.0, 0.0, 0.5, 0.0, 0.0, "Literature-copied baselines; F1; quantum-inspired classical only"),
    "S241": (1.0, 1.0, 0.5, 1.0, 0.5, "Tuned RBM same HP search; F1; D-Wave 2000Q/Advantage; 3 seeds"),
    "S243": (0.0, 0.0, 0.0, 0.0, 0.0, "Literature-copied baselines; acc only; noiseless simulator"),
    "S063": (1.0, 0.0, 0.5, 0.5, 0.0, "Untuned GNNs + ablation; F1/recall@k (contradictory Table 4); 512-shot test"),
    "S104": (0.5, 0.0, 1.0, 1.0, 0.0, "Different family unsearched ML; PR curve/F2; ibm_brisbane/ibm_algiers"),
    "S122": (0.5, 0.0, 0.0, 1.0, 0.0, "12 untuned methods (no SVM); AUROC/acc; D-Wave hybrid solver"),
    "S010": (1.0, 0.5, 0.5, 0.0, 0.0, "SVM-RBF/RF/LR CV (grid n.r.); macro-F1; noiseless simulator"),
    "S145": (1.0, 0.5, 0.5, 1.0, 1.0, "PCA-TabNet grid (GBDT n.r.); macro-F1; noisy sim for amp.; bootstrap 95% CI"),
    "S183": (0.5, 0.0, 0.5, 0.0, 0.0, "Untuned SVC/RF with different test sets; F1/P/R; noiseless simulator"),
    "S221": (0.5, 0.0, 0.0, 0.0, 0.0, "Untuned SVM/CNN (split n.r.); acc/ROC; noiseless emulation"),
}

assert len(QA_SCORES) == 24
emp_base = {
    s for s in sel if s in tp and tp[s]["study_type"] == "empirical" and tp[s]["outcome_vs_classical"] != "no_baseline"
}
assert set(QA_SCORES.keys()) == emp_base, f"Mismatch: {set(QA_SCORES) ^ emp_base}"

# Write qa-v6.csv
out_csv = HERE / "qa-v6.csv"
rows_out = []
for s in sorted(QA_SCORES, key=lambda x: int(sel[x]["rid"][1:])):
    q1, q2, q3, q4, q5, note = QA_SCORES[s]
    tot = q1 + q2 + q3 + q4 + q5
    rows_out.append({
        "rid": sel[s]["rid"],
        "sid": s,
        "bibkey": sid2key[s],
        "domain": sel[s]["domain"],
        "matched": tp[s]["matched"],
        "outcome": tp[s]["outcome_vs_classical"],
        "QA1": q1, "QA2": q2, "QA3": q3, "QA4": q4, "QA5": q5,
        "total": tot,
        "note": note,
    })

with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
    w.writeheader()
    w.writerows(rows_out)

# Write like-for-like-v6.csv (updated rids from v5)
lfl_v5 = list(csv.DictReader(open(HERE / "like-for-like-v5.csv", encoding="utf-8")))
with open(HERE / "like-for-like-v6.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pair", "sid", "rid", "winner", "matched"])
    for r in lfl_v5:
        w.writerow([r["pair"], r["sid"], sel[r["sid"]]["rid"], r["winner"], r["matched"]])

# Print QA summary & sensitivity stats
print("=== QA1-QA5 Summary (n=24 empirical studies with classical baseline) ===")
for q in ("QA1", "QA2", "QA3", "QA4", "QA5"):
    c_yes = sum(1 for r in rows_out if r[q] == 1.0)
    c_par = sum(1 for r in rows_out if r[q] == 0.5)
    c_no = sum(1 for r in rows_out if r[q] == 0.0)
    mean = sum(r[q] for r in rows_out) / len(rows_out)
    print(f"  {q}: Yes={c_yes:2d}  Partial={c_par:2d}  No={c_no:2d}  Mean={mean:.2f}")

mean_tot = sum(r["total"] for r in rows_out) / len(rows_out)
print(f"  Total mean score: {mean_tot:.2f} / 5.00")

for label, pred in [
    ("High QA (>= 3.0)", lambda r: r["total"] >= 3.0),
    ("Low QA (< 3.0)", lambda r: r["total"] < 3.0),
    ("All 24 baseline", lambda r: True),
]:
    sub = [r for r in rows_out if pred(r)]
    c = collections.Counter(r["outcome"] for r in sub)
    qu = c["quantum_better"]
    cl_tie = c["classical_better"] + c["tie"]
    mix = c["mixed"]
    print(f"  {label:18s}: n={len(sub):2d} | Qu={qu:2d} ({100*qu/len(sub):4.1f}%) | Cl={c['classical_better']:2d} Tie={c['tie']:2d} Mix={mix:2d}")
    if label.startswith("High"):
        for r in sub:
            print(f"     {r['rid']} {r['bibkey']:22s} total={r['total']:.1f} out={r['outcome']}")
