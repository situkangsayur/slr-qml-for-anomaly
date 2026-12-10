#!/usr/bin/env python3
"""SLR v7: apply the corrections of the second audit (29 Nov 2026) to the coding files
and recompute every count used in the manuscript.

Inputs (unchanged v6 files): master-studies-selected-v6.csv, qa-v6.csv,
like-for-like-v6.csv, trainability-performance.csv.
Outputs: master-studies-selected-v7.csv, qa-v7.csv, like-for-like-v7.csv,
trainability-performance-v7.csv, within-study-comparisons-v7.csv,
counts-v7.json, ../slr-paper/within-rows-v7.tex (rows of the within-study table).

Study IDs are the same as in v6 (R001..R052).
"""
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PAPER = HERE.parent / "slr-paper"

# ---------------------------------------------------------------- load
with open(HERE / "master-studies-selected-v6.csv", encoding="utf-8") as f:
    rows = list(csv.reader(f))
hdr = rows[0]
last = {n: i for i, n in enumerate(hdr)}          # duplicated names: use the last occurrence
master = [dict(zip(range(len(hdr)), r)) for r in rows[1:]]
def g(r, col):
    return r[last[col]]
sel = [r for r in master if g(r, "pk_decision") == "select"]
assert len(sel) == 52
rid2sid = {g(r, "rid"): g(r, "sid") for r in sel}
sid2rid = {v: k for k, v in rid2sid.items()}
sid2key = json.load(open(PAPER / "sid2key.json", encoding="utf-8"))
rid2key = {rid: sid2key[s] for rid, s in rid2sid.items()}

# ---------------------------------------------------------------- integrity flags
# Studies whose reported results cannot be reproduced from their stated design or
# materials (second audit). They stay in every count and are flagged in the tables.
FLAG = {
    "R005": "arms appear to use different tasks and test sets; F1 inconsistent with P/R",
    "R018": "no quantum model; most DOIs in its reference list do not resolve; features not derivable from the stated dataset",
    "R026": "F1 and McNemar values inconsistent with reported P/R and counts; reported recall is accuracy",
    "R027": "recall and F1 columns swapped; undefined t statistic; no train/test split",
    "R034": "reported memory use incompatible with an exact quantum kernel on the stated sample size",
    "R035": "quantum-inspired module is a classical VAE; dataset reported inconsistently (KDD99/NSL-KDD)",
    "R036": "oversampling applied before the train/test split",
    "R038": "confusion matrix does not sum to the stated test size; reported accuracy not attainable",
    "R043": "recall at fixed alert budgets exceeds the arithmetic ceiling; sample counts differ from the public Elliptic2 release",
    "R044": "quantum recall values cannot arise from the stated test-set sizes; selection stated on the test set",
    "R045": "test counts inconsistent with dataset size; claimed win contradicts the test counts",
    "R046": "confusion matrices disagree with the reported table; quantum arm on a smaller subset",
    "R048": "arms evaluated on different test sets; 'quantum RF' matrix is a classical decision tree",
    "R052": "split and metrics not reported; speed claim from GPU emulation",
}
assert len(FLAG) == 14 and all(k in rid2sid for k in FLAG)
FLAG_SID = {rid2sid[k] for k in FLAG}

# ---------------------------------------------------------------- trainability / outcome coding
with open(HERE / "trainability-performance.csv", encoding="utf-8") as f:
    tp_rows = list(csv.DictReader(f))
tp_fields = list(tp_rows[0].keys())
for r in tp_rows:
    if r["sid"] == rid2sid["R006"]:          # Wang 2024: identical optimal partition -> tie
        r["outcome_vs_classical"] = "tie"
        r["note"] = (r["note"] + " | v7: Louvain and the CIM find the same optimal partition "
                     "(max. modularity 0.7089 for both); same recall 68.4%; coded tie").strip(" |")
    if r["sid"] == rid2sid["R002"]:
        r["note"] = (r["note"] + " | v7: kernel concentration observed qualitatively").strip(" |")
with open(HERE / "trainability-performance-v7.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=tp_fields)
    w.writeheader()
    w.writerows(tp_rows)
tp = {r["sid"]: r for r in tp_rows}
sel_sids = {g(r, "sid") for r in sel}
emp = [s for s in sel_sids if s in tp and tp[s]["study_type"] == "empirical"]
assert len(emp) == 30

# ---------------------------------------------------------------- QA
QA_FIX = {   # rid: {item: (old, new, reason)}
    "R005": {"QA1": (1.0, 0.5, "arms appear to use different tasks and test sets")},
    "R046": {"QA1": (1.0, 0.5, "QSVM evaluated on a ~1,000-sample subset, classical models on the full split")},
    "R048": {"QA1": (0.5, 0.0, "arms evaluated on different test sets (n = 300 vs 200)")},
    "R047": {"QA4": (1.0, 0.5, "QATNet itself not run under gate noise")},
    "R045": {"QA4": (1.0, 0.5, "use of the quantum annealer not documented")},
    "R027": {"QA5": (1.0, 0.5, "statistical test undefined (t = -inf)")},
    "R010": {"QA5": (0.0, 0.5, "dispersion over 10 trials reported (Tables 8-9)")},
}
with open(HERE / "qa-v6.csv", encoding="utf-8") as f:
    qa_rows = list(csv.DictReader(f))
assert len(qa_rows) == 24
for r in qa_rows:
    for q in ("QA1", "QA2", "QA3", "QA4", "QA5"):
        r[q + "_v6"] = r[q]
    for q, (old, new, why) in QA_FIX.get(r["rid"], {}).items():
        assert float(r[q]) == old, (r["rid"], q, r[q])
        r[q] = str(new)
    r["total_v6"] = r["total"]
    r["total"] = str(sum(float(r[q]) for q in ("QA1", "QA2", "QA3", "QA4", "QA5")))
    r["outcome"] = tp[r["sid"]]["outcome_vs_classical"]
    r["integrity_flag"] = "yes" if r["rid"] in FLAG else "no"
    r["changes_v7"] = "; ".join(f"{q} {o}->{n}: {why}" for q, (o, n, why) in QA_FIX.get(r["rid"], {}).items())
qa_fields = ["rid", "sid", "bibkey", "domain", "matched", "outcome", "integrity_flag",
             "QA1", "QA2", "QA3", "QA4", "QA5", "total",
             "QA1_v6", "QA2_v6", "QA3_v6", "QA4_v6", "QA5_v6", "total_v6", "changes_v7", "note"]
with open(HERE / "qa-v7.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=qa_fields)
    w.writeheader()
    w.writerows(qa_rows)

# ---------------------------------------------------------------- like-for-like
with open(HERE / "like-for-like-v6.csv", encoding="utf-8") as f:
    lfl6 = list(csv.DictReader(f))
DROP = {("AE vs quantum AE", "S103"), ("RF vs quantum RF", "S183")}
lfl = [r for r in lfl6 if (r["pair"], r["sid"]) not in DROP]
assert len(lfl) == 14
for r in lfl:
    r["bibkey"] = sid2key[r["sid"]]
    r["integrity_flag"] = "yes" if r["sid"] in FLAG_SID else "no"
with open(HERE / "like-for-like-v7.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["pair", "sid", "rid", "bibkey", "winner", "matched", "integrity_flag"])
    w.writeheader()
    w.writerows(lfl)

# ---------------------------------------------------------------- master v7
out_hdr = [h for i, h in enumerate(hdr) if last[h] == i] + ["integrity_flag", "integrity_note"]
with open(HERE / "master-studies-selected-v7.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(out_hdr)
    for r in master:
        vals = [r[last[h]] for h in out_hdr[:-2]]
        rid = g(r, "rid") if g(r, "pk_decision") == "select" else ""
        if rid == "R036":
            vals[out_hdr.index("key_result")] = ("VQC circuits screened automatically on credit-card fraud; "
                                                 "no classical baseline; oversampling before the split")
        if g(r, "sid") == rid2sid["R006"]:
            vals[out_hdr.index("winner")] = "tie"
        flag = "yes" if rid in FLAG else ("no" if rid else "")
        w.writerow(vals + [flag, FLAG.get(rid, "")])

# ---------------------------------------------------------------- within-study table rows
# (bibkey, group, dataset, quantum model, classical models, reported result, setting, winner)
W = [
 ("dinut2026comparative", "fraud", "ULB credit card (4 PCs)", "QSVM, VQC", "SVM, RF, XGBoost, LightGBM, CatBoost (tuned)", "AUPRC 0.24 / 0.49 vs 0.60--0.74 (CatBoost)", "S+D", "Cl."),
 ("innan2024financial", "fraud", "ULB credit card (as graph)", "QGNN (6 qubits)", "GraphSAGE (untuned)", "PR-AUC 0.85 vs 0.77; arms appear to differ in task and test set", "S", "Qu."),
 ("wang2024quantum", "fraud", "Bank transaction network (308 accounts)", "QUBO community detection (coherent Ising machine)", "Louvain, simulated annealing", "Same optimal partition (max.\\ modularity 0.709 for both); same recall 68.4\\%", "D", "Tie"),
 ("grossi2022mixed", "fraud", "European card payments (IBM Safer Payments platform)", "QSVM, QSVM+XGBoost ensemble", "XGBoost (tuned), RF", "Acc.\\ 78.8 vs 80.0 on a class-balanced subset; ensemble 81.0", "D", "Mix."),
 ("herr2021anomaly", "fraud", "ULB credit card", "Hybrid quantum WGAN", "WGAN-GP (depth/width sweep)", "F1 0.84--0.85 for both", "S", "Tie"),
 ("huot2024quantum", "fraud", "ULB credit card", "Quantum autoencoder", "Autoencoder (numbers from literature)", "Acc.\\ 0.990 vs 0.80; precision 0.379 vs 0.090 (autoencoder copied)", "L", "Qu."),
 ("das2025qfdnn", "fraud", "Credit card; loan eligibility", "Quantum-feature deep NN", "LR, KNN, SVM, ANN, RF, GB (default)", "Acc.\\ 0.822 vs 1.000 (RF/GB; 500 samples, no split)", "D", "Cl."),
 ("li2025hqrnn", "fraud", "Transaction data (1.75M rows, 6 features)", "Hybrid quantum RNN + attention", "RNN, CNN (fixed settings)", "Acc.\\ 0.972 vs 0.956 (RNN)", "S", "Qu."),
 ("sawaika2025privacy", "fraud", "PaySim (synthetic mobile money); bank fraud 20K", "Federated quantum LSTM", "LSTM, one-class SVM", "AUC +2--3 pp over LSTM", "S", "Qu."),
 ("tudisco2024evaluating", "fraud", "Bank alerts (2\\% fraud)", "VQC (2--8 qubits)", "LR, RF, XGBoost, SVM, NN (no stated search)", "P/R 0.962/0.995 vs 1.000/0.952 (LR); quantum recall inconsistent with test size", "D", "Qu."),
 ("wang2022integrating", "fraud", "Card transactions; bank loans", "SVM-QUBO (D-Wave hybrid solver)", "12 untuned methods, no SVM", "AUROC 0.99 vs 0.98; 0.57 vs 0.61; test counts inconsistent with dataset size", "D", "Cl."),
 ("bellante2025evaluating", "cyber", "KDDCUP99; CIC-IDS2017", "Quantum PCA IDS (classical emulation)", "PCA / PCC IDS (tuned)", "F1 95.67 vs 95.81", "S", "Tie"),
 ("kukliansky2024network", "cyber", "NF-UNSW-NB15", "Multi-layer QNN (IonQ Aria-1)", "Extra Trees, RF, DNN (literature)", "F1 0.907 sim.\\ / 0.86 hw vs 0.919 (RF) / 0.987 (DNN)", "L", "Mix."),
 ("satpathy2026quantum", "cyber", "Ransomware (GitHub; EMBER)", "Quantum-inspired feature selection; simulated QGNN + QSVM", "SVM, RF, XGBoost, LightGBM, GAT (tuned)", "Acc.\\ 98.02 vs 97.61 (GAT)", "D", "Qu."),
 ("stein2024exploring", "cyber", "Synthetic EDR", "Quantum Boltzmann machine", "RBM (tuned; same search)", "F1 0.35 (SA) / 0.14--0.21 (QPU) vs 0.33", "S", "Mix."),
 ("kim2024quantum", "cyber", "Own DDoS traffic", "QNN with angle embedding", "AMM-CNN, ANN (literature, from a CV-QKD study)", "Acc.\\ 99.87 vs 98.7", "L", "Qu."),
 ("kerkatou2026hybrid", "cyber", "NSL-KDD", "Hybrid QNN, QSVM", "SVM-RBF, RF, LR (CV)", "Acc.\\ 0.993 vs 0.972 (RF); QSVM on a 1,000-sample subset", "S+D", "Qu."),
 ("danasabe2026qatnet", "cyber", "OD-IDS2022; CIC-IDS2018", "QATNet (4--6 qubits)", "PCA-TabNet (grid), RF, LightGBM, XGBoost", "Macro-F1 0.909 vs 0.943 (XGBoost)", "S+D", "Cl."),
 ("ss2025internet", "cyber", "UNSW-NB15 (1,000 samples)", "QSVC, quantum RF", "SVC, RF (untuned)", "Acc.\\ 99.2 vs 96.65; test sets differ ($n=300$ vs 200)", "S", "Qu."),
 ("kalinin2022security", "cyber", "Own IoT stream data ($>$10M streams)", "QSVM, QCNN (emulated)", "SVM, CNN (untuned)", "Acc.\\ 98\\% vs 0.4--0.8 per class; split not reported", "S", "Qu."),
 ("durgut2025hybrid", "ledger", "SmartBugs Wild (Mythril labels)", "Hybrid quantum DNN (2--4 qubits)", "DNN (default)", "Acc.\\ 0.915 vs 0.872 (best cell; 2-qubit range 0.78--0.96)", "S", "Qu."),
 ("sridhar2025ascertaining", "ledger", "SolidiFI and vulnerability sets", "QNN, QSVM, VQC, QRF", "Slither, Mythril, SmartCheck (rules)", "QNN acc.\\ 82.4 (recall 81.2) vs 76.7 (Slither)", "D", "Qu."),
 ("nagarjun2025quantum", "ledger", "KDD99 (NSL-KDD in another section)", "Quantum-inspired VAE (classical)", "Published methods (literature)", "AUC 98.0 vs 89.7", "L", "Qu."),
 ("nayak2026quantum", "ledger", "Reported as Elliptic2", "GNN + 8-qubit VQC head", "LR, RF, XGBoost, four GNNs; ablation", "AUC 0.995 vs 0.992", "S+D", "Qu."),
]
key2rid = {v: k for k, v in rid2key.items()}
qa_by_key = {r["bibkey"]: r for r in qa_rows}
assert {w_[0] for w_ in W} == set(qa_by_key), set(qa_by_key) ^ {w_[0] for w_ in W}
WINMAP = {"quantum_better": "Qu.", "classical_better": "Cl.", "tie": "Tie", "mixed": "Mix."}
for w_ in W:
    assert WINMAP[qa_by_key[w_[0]]["outcome"]] == w_[7], w_
with open(HERE / "within-study-comparisons-v7.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.writer(f)
    wr.writerow(["rid", "bibkey", "group", "dataset", "quantum_model", "classical_models",
                 "reported_result", "setting", "winner", "integrity_flag"])
    for w_ in W:
        rid = key2rid[w_[0]]
        clean = lambda s: s.replace("\\%", "%").replace("\\ ", " ").replace("$>$", ">").replace("$n=300$", "n=300").replace("--", "-")
        wr.writerow([rid, w_[0], w_[1], clean(w_[2]), clean(w_[3]), clean(w_[4]), clean(w_[5]),
                     w_[6], w_[7], "yes" if rid in FLAG else "no"])
GROUP_HDR = {"fraud": "Financial fraud (RQ3)", "cyber": "Intrusion and other attacks (RQ3)", "ledger": "Ledger (RQ2)"}
with open(PAPER / "within-rows-v7.tex", "w", encoding="utf-8") as f:
    f.write("% generated by apply_audit_v7.py; do not edit by hand\n")
    cur = None
    for w_ in W:
        if w_[1] != cur:
            cur = w_[1]
            f.write("\\multicolumn{7}{@{}l}{\\textit{%s}} \\\\\n" % GROUP_HDR[cur])
        dag = "$^{\\dagger}$" if key2rid[w_[0]] in FLAG else ""
        f.write("\\cite{%s}%s & %s & %s & %s & %s & %s & %s \\\\\n" % ((w_[0], dag) + w_[2:]))

# ---------------------------------------------------------------- counts
C = {}
def cnt(it):
    return dict(collections.Counter(it))
qa_set = qa_rows
rq3 = [r for r in qa_set if r["domain"] != "ledger"]
C["fraud_intrusion_25"] = cnt(tp[s]["outcome_vs_classical"] for s in sel_sids
                              if g(next(x for x in sel if g(x, "sid") == s), "domain") in ("finance", "cyber"))
C["rq3_with_baseline"] = len(rq3)
C["rq3_by_match"] = {m: cnt(r["outcome"] for r in rq3 if r["matched"] == m) for m in ("yes", "partial", "no")}
C["all24_by_match"] = {m: cnt(r["outcome"] for r in qa_set if r["matched"] == m) for m in ("yes", "partial", "no")}
C["all24_outcome"] = cnt(r["outcome"] for r in qa_set)
C["lfl"] = {"n": len(lfl), "winner": cnt(r["winner"] for r in lfl), "matched": sum(r["matched"] == "1" for r in lfl)}
lfl_clean = [r for r in lfl if r["integrity_flag"] == "no"]
C["lfl_without_flagged"] = {"n": len(lfl_clean), "winner": cnt(r["winner"] for r in lfl_clean),
                            "matched": sum(r["matched"] == "1" for r in lfl_clean)}
C["within_by_setting"] = {st: cnt(w_[7] for w_ in W if w_[6] in sets)
                          for st, sets in (("S_or_SD", ("S", "S+D")), ("D", ("D",)), ("L", ("L",)))}
C["within_n_by_setting"] = {st: sum(w_[6] in sets for w_ in W)
                            for st, sets in (("S_or_SD", ("S", "S+D")), ("D", ("D",)), ("L", ("L",)))}
C["trainability_30"] = {tr: cnt(tp[s]["outcome_vs_classical"] for s in emp if tp[s]["trainability"] == tr)
                        for tr in ("measured", "discussed", "none")}
emp_clean = [s for s in emp if s not in FLAG_SID]
C["trainability_30_without_flagged"] = {"n": len(emp_clean),
                                        "measured": sum(tp[s]["trainability"] == "measured" for s in emp_clean)}
for q in ("QA1", "QA2", "QA3", "QA4", "QA5"):
    v = [float(r[q]) for r in qa_set]
    C[q] = {"yes": v.count(1.0), "part": v.count(0.5), "no": v.count(0.0), "mean": round(sum(v) / 24, 3)}
C["QA_total_mean"] = round(sum(float(r["total"]) for r in qa_set) / 24, 3)
hi = [r for r in qa_set if float(r["total"]) >= 3.0]
lo = [r for r in qa_set if float(r["total"]) < 3.0]
C["QA_hi"] = {"n": len(hi), "outcome": cnt(r["outcome"] for r in hi), "rids": [r["rid"] for r in hi]}
C["QA_lo"] = {"n": len(lo), "outcome": cnt(r["outcome"] for r in lo)}
hi_c = [r for r in hi if r["integrity_flag"] == "no"]
lo_c = [r for r in lo if r["integrity_flag"] == "no"]
C["QA_hi_without_flagged"] = {"n": len(hi_c), "outcome": cnt(r["outcome"] for r in hi_c)}
C["QA_lo_without_flagged"] = {"n": len(lo_c), "outcome": cnt(r["outcome"] for r in lo_c)}
C["QA2_stated_search"] = sum(float(r["QA2"]) == 1.0 for r in qa_set)
C["QA2_partial"] = sum(float(r["QA2"]) == 0.5 for r in qa_set)
C["QA4_full"] = sum(float(r["QA4"]) == 1.0 for r in qa_set)
HW = ["R006", "R017", "R021", "R037", "R044", "R045", "R049"]   # real quantum or Ising hardware (not noise models)
C["hardware_empirical_ids"] = HW
C["hardware_in_24"] = sorted(r["rid"] for r in qa_set if r["rid"] in HW)
# flagged sensitivity on headline counts
rq3_c = [r for r in rq3 if r["integrity_flag"] == "no"]
C["rq3_without_flagged"] = {"n": len(rq3_c), "outcome": cnt(r["outcome"] for r in rq3_c),
                            "qu_rids": [r["rid"] for r in rq3_c if r["outcome"] == "quantum_better"]}
all_c = [r for r in qa_set if r["integrity_flag"] == "no"]
C["all24_without_flagged"] = {"n": len(all_c), "outcome": cnt(r["outcome"] for r in all_c),
                              "by_match": {m: cnt(r["outcome"] for r in all_c if r["matched"] == m)
                                           for m in ("yes", "partial", "no")}}
C["flagged_by_domain"] = cnt(g(r, "domain") for r in sel if g(r, "rid") in FLAG)
C["flagged_in_24"] = sorted(r["rid"] for r in qa_set if r["integrity_flag"] == "yes")
C["flagged_in_30_empirical"] = sorted(sid2rid[s] for s in emp if s in FLAG_SID)
json.dump(C, open(HERE / "counts-v7.json", "w"), indent=1)
print(json.dumps(C, indent=1))
