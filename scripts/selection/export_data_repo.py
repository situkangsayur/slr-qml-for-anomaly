#!/usr/bin/env python3
"""Build the public data export in ../data-repo/ from the v7 coding files.

Reads: master-studies-selected-v7.csv, trainability-performance-v7.csv, qa-v7.csv,
like-for-like-v7.csv, within-study-comparisons-v7.csv, ../datasets/*.tex,
../datasets/datasets.bib, ../slr-paper/references.bib, ../slr-paper/main.tex,
and the per-strand search logs of the first SLR run (../../slr/search-log/*/search-log.md).
Writes clean CSV and BibTeX files only (no PDFs, no local paths, no internal notes).
"""
import csv
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
V7 = HERE.parent
OUT = V7 / "data-repo"
OUT.mkdir(exist_ok=True)
SLR1 = V7.parent / "slr" / "search-log"
CHECKED = "2026-11-29"
BAD = re.compile(r"claude|gemini|anthropic|openai|gpt|assistant|ai tool|web ?search|agent|/home/|scratchpad|papers-download", re.I)


def write(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


# ------------------------------------------------------------------ bib parsing
def parse_bib(path):
    txt = open(path, encoding="utf-8").read()
    ents = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", txt):
        start = m.start()
        depth, i = 0, txt.index("{", start)
        for j in range(i, len(txt)):
            if txt[j] == "{":
                depth += 1
            elif txt[j] == "}":
                depth -= 1
                if depth == 0:
                    break
        ents[m.group(2)] = txt[start:j + 1]
    return ents


def field(entry, name):
    m = re.search(r"\b" + name + r"\s*=\s*", entry, re.I)
    if not m:
        return ""
    k = m.end()
    if entry[k] == "{":
        depth = 0
        for j in range(k, len(entry)):
            depth += entry[j] == "{"
            depth -= entry[j] == "}"
            if depth == 0:
                return entry[k + 1:j].strip()
    if entry[k] == '"':
        return entry[k + 1:entry.index('"', k + 1)]
    return re.match(r"[^,}\n]+", entry[k:]).group(0).strip()


refs = parse_bib(V7 / "slr-paper" / "references.bib")
dsbib = parse_bib(V7 / "datasets" / "datasets.bib")
allbib = dict(dsbib)
allbib.update(refs)


def doi_or_url(keys):
    for k in keys:
        e = allbib.get(k)
        if not e:
            continue
        d = field(e, "doi")
        if d:
            return "https://doi.org/" + re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
        u = field(e, "url")
        if u:
            return u
    return ""


# ------------------------------------------------------------------ datasets.csv
DS_URL = {  # dataset name -> (dataset_url, license)
    "Elliptic": ("https://www.kaggle.com/datasets/ellipticco/elliptic-data-set", "CC BY-NC-ND 4.0"),
    "Elliptic++": ("https://github.com/git-disl/EllipticPlusPlus", "not stated"),
    "Elliptic2": ("https://www.kaggle.com/datasets/ellipticco/elliptic2-data-set", "CC BY-NC-ND 4.0"),
    "BitcoinHeist": ("https://archive.ics.uci.edu/dataset/526/bitcoinheistransomwareaddressdataset", "CC BY 4.0"),
    "BABD-13": ("https://www.kaggle.com/datasets/lemonx/babd13", "CC BY-NC-ND 4.0"),
    "Chartalist": ("https://github.com/cakcora/chartalist", "code MIT; data CC BY-NC"),
    "Biased Nonce Sense": ("", ""), "Half-half nonces": ("", ""), "Key leakage": ("", ""),
    "Exposed public keys": ("", ""), "Biased nonces": ("", ""),
    "XBlock-ETH": ("http://xblock.pro/xblock-eth.html", "XBlock terms"),
    "Ponzi contracts": ("http://xblock.pro/api/info/dataset?id=22", "XBlock terms"),
    "Phishing network": ("http://xblock.pro/api/info/dataset?id=7", "XBlock terms"),
    "MulDiGraph": ("http://xblock.pro/api/info/dataset?id=13", "XBlock terms"),
    "ETH fraud (Kaggle)": ("https://www.kaggle.com/datasets/vagifa/ethereum-frauddetection-dataset", "ODbL"),
    "BERT4ETH": ("https://github.com/git-disl/BERT4ETH", "not stated"),
    "TxPhishScope": ("https://github.com/blocksecteam/TxPhishScope", "not stated"),
    "PTXPhish": ("https://github.com/HypoopyH/PTXPhish", "not stated"),
    "Phishing in Wonderland": ("", ""),
    "NFT phishing": ("http://xblock.pro/api/info/dataset?id=66", "XBlock terms"),
    "Temporal phishing": ("http://xblock.pro/api/info/dataset?id=68", "XBlock terms"),
    "ScamSweeper / EPTransNet": ("https://figshare.com/s/65d00a4c50c9d5188c06", "not stated"),
    "TokenScout": ("https://bit.ly/erc20-token-transfers", "not stated"),
    "MCGoG": ("https://github.com/Xtra-Computing/Cryptocurrency-Graphs-of-graphs", "CC BY-NC-SA"),
    "ERC-20 trades": ("https://doi.org/10.7910/DVN/REODCK", "CC0"),
    "DeFi SoK": ("", ""),
    "DeFiHackLabs": ("https://github.com/SunWeb3Sec/DeFiHackLabs", "Apache-2.0"),
    "HOUSTON": ("https://github.com/ucsb-seclab/houston", "not stated"),
    "MEV/front-running": ("", ""),
    "Siguard": ("https://github.com/Jiashuo-Zhang/Siguard", "GPL-3.0"),
    "CrySol": ("https://github.com/Jiashuo-Zhang/CrySol", "Apache-2.0"),
    "LASiR SRV": ("https://anonymous.4open.science/r/LASiR-B207", "not stated"),
    "Signature replay": ("https://anonymous.4open.science/r/LASiR-B207", "not stated"),
    "Blind message": ("https://github.com/d0scoo1/Web3AuthChecker", "MIT (tool)"),
    "Exploitable bugs": ("", ""),
    "SWC benchmarks": ("https://github.com/smartbugs/smartbugs-wild", "see repositories"),
    "BNaT": ("https://github.com/DoHaiSon/BNaT", "GPL-2.0"),
    "Slashing records": ("https://beaconcha.in/validators/slashings", "explorer terms"),
    "BLOCKBENCH": ("https://github.com/ooibc88/blockbench", "Apache-2.0"),
    "Fabric testbeds": ("https://github.com/ooibc88/blockbench", "Apache-2.0"),
    "Malicious behavior": ("", ""), "Conflicting tx attacks": ("", ""),
    "Fabric/Besu perf.": ("https://doi.org/10.21227/gwkr-3d90", "CC BY (account required)"),
    "SolPhishDataset": ("https://github.com/liziwei1/SolPhishHunter", "not stated"),
    "Solana phishing": ("https://github.com/liziwei1/SolPhishHunter", "not stated"),
    "SolRPDS": ("https://github.com/DeFiLabX/SolRPDS", "not stated"),
    "Taproot SoK": ("", ""),
    "Raw ledgers": ("https://cloud.google.com/bigquery/public-data", "Google public dataset terms"),
    "Cardano / Polkadot": ("", ""),
}


def detex(s):
    s = s.replace("\\,", " ").replace("$\\approx$", "~").replace("$>$", ">").replace("\\%", "%")
    s = s.replace("\\ldots", "...").replace("\\_", "_").replace("--", "-").replace("\\ ", " ")
    s = re.sub(r"\\texttt\{([^}]*)\}", r"\1", s)
    s = re.sub(r"~?\\cite\{[^}]*\}", "", s)
    s = re.sub(r"\$\^\{\*\}\$", "*", s)
    s = s.replace("\\-", "").replace("$v,r,s$", "v,r,s").replace("$", "")
    return re.sub(r"\s+", " ", s).strip()


def parse_rows(path, ncols):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line.endswith("\\\\") or line.startswith(("\\multicolumn", "\\textbf", "%")):
            continue
        cells = [c.strip() for c in line[:-2].split(" & ")]
        if len(cells) < 4:
            continue
        out.append(cells)
    return out


def marker_and_name(cell):
    keys = re.findall(r"\\cite\{([^}]*)\}", cell)
    keys = [k.strip() for g in keys for k in g.split(",")]
    access = "public"
    if "\\S" in cell:
        access = "none (no released dataset)"
    elif "\\P" in cell:
        access = "partial or fragile release"
    prelim = "yes" if "\\dag" in cell else "no"
    name = re.sub(r"\\cite\{[^}]*\}", "", cell)
    name = name.replace("\\dag", "").replace("\\S", "").replace("\\P", "").replace("~", "").strip()
    return name, keys, access, prelim


rows = []
for cells in parse_rows(V7 / "datasets" / "appendix-datasets-longtable.tex", 9):
    name, keys, access, prelim = marker_and_name(cells[0])
    if len(cells) == 4:  # Cardano / Polkadot gap row with multicolumn
        chain, scheme, label, size, sig, temp, phase, imp = cells[1], cells[2], "none found (gap)", "", "", "", "gap", ""
    else:
        chain, scheme, label, size, sig, temp, phase, imp = cells[1:9]
    url, lic = DS_URL.get(name, ("", ""))
    rows.append(["Appendix A", name, detex(chain), detex(scheme), detex(label), detex(size), detex(sig),
                 detex(temp), detex(phase), imp, "; ".join(keys), doi_or_url(keys), url, access, prelim, lic, CHECKED])
for cells in parse_rows(V7 / "datasets" / "dataset-table-compact.tex", 7):
    name, keys, access, prelim = marker_and_name(cells[0])
    chain, scheme = (detex(cells[1]).split(" / ", 1) + [""])[:2]
    url, lic = DS_URL.get(name, ("", ""))
    rows.append(["Table 12", name, chain, scheme, detex(cells[2]), detex(cells[3]), detex(cells[4]),
                 detex(cells[5]), detex(cells[6]), "", "; ".join(keys), doi_or_url(keys), url, access, prelim, lic, CHECKED])
missing = sorted({r[1] for r in rows if r[1] not in DS_URL})
assert not missing, missing
write("datasets.csv",
      ["table", "name", "chain", "signature_scheme", "labels", "size", "signature_fields", "temporal", "phase",
       "relevance_1to5", "source_bibkeys", "source_paper_doi_or_url", "dataset_url", "access", "preprint_or_workshop_only",
       "license", "last_checked"], rows)
n_appendix = sum(r[0] == "Appendix A" for r in rows)

# ------------------------------------------------------------------ selected-studies.csv
master = list(csv.DictReader(open(HERE / "master-studies-selected-v7.csv", encoding="utf-8")))
tp = {r["sid"]: r for r in csv.DictReader(open(HERE / "trainability-performance-v7.csv", encoding="utf-8"))}
qa = {r["rid"]: r for r in csv.DictReader(open(HERE / "qa-v7.csv", encoding="utf-8"))}
sid2key = json.load(open(V7 / "slr-paper" / "sid2key.json", encoding="utf-8"))
sel = sorted([r for r in master if r["pk_decision"] == "select"], key=lambda r: int(r["rid"][1:]))
assert len(sel) == 52
RQ1_LEDGER = {"R011", "R050", "R051"}


def rq(r):
    if r["domain"] == "crypto" or r["rid"] in RQ1_LEDGER:
        return "RQ1"
    return "RQ2" if r["domain"] == "ledger" else "RQ3"


DOMAIN = {"crypto": "cryptography", "ledger": "ledger", "finance": "financial fraud", "cyber": "IT intrusion"}
srows = []
for r in sel:
    t = tp.get(r["sid"], {})
    q = qa.get(r["rid"], {})
    hw = t.get("hardware", "")
    srows.append([r["rid"], sid2key[r["sid"]], r["authors"], r["year"], r["title"], r["venue"], r["doi"],
                  DOMAIN[r["domain"]], rq(r), t.get("study_type", ""), t.get("outcome_vs_classical", ""),
                  t.get("matched", ""), t.get("trainability", ""), hw, t.get("qubits", ""),
                  q.get("QA1", ""), q.get("QA2", ""), q.get("QA3", ""), q.get("QA4", ""), q.get("QA5", ""),
                  q.get("total", ""), r["integrity_flag"], r["integrity_note"]])
assert [s[8] for s in srows].count("RQ1") == 21 and [s[8] for s in srows].count("RQ2") == 6
write("selected-studies.csv",
      ["id", "bibkey", "authors", "year", "title", "venue", "doi", "domain", "rq", "study_type", "outcome_vs_classical",
       "matching_level", "trainability_evidence", "hardware", "qubits", "QA1", "QA2", "QA3", "QA4", "QA5", "QA_total",
       "integrity_flag", "integrity_note"], srows)

# ------------------------------------------------------------------ screening-decisions.csv
st3 = [r for r in master if r["pk_decision"] in ("select", "exclude")]
assert len(st3) == 253
write("screening-decisions.csv",
      ["record_id", "study_id", "year", "title", "authors", "venue", "doi", "decision", "exclusion_code"],
      [[r["sid"], r["rid"] if r["pk_decision"] == "select" else "", r["year"], r["title"], r["authors"], r["venue"],
        r["doi"], "include" if r["pk_decision"] == "select" else "exclude", r["pk_code"]]
       for r in sorted(st3, key=lambda r: int(r["sid"][1:]))])

# ------------------------------------------------------------------ search-strings.csv
def md_tables(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    tabs, cur = [], None
    for ln in lines:
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if cur is None:
                cur = [cells]
            elif not re.match(r"^[-: ]+$", "".join(cells)):
                cur.append(cells)
        else:
            if cur:
                tabs.append(cur)
            cur = None
    if cur:
        tabs.append(cur)
    return tabs


def clean_str(s):
    return s.strip().strip("`").replace("\\|", "|").strip()


SRC_DATE = "2026-10-01"
qrows = []
STRAND = {"rq1-threat": "RQ1", "rq2-qml-anomaly": "RQ2", "rq3-qgnn-trainability": "RQ3", "like-for-like": "LfL"}
for folder, strand in STRAND.items():
    for tab in md_tables(SLR1 / folder / "search-log.md"):
        h = [c.lower() for c in tab[0]]
        if not any("hits" in c for c in h):
            continue
        hi = next(i for i, c in enumerate(h) if "hits" in c)
        si = next((i for i, c in enumerate(h) if "string" in c), None)
        if si is None:
            continue
        for row in tab[1:]:
            if len(row) <= max(hi, si) or BAD.search(" ".join(row)):
                continue
            qid = row[0] if si != 0 else ""
            if qid.startswith("**") or "total" in qid.lower():
                continue
            src = "OpenAlex (title and abstract)"
            if "source" in h:
                src = row[h.index("source")]
            elif strand == "RQ1" and si == 0:
                src = "OpenAlex (relevance search)"
            date = row[h.index("date run")] if "date run" in h else SRC_DATE
            hits = row[hi]
            if "crossref" in src.lower():
                hits = "relevance-ranked"
            qrows.append([strand, re.sub(r"\*", "", qid), clean_str(row[si]), src, date, hits.replace(",", "")])
    if strand == "RQ3":
        for m in re.finditer(r'^- "([^"]+)" →', open(SLR1 / folder / "search-log.md", encoding="utf-8").read(), re.M):
            qrows.append([strand, "CR", m.group(1), "Crossref (relevance-ranked, top 10 screened)", SRC_DATE, "relevance-ranked"])
write("search-strings.csv", ["strand", "query_id", "string", "source", "date", "hits"], qrows)

# ------------------------------------------------------------------ coding tables
lfl = list(csv.DictReader(open(HERE / "like-for-like-v7.csv", encoding="utf-8")))
write("like-for-like.csv", ["pair", "id", "bibkey", "winner", "matched", "integrity_flag"],
      [[r["pair"], r["rid"], r["bibkey"], r["winner"], "yes" if r["matched"] == "1" else "no", r["integrity_flag"]] for r in lfl])
win = list(csv.DictReader(open(HERE / "within-study-comparisons-v7.csv", encoding="utf-8")))
write("within-study-comparisons.csv",
      ["id", "bibkey", "group", "dataset", "quantum_model", "classical_models", "reported_result", "setting", "winner", "integrity_flag"],
      [[r["rid"], r["bibkey"], r["group"], r["dataset"], r["quantum_model"], r["classical_models"], r["reported_result"],
        r["setting"], r["winner"], r["integrity_flag"]] for r in win])
qarows = sorted(qa.values(), key=lambda r: int(r["rid"][1:]))
write("qa-scores.csv",
      ["id", "bibkey", "domain", "matching_level", "outcome", "integrity_flag", "QA1", "QA2", "QA3", "QA4", "QA5", "total"],
      [[r["rid"], r["bibkey"], DOMAIN[r["domain"]] if r["domain"] in DOMAIN else r["domain"], r["matched"], r["outcome"],
        r["integrity_flag"], r["QA1"], r["QA2"], r["QA3"], r["QA4"], r["QA5"], r["total"]] for r in qarows])

# ------------------------------------------------------------------ references.bib
keys = set(sid2key[r["sid"]] for r in sel)
texfiles = [V7 / "slr-paper" / "main.tex", V7.parent / "slr-v6" / "slr-paper" / "main.tex",
            V7 / "datasets" / "dataset-table-compact.tex", V7 / "datasets" / "appendix-datasets-longtable.tex"]
for p in texfiles:
    if p.exists():
        txt = open(p, encoding="utf-8").read()
        txt = "\n".join(l for l in txt.split("\n") if not l.lstrip().startswith("%"))
        for g in re.findall(r"\\cite[A-Za-z]*\{([^}]*)\}", txt):
            keys.update(k.strip() for k in g.split(",") if k.strip())
outb, missing_keys = [], []
for k in sorted(keys):
    e = allbib.get(k)
    if not e:
        missing_keys.append(k)
        continue
    e = re.sub(r"\n\s*(note|annote|file|abstract|keywords|comment)\s*=\s*\{(?:[^{}]|\{[^{}]*\})*\},?", "", e, flags=re.I)
    e = re.sub(r",?\s*(note|annote)\s*=\s*\{(?:[^{}]|\{[^{}]*\})*\}", "", e, flags=re.I)
    outb.append(e)
open(OUT / "references.bib", "w", encoding="utf-8").write("\n\n".join(outb) + "\n")

# ------------------------------------------------------------------ final scan
hits = []
for p in OUT.iterdir():
    if p.is_file():
        for i, ln in enumerate(open(p, encoding="utf-8"), 1):
            if BAD.search(ln) and p.name != "README.md":
                hits.append(f"{p.name}:{i}: {ln.strip()[:120]}")
print(json.dumps({"appendix_rows": n_appendix, "datasets_rows": len(rows), "selected": len(srows),
                  "screening": len(st3), "queries": len(qrows), "bib_entries": len(outb),
                  "missing_bib": missing_keys, "bad_hits": hits[:20]}, indent=1))
