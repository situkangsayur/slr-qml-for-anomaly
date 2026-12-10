"""SLR v2 (2026-11-08): same search results and first selection as v1, plus two new exclusion criteria.

EC5: the case/data is neither a blockchain/ledger, nor attack/anomaly detection in security
     (cryptography or encryption broken, cyber intrusion), nor economy/finance
     (e.g. MNIST/image benchmarks, high-energy physics, UCI/general benchmarks, health, energy).
EC6: theory or benchmark study without an application case (e.g. barren-plateau or equivariance theory,
     classical surrogates); such papers may still be cited as background, never as selected papers.
EC3 is re-checked: a conceptual mapping without experiments counts as secondary.

Domain of each v1 selected paper is assigned by hand from its full-text coding (dataset/technique columns);
the assignment is listed below so it can be audited.
Input : master-studies-selected.csv (v1, rid R001..R104)
Output: master-studies-selected-v2.csv (pk_decision/pk_code updated, rid renumbered, rid_v1 kept),
        selection-stats-v2.json
"""
import csv, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
DOMAIN = {}
def put(dom, ids): DOMAIN.update({f'R{i:03d}': dom for i in ids})
put('ledger', [26, 37, 40, 70, 71, 97, 99])
put('crypto', [1, 4, 17, 21, 22, 31, 32, 36, 44, 50, 51, 63, 80, 86, 87])
put('finance', [2, 10, 15, 23, 27, 33, 45, 67, 72, 73, 74, 75, 98])
put('cyber', [5, 46, 88, 95, 96, 100, 101])
EC3_V2 = {'R066',   # conceptual mapping of QML for financial crime, no experiments
          'R035'}   # STRIDE-based quantum risk assessment, coded [SECONDARY] in v1
# R011 (QSVDD): full text uses only MNIST/Fashion-MNIST; 'credit card' appears only in its references -> EC5
THEORY = {f'R{i:03d}' for i in [3, 6, 7, 12, 13, 14, 16, 19, 20, 24, 28, 29, 30, 42, 47, 48, 52, 53, 54, 59, 60,
                                 65, 79, 83, 85, 89, 91, 94]}
rows = list(csv.reader(open(HERE / 'master-studies-selected.csv')))
h = rows[0]
ix = {n: i for i, n in enumerate(h)}           # last occurrence wins (duplicated pk_* columns)
out_h = h + ['domain', 'rid_v1']
out, stats, sel = [out_h], collections.Counter(), []
for r in rows[1:]:
    r = r + ['', '']
    if r[ix['pk_decision']] == 'select':
        old = r[ix['rid']]
        r[-1] = old
        if old in EC3_V2: code = 'EC3'
        elif old in THEORY: code = 'EC6'
        elif old not in DOMAIN: code = 'EC5'
        else: code = ''
        r[-2] = DOMAIN.get(old, '')
        if code:
            r[ix['pk_decision']], r[ix['pk_code']], r[ix['rid']] = 'exclude', code, ''
            stats[code] += 1
        else:
            sel.append(r)
    out.append(r)
for i, r in enumerate(sel, 1):
    r[ix['rid']] = f'R{i:03d}'
with open(HERE / 'master-studies-selected-v2.csv', 'w', newline='') as f:
    csv.writer(f).writerows(out)
dom = collections.Counter(r[-2] for r in sel)
yrs = {y: sum(1 for r in sel if str(r[ix['year']]) == str(y)) for y in range(2021, 2027)}
json.dump(dict(v1_selected=104, v2_selected=len(sel), v2_new_exclusions=dict(stats), by_domain=dict(dom),
               by_year=yrs, map_v1_to_v2={r[-1]: r[ix['rid']] for r in sel}),
          open(HERE / 'selection-stats-v2.json', 'w'), indent=1)
print(len(sel), dict(stats), dict(dom), yrs)
