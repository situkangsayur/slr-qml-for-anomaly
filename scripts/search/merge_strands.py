"""Merge the four search strands into one master study list, move the PDFs into
Papers-download/{quantum,ml,blockchain}/, build the top-30 list and one combined BibTeX.

Run once from anywhere: python3 merge_strands.py   (idempotent: already moved files are skipped)
"""
import csv, pathlib, re, shutil, json

SLR = pathlib.Path(__file__).resolve().parent.parent
PD = SLR / 'Papers-download'
LOG = SLR / 'search-log'
STRANDS = {'rq1-threat': 'RQ1', 'rq2-qml-anomaly': 'RQ2', 'rq3-qgnn-trainability': 'RQ3', 'like-for-like': 'RQ2-LfL'}
CATS = ('quantum', 'ml', 'blockchain')

def norm_doi(d):
    return (d or '').lower().replace('https://doi.org/', '').strip()

def norm_title(t):
    return re.sub(r'[^a-z0-9]+', '', (t or '').lower())

master = {}
for strand, tag in STRANDS.items():
    src = PD / strand
    if not (src / 'candidates.csv').exists():
        src = LOG / strand
    for r in csv.DictReader(open(src / 'candidates.csv')):
        k = norm_doi(r['doi']) or norm_title(r['title'])
        r['_strand'], r['_dir'] = tag, src
        if k not in master:
            r['strands'] = tag
            master[k] = r
        else:
            m = master[k]
            if tag not in m['strands'].split(';'):
                m['strands'] += ';' + tag
            rank = {'include': 0, 'maybe': 1, 'exclude': 2}
            if rank.get(r['decision'], 3) < rank.get(m['decision'], 3):
                r['strands'] = m['strands']
                master[k] = r
            if not m.get('file') and r.get('file'):
                m['file'], m['_dir'] = r['file'], src
            m['importance'] = str(max(int(m.get('importance') or 0), int(r.get('importance') or 0)))

for c in CATS:
    (PD / c).mkdir(exist_ok=True)

moved = 0
for k, r in master.items():
    cat = r.get('category') if r.get('category') in CATS else 'quantum'
    r['category'] = cat
    f = (r.get('file') or '').strip()
    if not f:
        r['pdf'] = ''
        continue
    name = pathlib.Path(f).name
    dest = PD / cat / name
    found = None
    for strand in STRANDS:
        p = PD / strand / name
        if p.exists():
            found = p
            break
    if dest.exists():
        r['pdf'] = f'Papers-download/{cat}/{name}'
        if found:
            found.unlink()  # duplicate copy in another strand folder
    elif found:
        shutil.move(str(found), dest)
        moved += 1
        r['pdf'] = f'Papers-download/{cat}/{name}'
    else:
        r['pdf'] = ''

# leftover PDFs that no CSV row points to (e.g. excluded 'maybe' downloads)
for strand in STRANDS:
    for p in (PD / strand).glob('*.pdf'):
        dest = PD / 'quantum' / '_unlisted'
        dest.mkdir(exist_ok=True)
        shutil.move(str(p), dest / p.name)

# dataset papers are blockchain papers; method papers keep their own folder
if (PD / 'datasets').exists():
    (PD / 'blockchain' / 'datasets').mkdir(exist_ok=True)
    for p in (PD / 'datasets').iterdir():
        shutil.move(str(p), PD / 'blockchain' / 'datasets' / p.name)
    (PD / 'datasets').rmdir()
if (PD / 'style-samples').exists():
    shutil.move(str(PD / 'style-samples'), PD / 'method-kitchenham-and-style-samples')

# move strand metadata into search-log/<strand>/
for strand in STRANDS:
    s = PD / strand
    if s.exists():
        d = LOG / strand
        d.mkdir(exist_ok=True)
        for p in s.iterdir():
            shutil.move(str(p), d / p.name)
        s.rmdir()

cols = ['sid', 'decision', 'exclusion_code', 'category', 'importance', 'strands', 'year', 'title', 'authors', 'venue',
        'publisher', 'type', 'quartile_or_rank', 'doi', 'technique', 'dataset', 'signature_alg', 'key_result',
        'matched', 'winner', 'pdf', 'verified']
rows = sorted(master.values(), key=lambda r: ({'include': 0, 'maybe': 1}.get(r['decision'], 2),
                                              -int(r.get('importance') or 0), -int(r.get('year') or 0)))
inc = [r for r in rows if r['decision'] == 'include']
for i, r in enumerate(inc, 1):
    r['sid'] = f'S{i:03d}'
with open(LOG / 'master-studies.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
    w.writeheader()
    for r in rows:
        w.writerow(r)

# combined BibTeX of included studies (dedup by DOI)
seen, out = set(), []
for strand in STRANDS:
    b = (LOG / strand / 'included.bib').read_text(errors='ignore')
    for m in re.finditer(r'@\w+\s*\{[^@]*', b):
        e = m.group(0).strip()
        dm = re.search(r'doi\s*=\s*[{"]([^}"]+)', e, re.I)
        km = re.match(r'@\w+\s*\{\s*([^,]+),', e)
        k = norm_doi(dm.group(1)) if dm else (km.group(1) if km else e[:60])
        if k in seen:
            continue
        seen.add(k)
        out.append(e)
(LOG / 'included-all.bib').write_text('\n\n'.join(out) + '\n')

stats = dict(records_screened=len(rows), included=len(inc), maybe=sum(r['decision'] == 'maybe' for r in rows),
             excluded=sum(r['decision'] == 'exclude' for r in rows), moved_pdfs=moved,
             by_category={c: sum(r['category'] == c for r in inc) for c in CATS},
             by_year={y: sum(str(r['year']) == str(y) for r in inc) for y in range(2021, 2027)},
             bib_entries=len(out))
json.dump(stats, open(LOG / 'merge-stats.json', 'w'), indent=2)
print(json.dumps(stats, indent=1))
