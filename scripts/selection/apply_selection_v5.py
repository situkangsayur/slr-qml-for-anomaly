"""SLR v5 (2026-11-27): v4 selection with a narrowed EC5.

Decision of the author: cybersecurity studies whose case is unrelated to ledgers are excluded unless a
blockchain is part of the system. EC5 now reads: the case is neither a blockchain or ledger, nor an attack on
cryptography, nor fraud or anomaly detection in finance, nor intrusion detection on IT networks or hosts;
industrial-control, medical, vehicular and power-system detectors are excluded unless a blockchain is part of
the system. IT/network intrusion, DDoS, botnet, ransomware, EDR and phishing studies stay.
Moved from select to EC5 (cited as background only, never counted):
  R051 S015 SWaT/HAI (industrial control)      R053 S147 SWaT (industrial control)
  R036 S230 IoMT (medical)                     R058 S072 WUSTL-EHMS (medical IoT)
  R035 S210 CAN-bus (in-vehicle)               R060 S229 ICS power system (smart grid)
  R040 S239 SWaT/TON_IoT federated learning (author's decision: the exception requires that the study uses a
            blockchain in its system or data; note that the full text does describe a Fabric 2.5 shard ledger
            for provenance, so this exclusion rests on the author's reading, see README)
R038 S235 stays: it deploys a Hyperledger Besu PoA network and uses 10,000 Ethereum transactions from Etherscan.
Second check (EC3, secondary studies): every remaining selected study was checked against its full text;
  R024 S131 (Kearney and Perez-Delgado 2021) moves to EC3: qualitative risk ranking of cryptocurrencies from known
            attacks (Shor, Grover), no new experiment, estimate, attack or implementation.
R### of the remaining studies are unchanged, so they match earlier documents; the eight removed IDs simply
disappear (gaps in the numbering are intended; rid_v4 keeps the old ID of every row).
Input : master-studies-selected-v4.csv
Output: master-studies-selected-v5.csv (pk_decision/pk_code updated, rid emptied for the eight, rid_v4 added),
        selection-stats-v5.json
"""
import csv, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
TO_EC5 = {'S015': 'R051', 'S147': 'R053', 'S230': 'R036', 'S072': 'R058', 'S210': 'R035', 'S229': 'R060', 'S239': 'R040'}
TO_EC3 = {'S131': 'R024'}

rows = list(csv.reader(open(HERE / 'master-studies-selected-v4.csv')))
h = rows[0]
ix = {n: i for i, n in enumerate(h)}  # last occurrence wins (duplicated pk_* columns)
out = [h + ['rid_v4']]
sel, moved = [], {}
for r in rows[1:]:
    r = r + ['']
    sid = r[ix['sid']]
    r[-1] = r[ix['rid']]
    if sid in TO_EC5 or sid in TO_EC3:
        code, old = ('EC5', TO_EC5[sid]) if sid in TO_EC5 else ('EC3', TO_EC3[sid])
        assert r[ix['pk_decision']] == 'select' and r[ix['rid']] == old, sid
        r[ix['pk_decision']], r[ix['pk_code']], r[ix['rid']] = 'exclude', code, ''
        moved[sid] = (old, code)
    elif r[ix['pk_decision']] == 'select':
        sel.append(r)
    out.append(r)
assert len(moved) == 8
with open(HERE / 'master-studies-selected-v5.csv', 'w', newline='') as f:
    csv.writer(f).writerows(out)

codes = collections.Counter(r[ix['pk_code']] for r in out[1:] if r[ix['pk_decision']] == 'exclude')
dom = collections.Counter(r[ix['domain']] for r in sel)
yrs = {y: dict(collections.Counter(r[ix['domain']] for r in sel if str(r[ix['year']]) == str(y)))
       for y in range(2021, 2027)}
typ = collections.Counter(r[ix['type']] for r in sel)
json.dump(dict(v4_selected=60, v5_selected=len(sel), moved_from_select={k: f'{v[0]} -> {v[1]}' for k, v in moved.items()},
               ec5_v5='case is neither a blockchain/ledger, nor an attack on cryptography, nor fraud/anomaly detection in finance, '
                      'nor intrusion detection on IT networks or hosts; industrial-control, medical, vehicular and power-system '
                      'detectors excluded unless a blockchain is part of the system',
               stage4_exclusions=dict(codes), by_domain=dict(dom), by_year_domain=yrs, by_type=dict(typ)),
          open(HERE / 'selection-stats-v5.json', 'w'), indent=1, ensure_ascii=False)
print(len(sel), dict(codes), dict(dom), dict(typ))
for y, d in yrs.items(): print(y, d)
