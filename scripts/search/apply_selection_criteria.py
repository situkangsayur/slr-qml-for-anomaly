"""Apply the inclusion/exclusion criteria IC1-IC4 / EC1-EC4 (broad reading of IC1) to the main SLR.

Input : master-studies.csv (253 included after the first selection, S001..S253)
Output: master-studies-selected.csv  -> adds columns pk_decision, pk_code, rid (R001.. for selected papers)
        selection-stats.json          -> counts used by the paper and slides

IC1 (broad): quantum / QML study on anomaly, fraud, intrusion detection or quantum graph learning
             (strands RQ2, RQ2-LfL, RQ3) or a quantum/QML study on blockchain security.
IC2        : RQ1 study of cryptographic vulnerabilities addressed with quantum computing or ML.
IC3/EC2    : peer reviewed (already enforced, E2 in the first selection).
EC1        : classical only (no quantum computing, no ML attack on post-quantum cryptography).
EC3        : secondary study (review, survey, SoK, perspective).
EC4        : full text not retrieved.
"""
import csv, json, re, collections, pathlib

HERE = pathlib.Path(__file__).resolve().parent
BC = re.compile(r'blockchain|ledger|ethereum|bitcoin|crypto|hyperledger|fabric|defi|smart contract|phish|secp256k1|ecdsa', re.I)
SEC = re.compile(r'\breview\b|survey|\bsok\b|systematization|perspective', re.I)

rows = list(csv.DictReader(open(HERE / 'master-studies.csv')))
inc = [r for r in rows if r['decision'] == 'include']
stats = collections.Counter()
for r in inc:
    t = ' '.join([r['title'], r['technique'], r['dataset'], r['signature_alg'], r['key_result']])
    q = r['category'] == 'quantum' or bool(re.search(r'quantum', t, re.I))
    ml_crypto = r['category'] == 'ml' and bool(re.search(r'LWE|lattice|cryptanal|attack', t, re.I))
    rq1 = 'RQ1' in r['strands']
    ic1 = q and (BC.search(t) is not None or any(s in r['strands'] for s in ('RQ2', 'RQ3')))
    ic2 = rq1 and (q or ml_crypto)
    if not (ic1 or ic2):
        code = 'EC1' if not q and not ml_crypto else 'IC'
    elif SEC.search(r['title']):
        code = 'EC3'
    elif not r['pdf']:
        code = 'EC4'
    else:
        code = ''
    r['pk_decision'] = 'select' if not code else 'exclude'
    r['pk_code'] = code
    stats[code or 'selected'] += 1

sel = [r for r in inc if r['pk_decision'] == 'select']
for i, r in enumerate(sel, 1):          # keep the S order (importance, then year)
    r['rid'] = f'R{i:03d}'
cols = list(rows[0].keys()) + ['pk_decision', 'pk_code', 'rid']
with open(HERE / 'master-studies-selected.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
    w.writeheader()
    for r in rows:
        w.writerow(r)

def by(field, vals, subset):
    return {v: sum(1 for r in subset if r[field] == v) for v in vals}
out = dict(
    first_selection=len(inc), selected=len(sel), excluded=dict(stats),
    by_category=by('category', ['quantum', 'blockchain', 'ml'], sel),
    by_year={y: sum(1 for r in sel if str(r['year']) == str(y)) for y in range(2021, 2027)},
    by_year_cat={c: [sum(1 for r in sel if r['category'] == c and str(r['year']) == str(y)) for y in range(2021, 2027)]
                 for c in ['quantum', 'blockchain', 'ml']},
    by_strand={s: sum(1 for r in sel if s in r['strands'].split(';')) for s in ['RQ1', 'RQ2', 'RQ2-LfL', 'RQ3']},
    journals=sum(1 for r in sel if r['type'] in ('article', 'journal-article', 'journal')),
)
json.dump(out, open(HERE / 'selection-stats.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
