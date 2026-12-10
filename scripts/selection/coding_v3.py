"""SLR v3: full-text coding of the 13 EC4 papers retrieved after v2, then every count in the tables.

Full-text extraction (one JSON per domain, read from the PDFs, figures included) is in fulltext-v3/.
This script
  1. replaces the abstract-only rows of these papers in trainability-performance.csv,
  2. appends their within-study rows to within-study-comparisons.csv (rid = v3 ID, 'V3-R###'),
  3. writes like-for-like-v3.csv (one row per quantum/classical pair, all selected studies),
  4. prints the counts used in main.tex (Fig. match, Tables lfl, within, train).
Coding decisions that differ from the paper's own claim are noted in NOTE.
"""
import csv, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sel = {r['sid']: r for r in csv.DictReader(open(HERE / 'master-studies-selected-v3.csv')) if r['pk_decision'] == 'select'}

# sid: (trainability, outcome, matched, classical_baseline, hardware, qubits, note)
NEW = {
 'S063': ('none', 'quantum_better', 'partial', 'LR, RF, XGBoost, GCN, GraphSAGE, GAT, Hetero-GNN, no-quantum ablation (tuning n.r.)',
          'simulator (statevector; shot test)', '8', 'AUC 0.995 vs 0.992 (Hetero-GNN, ablation); at 512 shots 0.992 = ablation; VQC head on classical GNN'),
 'S104': ('none', 'quantum_better', 'partial', 'LR, RF, XGBoost, SVM, NN (threshold by F2; no stated search)',
          'simulator; inference on ibm_brisbane, ibm_algiers', '2-8', 'VQC configurations chosen on the test set (Table 9); classical best in 4 of 28 configurations'),
 'S122': ('none', 'classical_better', 'partial', '12 classical methods, untuned (no classical SVM)',
          'real_hardware (D-Wave hybrid solver)', 'n.r.', 'paper claims a win from a 10-fold accuracy column that contradicts its own test counts; AUROC 0.99 vs 0.99 (ICCT), 0.57 vs 0.61 (LOAN)'),
 'S010': ('discussed', 'quantum_better', 'partial', 'SVM-RBF, RF, LR (CV, grid n.r.)',
          'simulator', '2-10', 'binary acc 0.993 vs 0.972 (RF); 5-class macro-F1 0.9466 vs 0.918; QSVM on ~1,000 samples'),
 'S015': ('discussed', 'classical_better', 'yes', 'RBF-SVM (grid), tuned RBF-SVM, polynomial SVM, XGBoost (settings n.r.)',
          'simulator; ~10 kernel elements on ibm_fez', '8', 'F1 0.901 vs 0.996 (XGBoost, SWaT), 0.343 vs 0.508 (HAI); QSVM beats RBF-SVM on HAI (p=0.028); kernel values at 8 qubits only'),
 'S145': ('discussed', 'classical_better', 'partial', 'PCA-TabNet (grid), RF/LightGBM/XGBoost on amplitude features (n.r.)',
          'simulator; noisy simulator for amplitude features only', '4-6', 'macro-F1 0.9086 vs 0.9426 (XGBoost); beats PCA-TabNet 0.8703'),
 'S147': ('discussed', 'classical_better', 'yes', 'OCSVM, IF, AE (grid search)',
          'simulator; IBM Torino noise model; ibm_torino', '4', 'ROC AUC 0.85 vs 0.87 (OCSVM, IF); 0.72 on hardware'),
 'S183': ('none', 'quantum_better', 'no', 'SVC-RBF, RF (no tuning reported)',
          'simulator', '3', 'acc 99.2 (QSVC+COBYLA) vs 96.65 (RF); QSVC tested on a different test set (confusion matrices); QRF matrix equals classical'),
 'S216': ('none', 'no_baseline', 'n/a', 'none (quantum baselines only)',
          'simulator; ibm_oslo', '2', 'acc 99.5 sim, 92 on ibm_oslo; scaler fitted before the split'),
 'S181': ('none', 'quantum_better', 'partial', 'SVM RBF/linear/poly/sigmoid (defaults)',
          'simulator', '2-7', 'EC5 in v3: customer churn, not fraud or anomaly; F1 49.04 vs 46.46'),
}
p = HERE / 'trainability-performance.csv'
rows = list(csv.DictReader(open(p)))
fields = list(rows[0].keys())
for r in rows:
    if r['sid'] in NEW:
        t, o, m, cb, hw, q, note = NEW[r['sid']]
        r.update(study_type='empirical', trainability=t, outcome_vs_classical=o, matched=m, classical_baseline=cb,
                 hardware=hw, qubits=q, evidence_source='fulltext', note=note)
with open(p, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

rid = {s: sel[s]['rid'] for s in sel}
WITHIN = [  # sid, domain, dataset, quantum, classical, result, setting, winner
 ('S063', 'Ledger', 'Elliptic2 (Bitcoin subgraphs, time split)', 'GNN + 8-qubit VQC head', 'LR, RF, XGBoost, GCN, GraphSAGE, GAT, Hetero-GNN; ablation without VQC', 'AUC 0.995 vs 0.992 (Hetero-GNN, ablation)', 'S+D', 'Qu.'),
 ('S104', 'Fraud', 'Bank alerts (Intesa Sanpaolo, 2% fraud)', 'VQC (2--8 qubits)', 'LR, RF, XGBoost, SVM, NN (no stated search)', 'P/R 0.962/0.995 vs 1.000/0.952 (LR), 8 PCs', 'D', 'Qu.'),
 ('S122', 'Fraud', 'Israeli card transactions; bank loans', 'SVM-QUBO (D-Wave hybrid)', '12 untuned methods (no SVM)', 'AUROC 0.99 vs 0.99; 0.57 vs 0.61 (Bal. RF)', 'D', 'Cl.'),
 ('S010', 'Intrusion', 'NSL-KDD', 'Hybrid QNN, QSVM', 'SVM-RBF, RF, LR (CV)', 'Acc.\\ 0.993 vs 0.972 (RF)', 'S+D', 'Qu.'),
 ('S015', 'Intrusion', 'SWaT; HAI', 'QSVM (8 qubits; ibm\\_fez)', 'RBF-SVM (grid), polynomial SVM, XGBoost', 'F1 0.901 vs 0.996 (SWaT), 0.343 vs 0.508 (HAI)', 'S+D', 'Cl.'),
 ('S145', 'Intrusion', 'OD-IDS2022; CIC-IDS2018', 'QATNet (4--6 qubits)', 'PCA-TabNet (grid), RF, LightGBM, XGBoost', 'Macro-F1 0.909 vs 0.943 (XGBoost)', 'S+D', 'Cl.'),
 ('S147', 'Intrusion', 'SWaT', 'Variational quantum embedding + OCSVM/IF/AE', 'OCSVM, IF, AE (grid)', 'AUC 0.85 vs 0.87; 0.72 on ibm\\_torino', 'S', 'Cl.'),
 ('S183', 'Intrusion', 'UNSW-NB15 (1,000 samples)', 'QSVC, QRF', 'SVC, RF (untuned)', 'Acc.\\ 99.2 vs 96.65 (RF); different test sets', 'S', 'Qu.'),
]
p = HERE / 'within-study-comparisons.csv'
old = [r for r in csv.reader(open(p)) if not (r and r[0].startswith('V3-'))]
with open(p, 'w', newline='') as f:
    w = csv.writer(f); w.writerows(old)
    for s, *rest in WITHIN: w.writerow(['V3-' + rid[s]] + rest)

# like-for-like pairs over all selected studies: v2 pairs (Table 6 of v2) + new pairs
LFL = [  # pair, sid, winner, matched
 ('SVM vs QSVM', 'S009', 'Cl.', 1), ('GNN vs QGNN', 'S029', 'Qu.', 0), ('GAN vs quantum GAN', 'S050', 'Tie', 1),
 ('RNN vs quantum RNN', 'S170', 'Qu.', 0), ('LSTM vs QLSTM', 'S172', 'Qu.', 0), ('PCA vs quantum PCA (IDS)', 'S023', 'Tie', 1),
 ('RBM vs quantum RBM/QBM', 'S210', 'Qu.', 1), ('RBM vs quantum RBM/QBM', 'S241', 'Mix.', 0),
 ('DNN vs hybrid quantum DNN', 'S166', 'Qu.', 0), ('AE vs quantum AE', 'S103', 'Qu.', 0),
 ('SVM vs QSVM', 'S010', 'Qu.', 0), ('SVM vs QSVM', 'S015', 'Mix.', 1), ('SVM vs QSVM', 'S183', 'Mix.', 0),
 ('GNN vs QGNN', 'S063', 'Qu.', 0), ('RF vs quantum RF', 'S183', 'Qu.', 0), ('TabNet vs quantum TabNet', 'S145', 'Qu.', 1),
 ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1), ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1),
 ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1),
]
with open(HERE / 'like-for-like-v3.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['pair', 'sid', 'rid', 'winner', 'matched'])
    for pr, s, win, m in LFL: w.writerow([pr, s, sel[s]['rid'] if s in sel else '?', win, m])

# ---- counts ----
tp = [r for r in csv.DictReader(open(HERE / 'trainability-performance.csv')) if r['sid'] in sel and r['study_type'] == 'empirical']
dom = {s: sel[s]['domain'] for s in sel}
O = {'quantum_better': 'Qu', 'tie': 'Tie', 'mixed': 'Mix', 'classical_better': 'Cl', 'no_baseline': 'NB'}
print('empirical', len(tp), collections.Counter(dom[r['sid']] for r in tp))
tab = collections.defaultdict(collections.Counter)
for r in tp: tab['measured' if r['trainability'] in ('measured', 'proven') else r['trainability']][O[r['outcome_vs_classical']]] += 1
for k, c in tab.items(): print('train', k, dict(c), sum(c.values()))
rq3 = [r for r in tp if dom[r['sid']] in ('finance', 'cyber')]
print('RQ3 studies (all selected)', sum(1 for s in sel if dom[s] in ('finance', 'cyber')),
      'empirical', len(rq3), collections.Counter(O[r['outcome_vs_classical']] for r in rq3))
for lv in ('yes', 'partial', 'no'):
    c = collections.Counter(O[r['outcome_vs_classical']] for r in rq3 if r['matched'] == lv)
    a = collections.Counter(O[r['outcome_vs_classical']] for r in tp if r['matched'] == lv)
    print('match', lv, 'RQ3', dict(c), sum(c.values()), '| all', dict(a), sum(a.values()))
c = collections.Counter((pr, win) for pr, s, win, m in LFL)
print('LfL total', len(LFL), collections.Counter(w for _, _, w, _ in LFL), 'matched', sum(m for *_, m in LFL),
      collections.Counter(w for *_, w, m in LFL if m))
