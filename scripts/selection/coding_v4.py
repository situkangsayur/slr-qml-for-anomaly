"""SLR v4: full-text coding of the 5 EC4 papers selected in v4, then every count in the tables.

Full-text extraction is in fulltext-v4/coding-v4.json (all ten papers read for v4, including the excluded ones).
This script
  1. replaces the abstract/metadata rows of S072, S221, S229 in trainability-performance.csv
     (S003 and S076 are RQ1 implementation studies without QML and get no row),
  2. appends their within-study rows to within-study-comparisons.csv (rid = v4 ID, 'V4-R###'),
  3. writes like-for-like-v4.csv (v3 pairs + new pairs),
  4. prints the counts used in main.tex and checks the Set./Win. columns of Table tab:within in
     ../slr-paper/main.tex against them.
Run apply_selection_v4.py first.
"""
import csv, json, re, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sel = {r['sid']: r for r in csv.DictReader(open(HERE / 'master-studies-selected-v4.csv')) if r['pk_decision'] == 'select'}
assert len(sel) == 60, len(sel)

# sid: (trainability, outcome, matched, classical_baseline, hardware, qubits, note)
NEW = {
 'S072': ('discussed', 'classical_better', 'yes', 'PCA+ANN, PCA+DNN, PCA+SVM, federated PCA+ANN (same budget, no search on either side)',
          'simulator (AerSimulator, 1,000 shots)', '2, 5, 10', 'acc 76.6 vs 74.4 (ANN vs QNN, n=2), 70.1 vs 66.9 (SVM vs QSVM, n=10), federated 73.4 vs 54.7; QPCA = PCA + ZZ feature map, QNN/QSVM are classical classifiers on its outputs; coded from tables (text differs)'),
 'S221': ('none', 'quantum_better', 'partial', 'SVM, CNN (untuned; split n.r.)',
          'simulator (Cirq/TFQ emulation)', 'n.r.', 'QSVM acc 98% vs SVM 0.4-0.8 per class; QCNN better ROC; figures missing in the Europe PMC text'),
 'S229': ('discussed', 'tie', 'partial', 'MLP, InceptionNet, MTL-LSTM, FT-Transformer (source hyperparameters, no search)',
          'simulator (PennyLane; depolarizing noise simulated for R-QUPID)', '20', 'F1 0.904 vs 0.898, AUC 0.973 vs 0.974 (FT-Transformer), wins split 8/7 over 15 scenarios; paper claims a win; coded from arXiv 2601.11500'),
}
p = HERE / 'trainability-performance.csv'
rows = list(csv.DictReader(open(p)))
fields = list(rows[0].keys())
seen = set()
for r in rows:
    if r['sid'] in NEW:
        t, o, m, cb, hw, q, note = NEW[r['sid']]
        r.update(study_type='empirical', trainability=t, outcome_vs_classical=o, matched=m, classical_baseline=cb,
                 hardware=hw, qubits=q, evidence_source='fulltext', note=note)
        seen.add(r['sid'])
assert seen == set(NEW), seen
with open(p, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

rid = {s: sel[s]['rid'] for s in sel}
WITHIN = [  # sid, domain, dataset, quantum, classical, result, setting, winner
 ('S072', 'Intrusion', 'WUSTL-EHMS-2020 (666 matched samples)', 'ZZ feature map + QNN/QSVM; federated QNN', 'PCA+ANN, PCA+DNN, PCA+SVM, federated ANN (no search, same budget)', 'Acc.\\ 74.4 vs 76.6; federated 54.7 vs 73.4', 'S', 'Cl.'),
 ('S221', 'Intrusion', 'Own IoT stream dataset ($>$10M streams)', 'QSVM, QCNN (simulated)', 'SVM, CNN (untuned)', 'Acc.\\ 98\\% vs 0.4--0.8 per class', 'S', 'Qu.'),
 ('S229', 'Intrusion', 'ICS power-system attacks (15 scenarios)', 'Partitioned QNN (20 qubits)', 'MLP, InceptionNet, MTL-LSTM, FT-Transformer', 'F1 0.904 vs 0.898; AUC 0.973 vs 0.974', 'D', 'Tie'),
]
p = HERE / 'within-study-comparisons.csv'
old = [r for r in csv.reader(open(p)) if not (r and r[0].startswith('V4-'))]
with open(p, 'w', newline='') as f:
    w = csv.writer(f); w.writerows(old)
    for s, *rest in WITHIN: w.writerow(['V4-' + rid[s]] + rest)

LFL = [  # pair, sid, winner, matched  (v3 list, then v4 additions)
 ('SVM vs QSVM', 'S009', 'Cl.', 1), ('GNN vs QGNN', 'S029', 'Qu.', 0), ('GAN vs quantum GAN', 'S050', 'Tie', 1),
 ('RNN vs quantum RNN', 'S170', 'Qu.', 0), ('LSTM vs QLSTM', 'S172', 'Qu.', 0), ('PCA vs quantum PCA (IDS)', 'S023', 'Tie', 1),
 ('RBM vs quantum RBM/QBM', 'S210', 'Qu.', 1), ('RBM vs quantum RBM/QBM', 'S241', 'Mix.', 0),
 ('DNN vs hybrid quantum DNN', 'S166', 'Qu.', 0), ('AE vs quantum AE', 'S103', 'Qu.', 0),
 ('SVM vs QSVM', 'S010', 'Qu.', 0), ('SVM vs QSVM', 'S015', 'Mix.', 1), ('SVM vs QSVM', 'S183', 'Mix.', 0),
 ('GNN vs QGNN', 'S063', 'Qu.', 0), ('RF vs quantum RF', 'S183', 'Qu.', 0), ('TabNet vs quantum TabNet', 'S145', 'Qu.', 1),
 ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1), ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1),
 ('OCSVM, IF, AE vs same with quantum embedding', 'S147', 'Cl.', 1),
 # v4
 ('SVM vs QSVM', 'S221', 'Qu.', 0), ('CNN vs QCNN', 'S221', 'Qu.', 0),
 ('SVM vs QSVM', 'S072', 'Cl.', 1),
 ('ANN vs QNN on quantum features (central, federated)', 'S072', 'Cl.', 1),
 ('ANN vs QNN on quantum features (central, federated)', 'S072', 'Cl.', 1),
]
with open(HERE / 'like-for-like-v4.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['pair', 'sid', 'rid', 'winner', 'matched'])
    for pr, s, win, m in LFL: w.writerow([pr, s, sel[s]['rid'] if s in sel else '?', win, m])

# ---- counts ----
dom = {s: sel[s]['domain'] for s in sel}
print('selected', len(sel), dict(collections.Counter(dom.values())))
rq1 = [s for s in sel if 'RQ1' in sel[s]['strands'] or dom[s] == 'crypto']
tp = [r for r in csv.DictReader(open(HERE / 'trainability-performance.csv')) if r['sid'] in sel and r['study_type'] == 'empirical']
O = {'quantum_better': 'Qu', 'tie': 'Tie', 'mixed': 'Mix', 'classical_better': 'Cl', 'no_baseline': 'NB'}
print('empirical', len(tp), dict(collections.Counter(dom[r['sid']] for r in tp)))
tab = collections.defaultdict(collections.Counter)
for r in tp: tab['measured' if r['trainability'] in ('measured', 'proven') else r['trainability']][O[r['outcome_vs_classical']]] += 1
for k, c in tab.items(): print('train', k, dict(c), sum(c.values()))
tot = collections.Counter(O[r['outcome_vs_classical']] for r in tp)
print('train all', dict(tot), len(tp), '| with baseline', sum(v for k, v in tot.items() if k != 'NB'))
rq3 = [r for r in tp if dom[r['sid']] in ('finance', 'cyber')]
c3 = collections.Counter(O[r['outcome_vs_classical']] for r in rq3)
print('RQ3 studies (all selected)', sum(1 for s in sel if dom[s] in ('finance', 'cyber')), 'empirical', len(rq3), dict(c3),
      '| with baseline', len(rq3) - c3['NB'])
for lv in ('yes', 'partial', 'no'):
    c = collections.Counter(O[r['outcome_vs_classical']] for r in rq3 if r['matched'] == lv)
    a = collections.Counter(O[r['outcome_vs_classical']] for r in tp if r['matched'] == lv)
    n = sum(a.values())
    print('match', lv, 'RQ3', dict(c), sum(c.values()), '| all', dict(a), n,
          '| fig %%: Qu %.1f, Cl/Tie %.1f, Mix %.1f' % tuple(100 * x / n for x in (a['Qu'], a['Cl'] + a['Tie'], a['Mix'])))
print('LfL total', len(LFL), dict(collections.Counter(w for _, _, w, _ in LFL)), 'matched', sum(m for *_, m in LFL),
      dict(collections.Counter(w for *_, w, m in LFL if m)))
byp = collections.defaultdict(lambda: collections.Counter())
for pr, s, win, m in LFL: byp[pr][win] += 1; byp[pr]['Tot'] += 1; byp[pr]['Matched'] += m
for pr, c in byp.items(): print('  LfL row', pr, dict(c))
HW = re.compile(r'ibm_|ibmq|D-Wave|IonQ|coherent Ising|real_hardware|hardware \(', re.I)
# as in v3: S046 uses an IBM noise model only; the small-scale IBM Manila check of S239 is not counted
HW_NOT = {'S046', 'S239'}
hw = sorted(r['sid'] for r in tp if HW.search(r['hardware']) and r['sid'] not in HW_NOT)
print('hardware (at least partly)', len(hw), hw)

# check Table tab:within in main.tex
tex = (HERE.parent / 'slr-paper' / 'main.tex').read_text()
blk = tex[tex.index('\\label{tab:within}'):]
blk = blk[:blk.index('\\end{tabularx}')]
rowsw = [l for l in blk.splitlines() if l.startswith('\\cite')]
sw = collections.Counter()
for l in rowsw:
    parts = [x.strip() for x in l.rstrip('\\ ').split('&')]
    st, win = parts[-2], parts[-1]
    g = 'S/S+D' if st in ('S', 'S+D') else st
    sw[(g, win)] += 1; sw[(g, 'n')] += 1
print('Table within rows', len(rowsw))
for g in ('S/S+D', 'D', 'L'):
    print('  setting', g, sw[(g, 'n')], {k[1]: v for k, v in sw.items() if k[0] == g and k[1] != 'n'})
