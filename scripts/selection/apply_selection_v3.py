"""SLR v3 (2026-11-26): v2 selection plus EC4 studies whose full text was retrieved afterwards.

The search, the first selection (E1-E7), and the v2 criteria (EC5, EC6) are unchanged.
EC4 papers downloaded after v2 (folder bimbingan/slr-v2-42-paper/yang-blm-terunduh-yang-sudah-terunduh/)
were read in full and re-screened with IC1-IC4 and EC1-EC6:
  - 13 pass and are selected (S063 uses Elliptic2 Bitcoin subgraphs, so its domain is ledger); they get R043.. so that R001-R042 keep their v2 numbers;
  - S181 (customer churn, not fraud or anomaly) is excluded by EC5 instead of EC4;
  - S003 is still EC4 (download incomplete).
Input : master-studies-selected-v2.csv
Output: master-studies-selected-v3.csv (pk_decision/pk_code/rid/domain updated, rid_v2 added),
        selection-stats-v3.json
"""
import csv, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
NEW = [  # (sid, domain), in the order of the EC4 list
    ('S054', 'crypto'), ('S073', 'crypto'), ('S137', 'crypto'), ('S139', 'crypto'),
    ('S063', 'ledger'), ('S104', 'finance'), ('S122', 'finance'),
    ('S010', 'cyber'), ('S015', 'cyber'), ('S145', 'cyber'), ('S147', 'cyber'), ('S183', 'cyber'), ('S216', 'cyber'),
]
EC5_FULLTEXT = {'S181'}  # QSVM vs SVM on customer churn: finance, but not fraud or anomaly detection

rows = list(csv.reader(open(HERE / 'master-studies-selected-v2.csv')))
h = rows[0]
ix = {n: i for i, n in enumerate(h)}  # last occurrence wins (duplicated pk_* columns)
out = [h + ['rid_v2']]
new = dict(NEW)
order = {s: i for i, (s, _) in enumerate(NEW)}
sel, added = [], {}
for r in rows[1:]:
    r = r + ['']
    sid = r[ix['sid']]
    if r[ix['pk_decision']] == 'select':
        r[-1] = r[ix['rid']]
        sel.append(r)
    elif sid in new:
        assert r[ix['pk_code']] == 'EC4', sid
        r[ix['pk_decision']], r[ix['pk_code']], r[ix['domain']] = 'select', '', new[sid]
        added[sid] = r
    elif sid in EC5_FULLTEXT:
        assert r[ix['pk_code']] == 'EC4', sid
        r[ix['pk_code']] = 'EC5'
    out.append(r)
assert len(added) == len(NEW)
for i, sid in enumerate(sorted(added, key=order.get), len(sel) + 1):
    added[sid][ix['rid']] = f'R{i:03d}'
sel += sorted(added.values(), key=lambda r: r[ix['rid']])
with open(HERE / 'master-studies-selected-v3.csv', 'w', newline='') as f:
    csv.writer(f).writerows(out)

codes = collections.Counter(r[ix['pk_code']] for r in out[1:] if r[ix['pk_decision']] == 'exclude')
dom = collections.Counter(r[ix['domain']] for r in sel)
yrs = {y: dict(collections.Counter(r[ix['domain']] for r in sel if str(r[ix['year']]) == str(y)))
       for y in range(2021, 2027)}
typ = collections.Counter(r[ix['type']] for r in sel)
json.dump(dict(v2_selected=42, v3_selected=len(sel), added_from_ec4={s: added[s][ix['rid']] for s in added},
               moved_ec4_to_ec5=sorted(EC5_FULLTEXT), stage4_exclusions=dict(codes), by_domain=dict(dom),
               by_year_domain=yrs, by_type=dict(typ)),
          open(HERE / 'selection-stats-v3.json', 'w'), indent=1, ensure_ascii=False)
print(len(sel), dict(codes), dict(dom), dict(typ))
for y, d in yrs.items(): print(y, d)
