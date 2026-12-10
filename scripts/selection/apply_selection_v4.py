"""SLR v4 (2026-11-27): v3 selection plus the second batch of EC4 studies whose full text was retrieved.

Search, first selection (E1-E7) and criteria (IC1-IC4, EC1-EC6) are unchanged from v2/v3.
Ten EC4 papers were downloaded after v3 (folder bimbingan/slr-v2-42-paper/yang-blm-terunduh-yang-sudah-terunduh/),
read in full and re-screened:
  - 5 pass and are selected; they get R056.. in the order of the EC4 list, so R001-R055 keep their v3 numbers;
    S003 and S076 (PQC migration on Hyperledger Fabric) take domain 'ledger', as PQFabric (R011) did;
  - S234 (cacao images) and S017 (speech) are excluded by EC5 instead of EC4;
  - S086 (equivariant QGNN on QM9/OC20/ModelNet40) and S152 (quantum-walk encoding on graph benchmarks) by EC6;
  - S038 stays EC4: only an earlier arXiv preprint (2211.00004) is available, and it lacks the QRAC content
    of the QCE 2023 paper; arXiv 2607.12828 is the closest proxy but is not peer reviewed.
Input : master-studies-selected-v3.csv
Output: master-studies-selected-v4.csv (pk_decision/pk_code/rid/domain updated, rid_v3 added),
        selection-stats-v4.json
"""
import csv, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
NEW = [  # (sid, domain), in the order of the EC4 list (checklist-unduhan-ec4.md)
    ('S003', 'ledger'), ('S076', 'ledger'), ('S072', 'cyber'), ('S221', 'cyber'), ('S229', 'cyber'),
]
EC5_FULLTEXT = {'S234', 'S017'}
EC6_FULLTEXT = {'S086', 'S152'}

rows = list(csv.reader(open(HERE / 'master-studies-selected-v3.csv')))
h = rows[0]
ix = {n: i for i, n in enumerate(h)}  # last occurrence wins (duplicated pk_* columns)
out = [h + ['rid_v3']]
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
    elif sid in EC5_FULLTEXT | EC6_FULLTEXT:
        assert r[ix['pk_code']] == 'EC4', sid
        r[ix['pk_code']] = 'EC5' if sid in EC5_FULLTEXT else 'EC6'
    out.append(r)
assert len(added) == len(NEW)
for i, sid in enumerate(sorted(added, key=order.get), len(sel) + 1):
    added[sid][ix['rid']] = f'R{i:03d}'
sel += sorted(added.values(), key=lambda r: r[ix['rid']])
with open(HERE / 'master-studies-selected-v4.csv', 'w', newline='') as f:
    csv.writer(f).writerows(out)

codes = collections.Counter(r[ix['pk_code']] for r in out[1:] if r[ix['pk_decision']] == 'exclude')
dom = collections.Counter(r[ix['domain']] for r in sel)
yrs = {y: dict(collections.Counter(r[ix['domain']] for r in sel if str(r[ix['year']]) == str(y)))
       for y in range(2021, 2027)}
typ = collections.Counter(r[ix['type']] for r in sel)
json.dump(dict(v3_selected=55, v4_selected=len(sel), added_from_ec4={s: added[s][ix['rid']] for s in added},
               moved_ec4_to_ec5=sorted(EC5_FULLTEXT), moved_ec4_to_ec6=sorted(EC6_FULLTEXT),
               still_ec4_with_preprint={'S038': 'arXiv 2211.00004 (precursor); closest proxy arXiv 2607.12828, not peer reviewed'},
               stage4_exclusions=dict(codes), by_domain=dict(dom), by_year_domain=yrs, by_type=dict(typ)),
          open(HERE / 'selection-stats-v4.json', 'w'), indent=1, ensure_ascii=False)
print(len(sel), dict(codes), dict(dom), dict(typ))
for y, d in yrs.items(): print(y, d)
for s in added: print(s, added[s][ix['rid']], added[s][ix['domain']], added[s][ix['type']], added[s][ix['year']])
