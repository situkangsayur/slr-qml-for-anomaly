# RQ1 search log: quantum and heuristic threats to blockchain signing, and attack traces in ledger data

- Strand: RQ1 (threat model). Searches run 2026-10-01 to 2026-10-02 by an SLR search agent (Claude) for Hendri Karisma.
- Time window: 2021-01-01 to 2026-09-30. Language: English.
- Brief followed: `docs/slr/search-log/00-brief-agen.md`.

## 1. Source availability (tested 2026-10-01)

| Source | Status | Use |
|---|---|---|
| OpenAlex API (`api.openalex.org`) | reachable (HTTP 200) | **Primary database.** Boolean search on title+abstract (`filter=title_and_abstract.search:`) |
| Crossref API (`api.crossref.org`) | reachable | Known-item lookup, DOI verification, BibTeX (DOI content negotiation). Its `query.bibliographic` is relevance-ranked OR matching and has no Boolean operators, so its hit counts are not meaningful (see 2.3) |
| IEEE Xplore web search | **BLOCKED** (HTTP 418 on search, 502 on PDF/stamp) | IEEE records reached through OpenAlex/Crossref instead |
| ACM Digital Library | **BLOCKED** (HTTP 403 on search and PDF) | ACM records reached through OpenAlex/Crossref |
| Semantic Scholar API | rate-limited (HTTP 429) | not used |
| SCImago SJR (`scimagojr.com`) | **BLOCKED** (HTTP 403) | Quartiles in `candidates.csv` come from prior knowledge of SJR 2023/2024 rankings and are **not live-checked**. Items marked `unverified` need a manual SJR check |
| MDPI PDF endpoints | blocked for scripts (HTTP 403) | MDPI PDFs need a manual download (listed in `not-downloaded.bib`) |
| Springer `link.springer.com/content/pdf` | bot-challenge page (HTML) | Springer OA PDFs need a manual download |
| arXiv export API | reachable at first, then rate-limited (HTTP 429) | **Never used as a source of records.** Used only to fetch legal author copies of papers already **published** in a journal or proceedings |
| NeurIPS proceedings (`proceedings.neurips.cc`) | reachable | publisher OA PDFs (SALSA, SALSA VERDE) |
| Unpaywall API | reachable | OA PDF locations |

## 2. Queries

Block definitions:
- Q = ("quantum" OR "Shor" OR "quantum attack" OR "quantum computing" OR "post-quantum")
- C = ("blockchain" OR "distributed ledger" OR "Hyperledger" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency")
- S = ("ECDSA" OR "digital signature" OR "elliptic curve" OR "key recovery" OR "signature scheme")
- A = ("anomaly detection" OR "attack detection" OR "intrusion detection" OR "forensic" OR "misbehavior")
- L = ("LWE" OR "learning with errors" OR "lattice" OR "SVP"); M = ("machine learning" OR "transformer" OR "neural" OR "variational quantum" OR "QAOA")

### 2.1 OpenAlex Boolean searches (run 2026-10-01)

Request template:
`https://api.openalex.org/works?filter=title_and_abstract.search:<STRING>,from_publication_date:2021-01-01,to_publication_date:2026-09-30,type:article|proceedings-article|review&per_page=200&cursor=*`

| ID | Exact string sent (title_and_abstract.search) | Hits |
|---|---|---|
| S1 = Q AND C AND S | `("quantum" OR "Shor" OR "quantum attack" OR "quantum computing" OR "post-quantum") AND ("blockchain" OR "distributed ledger" OR "Hyperledger" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency") AND ("ECDSA" OR "digital signature" OR "elliptic curve" OR "key recovery" OR "signature scheme")` | 370 |
| S2 = S AND C AND A | `("ECDSA" OR "digital signature" OR "elliptic curve" OR "key recovery" OR "signature scheme") AND ("blockchain" OR "distributed ledger" OR "Hyperledger" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency") AND ("anomaly detection" OR "attack detection" OR "intrusion detection" OR "forensic" OR "misbehavior")` | 112 |
| S2b (signature-attack variant of S2) | `("ECDSA" OR "signature") AND ("blockchain" OR "distributed ledger" OR "Hyperledger" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency") AND ("nonce reuse" OR "nonce" OR "key compromise" OR "malleability" OR "fake transaction" OR "weak key")` | 40 |
| S3 = L AND M AND X | `("LWE" OR "learning with errors" OR "lattice" OR "SVP") AND ("machine learning" OR "transformer" OR "neural" OR "variational quantum" OR "QAOA") AND ("attack" OR "cryptanalysis" OR "secret recovery")` | 124 |
| S4 | `("quantum resource estimate" OR "elliptic curve discrete logarithm") AND ("Shor" OR "quantum")` | 53 |
| S5 (Fabric-specific) | `("Hyperledger Fabric") AND ("ECDSA" OR "Idemix" OR "signature" OR "endorsement" OR "MSP") AND ("attack" OR "vulnerability" OR "quantum" OR "post-quantum")` | 72 |
| **Total / unique after de-duplication by OpenAlex ID** | | 771 / **713** |

Notes:
- S3 is noisy: "lattice" also matches materials science and "vortex lattice method", and "attack" matches "angle of attack". These were excluded as E4.
- S1 is dominated by proposals of post-quantum signature schemes for IoT/health blockchains, which are E4 under the brief ("quantum" = post-quantum crypto only) unless they analyse the threat to an existing ledger signature.

### 2.2 OpenAlex supplementary relevance searches (`search=`, top 25 screened each, 2026-10-01)

These cover known sub-themes that the Boolean strings miss because of abstract wording.

| String | Hits |
|---|---|
| `machine learning attack learning with errors secret recovery transformer` | 1455 |
| `SALSA transformer LWE` | 34 |
| `ECDSA nonce reuse bitcoin ethereum private key` | 165 |
| `lattice attack ECDSA biased nonce blockchain` | 63 |
| `quantum attack bitcoin private key public key exposure` | 783 |
| `Shor algorithm elliptic curve quantum resource estimate` | 1093 |

### 2.3 Crossref known-item lookups (`query.bibliographic`, `filter=from-pub-date:2021-01-01`, 2026-10-01)

These found the **published** (non-arXiv) versions of key works. Crossref ranks by relevance, so its totals (100k to 3M) are meaningless. Only the top 6 were screened.
- SALSA (NeurIPS 2022), SALSA VERDE (NeurIPS 2023), SalsaPicante (ACM CCS 2023), Benchmarking Attacks on LWE (IEEE S&P 2025), Salsa Fresca (no published version found, so excluded as E2)
- Webber et al. 2022 (AVS Quantum Science), PQFabric (IEEE ICBC 2021)
- ECDSA lattice/nonce leakage attacks (TCHES 2022/2023, ASIACRYPT 2024, SAC 2024, ACISP 2025, Entropy 2022)
- ECDSA nonce reuse on ledgers: "Chain Reactions" (IEEE ICBC 2026), "Nonce distribution in Bitcoin" (APNOMS 2025)
- Hyperledger Fabric PQ migration (IEEE Access 2026, IEEE ICBC 2025, IEEE Access 2024), Idemix and Fabric attack detection
- Variational/annealing SVP solvers (Quantum 2023, IEEE TQE 2024/2025, PRA 2026, IEEE Access 2026)
- Binary-curve Shor cryptanalysis (TCHES 2025, QIP 2023/2024, IEEE Access 2023/2025)
- Key leakage and heists on Ethereum (WWW Companion 2024, IEEE TIFS 2024), BUFF security of ECDSA key recovery (DCC 2026)

Crossref totals for keyword versions of S1–S4 (`type:journal-article`, 2021-01-01 to 2026-09-30), recorded only to show they cannot be used: S1 674,817; S2 1,019,298; S3 1,235,382; S4 353,884.

## 3. Screening

1. **Title/venue screen** of 713 OpenAlex records:
   - no venue / repository (Zenodo, figshare, SSRN, preprint servers): E2
   - publisher outside the Q1/Q2 set (IEEE, ACM, Elsevier, Springer/Nature, Wiley, T&F, IET, APS, OUP, IACR, MDPI/Frontiers/PLoS at journal level): E3
   - off-topic: E4
2. **Abstract screen** of the remaining candidates plus the supplementary and known-item records. Decisions:
   - `include`: primary or secondary study on RQ1
   - `maybe`: strong candidate, downloaded per the user's 2026-10-01 instruction ("download every paper ... also strong maybe candidates")
   - `exclude`
3. Inclusion criteria:
   - (a) analyses or executes an attack on a signing primitive used by ledgers (ECDSA secp256k1/P-256, EdDSA, Fabric ECDSA/Idemix), or
   - (b) heuristic/ML/variational attacks on LWE/lattice hardness, or
   - (c) quantum resource estimates or timelines for ECDLP, or
   - (d) on-ledger traces or detection of signature/key compromise, or
   - (e) Hyperledger Fabric signing migration or threat analysis.
4. Every include/maybe DOI was resolved via DOI content negotiation (Crossref BibTeX). `verified=yes` means the DOI resolved and the metadata matches.

## 4. Downloads

Rule: only legal OA copies, from:
- the publisher (Nature/Sci Rep, AVS, Quantum, TCHES, IACR CiC, NeurIPS, Frontiers)
- the OpenAlex `best_oa_location` / Unpaywall
- institutional repositories (for example KCL Pure)
- arXiv **author versions of papers that are published in a peer-reviewed venue** (the provenance is recorded in `candidates.csv`, column `oa_pdf`)

Every file was checked with `file` (must be a PDF), and HTML error pages were deleted. Papers that could not be fetched are in `not-downloaded.bib`. Most of these are IEEE/ACM/MDPI/Springer pages blocked for scripts and can be fetched manually through the ITB proxy.

## 5. Added columns (user request 2026-10-01)
- `category`:
  - `quantum`: quantum attack, resource estimate, QML/VQA, or PQC-quantum-threat
  - `ml`: classical ML attack or detection, e.g. SALSA-family attacks on LWE
  - `blockchain`: ledger security without quantum, including classical ECDSA cryptanalysis (nonce/lattice attacks)
  - Files keep exact names so they can be moved to `Papers-download/{quantum,ml,blockchain}/`.
- `importance` (1–5): relevance to the dissertation's "defect" threat model. 5 means directly quantifies the break of ledger ECDSA, or shows signature/key compromise in real ledger data, or covers Fabric signing. Rows are sorted by decision, then importance, then newest year (2025–2026 first).
- `queries`: which search string(s) retrieved the record (`supplementary` = known-item/relevance search).
