"""Strict re-run of the SLR search (2026-11-08): every string contains the chain block C.
OpenAlex title_and_abstract.search, window 2021-01-01..2026-09-30, peer-review-able types.
Output: hits/<ID>.jsonl.gz (raw records, gzip), search-log.csv (ID, string, date, hits)."""
import json, time, urllib.parse, urllib.request, pathlib, csv, datetime, sys
HERE = pathlib.Path(__file__).resolve().parent
(HERE / 'hits').mkdir(exist_ok=True)
C = '(blockchain OR "distributed ledger" OR hyperledger OR ethereum OR bitcoin OR cryptocurrency OR "smart contract" OR defi)'
S = '(ECDSA OR "digital signature" OR "elliptic curve" OR "key recovery" OR "signature scheme")'
Q = '(quantum OR Shor OR "quantum attack" OR "post-quantum")'
K = '("quantum machine learning" OR "quantum kernel" OR QSVM OR "variational quantum" OR "quantum neural" OR QNN OR "quantum autoencoder" OR "hybrid quantum" OR "quantum convolutional" OR "quantum support vector" OR "quantum annealing" OR "quantum-inspired")'
A = '("anomaly detection" OR "fraud detection" OR "intrusion detection" OR illicit OR "money laundering" OR phishing OR outlier OR anomaly OR fraud OR vulnerability OR scam OR ponzi)'
G = '("quantum graph neural network" OR QGNN OR "quantum graph" OR "quantum message passing" OR "quantum walk" OR "graph kernel" OR QUBO OR "quantum reservoir" OR "tensor network")'
T = '(equivariant OR "barren plateau" OR trainability OR "geometric quantum machine learning")'
P = '(("support vector" AND QSVM) OR ("neural network" AND "quantum neural") OR (autoencoder AND "quantum autoencoder") OR ("decision tree" AND quantum) OR ("random forest" AND quantum) OR (XGBoost AND quantum) OR (LSTM AND "quantum LSTM") OR (GNN AND quantum) OR (classical AND quantum AND comparison))'
STRINGS = {
 'RQ1-1': f'{Q} AND {C} AND {S}',
 'RQ1-2': f'{S} AND {C} AND (attack OR forgery OR "nonce reuse" OR "key leakage")',
 'RQ1-3': f'(Shor OR "resource estimate" OR "logical qubits") AND {C}',
 'RQ1-4': f'(Fabric OR hyperledger) AND (ECDSA OR Idemix OR "identity mixer") AND {Q}',
 'RQ2-1': f'{K} AND {A} AND {C}',
 'RQ2-2': f'quantum AND {A} AND {C} AND ("machine learning" OR classifier OR "neural network" OR learning)',
 'RQ3-1': f'{G} AND {C}',
 'RQ3-2': f'quantum AND {T} AND {C}',
 'RQ3-3': f'quantum AND ("graph neural network" OR GNN OR "graph convolutional" OR "graph attention") AND {C}',
 'LfL-1': f'{P} AND {C}',
}
FILT = 'from_publication_date:2021-01-01,to_publication_date:2026-09-30,type:article|conference-paper|review|book-chapter'
SEL = 'id,doi,title,publication_year,type,primary_location,authorships,abstract_inverted_index,best_oa_location,open_access,cited_by_count'
def get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'slr-rerun/1.0'}), timeout=60) as r:
                b = r.read().decode()
            if b.lstrip().startswith('<'):  # bot wall / HTML instead of JSON
                raise RuntimeError('HTML response')
            return json.loads(b)
        except Exception as e:
            print('retry', k, e, file=sys.stderr); time.sleep(5 * (k + 1))
    raise SystemExit('failed: ' + url)
rows = []
today = datetime.date.today().isoformat()
only = sys.argv[1:]
for sid, s in STRINGS.items():
    if only and sid not in only: continue
    out = HERE / 'hits' / f'{sid}.jsonl'
    n, total, page = 0, None, 1
    with open(out, 'w') as f:
        while True:   # basic paging (cursor paging needs an API key); top 1,000 by relevance at most
            url = ('https://api.openalex.org/works?filter=' + urllib.parse.quote(f'title_and_abstract.search:{s},{FILT}', safe=':,|')
                   + f'&per-page=200&page={page}&select={SEL}')
            d = get(url)
            total = d['meta']['count']
            for w in d['results']:
                f.write(json.dumps(w) + '\n'); n += 1
            if not d['results'] or n >= min(total, 1000): break
            page += 1; time.sleep(0.3)
    rows.append([sid, s, today, total, n])
    print(sid, total, n, flush=True)
with open(HERE / 'search-log.csv', 'a', newline='') as f:
    w = csv.writer(f)
    if f.tell() == 0: w.writerow(['id', 'string', 'date_run', 'hits', 'retrieved'])
    w.writerows(rows)
