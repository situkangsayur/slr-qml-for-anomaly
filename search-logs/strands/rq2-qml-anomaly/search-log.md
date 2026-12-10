# RQ2 search log: QML for anomaly / fraud / intrusion detection vs. classical baselines (blockchain focus)

- Strand: RQ2 (agent run, 2026-10-01/02). Time window: 2021-01-01 to 2026-09-30.
- Brief followed: `search-log/00-brief-agen.md`.
- Mid-run update from the coordinator (applied): (1) download every legally open PDF, including strong "maybe"
  candidates; (2) add a `category` column (quantum / ml / blockchain); (3) prioritise 2025–2026 papers and add an
  `importance` column (1–5) plus a `top30` flag; (4) search hard for 2025–2026 peer-reviewed Ethereum
  anomaly/phishing/fraud papers (QML and classical); list arXiv-only ones as E2.

## Source availability (tested 2026-10-01)

| Source | Status | Notes |
|---|---|---|
| OpenAlex API (`api.openalex.org/works`) | **used, primary** | Boolean search in `title_and_abstract.search` filter. Queries with >5 boolean operators are throttled to 1 req/s, so retry/back-off was needed. |
| Crossref API (`api.crossref.org/works`) | **used** | Relevance-ranked `query.bibliographic`, top 40 per query screened; used to verify every DOI. |
| Unpaywall API | used | Only for finding legal OA PDF locations. |
| Semantic Scholar API (`/paper/batch`) | used once | OA-PDF and arXiv-ID lookup only. The search endpoint returned HTTP 429. |
| arXiv API (`export.arxiv.org`) | used for **green-OA copies only** | Title match ≥0.9 against an already-published paper. It is never used as a source of studies. |
| IEEE Xplore web search / API | **blocked** | HTTP 418 (web), 403 (API, no key). IEEE records were reached through OpenAlex/Crossref instead. |
| ACM DL search | **blocked** | HTTP 403. |
| Scopus | not available | No API key. |
| SCImago SJR | **blocked** | HTTP 403. Quartiles in `candidates.csv` come from prior knowledge of SJR rankings and are marked "approx." where uncertain. **Re-check before the paper is submitted.** |
| Publisher PDF endpoints | partly blocked | Springer (`link.springer.com/content/pdf`): "Client Challenge" page. MDPI `www.mdpi.com/.../pdf`: 403, but the `mdpi-res.com` CDN works. ScienceDirect and ieeexplore stamp pages: bot-blocked. Nature/SciRep, IOP, World Scientific and SCITEPRESS work. |

## Queries

Common blocks:
- K = ("quantum machine learning" OR "quantum kernel" OR "QSVM" OR "quantum support vector" OR "variational quantum classifier" OR "VQC" OR "quantum neural network" OR "QNN" OR "quantum autoencoder" OR "hybrid quantum-classical" OR "quantum convolutional")
- A = ("anomaly detection" OR "fraud detection" OR "intrusion detection" OR "illicit" OR "money laundering" OR "phishing" OR "outlier")
- C = ("blockchain" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency" OR "smart contract" OR "DeFi")
- F = ("financial" OR "credit card" OR "transaction" OR "banking")
- ML = ("machine learning" OR "random forest" OR "XGBoost" OR "deep learning")

OpenAlex filter used for every query unless noted:
`filter=title_and_abstract.search:<STRING>,from_publication_date:2021-01-01,to_publication_date:2026-09-30,type:article|proceedings-article|review|book-chapter`

| ID | Source | Exact string (OpenAlex syntax) | Date run | Hits | Screened |
|---|---|---|---|---|---|
| S1 | OpenAlex | `K AND A AND C` | 2026-10-01 | 28 | 28 |
| S2 | OpenAlex | `K AND A AND F NOT C` | 2026-10-01 | 89 | 89 |
| S3 | OpenAlex | `K AND A` | 2026-10-01 | 389 | 389 (titles); quality-publisher subset ~150 in detail |
| S4 | OpenAlex | `C AND A AND ML`, sorted by `cited_by_count:desc` | 2026-10-01 | 2,208 | top 400 by citations. Most hits use blockchain only as storage or as a federated-learning substrate (E4). |
| S1b | OpenAlex title+abstract | `quantum AND (Ethereum OR Bitcoin OR cryptocurrency OR blockchain) AND (fraud OR illicit OR phishing OR anomaly OR "money laundering")` | 2026-10-01 | 725 | 600 (title filter on QML terms) |
| S1b-ft | OpenAlex `default.search` (incl. full text) | same as S1b | 2026-10-01 | 16,502 | 600 (title filter) |
| S1c | OpenAlex title+abstract / default | `quantum AND Elliptic AND (Bitcoin OR illicit OR "money laundering")` | 2026-10-01 | 67 / 1,754 | 67 / 600 |
| S1d | OpenAlex title+abstract / default | `("quantum kernel" OR "quantum neural" OR "variational quantum" OR "quantum support vector") AND (Ethereum OR Bitcoin OR cryptocurrency OR blockchain)` | 2026-10-01 | 71 / 1,208 | 71 / 600 |
| E1 | OpenAlex, 2025-01-01..2026-09-30 | `(Ethereum) AND ("anomaly detection" OR "fraud detection" OR "phishing detection" OR "Ponzi" OR "illicit" OR "money laundering" OR "scam")` | 2026-10-02 | 269 | 269 |
| E2 | OpenAlex, 2025-01-01..2026-09-30 | `(Bitcoin OR cryptocurrency) AND ("anomaly detection" OR "illicit" OR "money laundering") AND ("graph neural network" OR GNN)` | 2026-10-02 | 41 | 41 |
| CR1 | Crossref | `quantum machine learning bitcoin illicit transaction` | 2026-10-01 | 1,937,240 (relevance-ranked) | top 40 |
| CR2 | Crossref | `quantum machine learning ethereum fraud detection` | 2026-10-01 | 2,523,783 | top 40 |
| CR3 | Crossref | `quantum neural network cryptocurrency fraud` | 2026-10-01 | 1,094,583 | top 40 |
| CR4 | Crossref | `quantum support vector machine blockchain anomaly detection` | 2026-10-01 | 1,815,616 | top 40 |
| CR5 | Crossref | `variational quantum classifier anti-money laundering` | 2026-10-01 | 540,967 | top 40 |
| CR6 | Crossref | `quantum graph neural network bitcoin elliptic` | 2026-10-01 | 1,156,282 | top 40 |
| CR7 | Crossref | `quantum kernel fraud detection` | 2026-10-01 | 961,412 | top 40 |
| CR8 | Crossref | `hybrid quantum classical ethereum phishing` | 2026-10-01 | 617,151 | top 40 |
| CR9 | Crossref | `quantum federated neural network financial fraud detection` | 2026-10-01 | 2,009,112 | top 40 |
| CR10 | Crossref | `quantum machine learning smart contract vulnerability` | 2026-10-01 | 2,280,299 | top 40 |
| X1 | OpenAlex `search=` (lookup) | `Guddanti quantum`, `FD4QC`, `quantum variational rewinding`, `Detecting Phishing in Ethereum Networks using Quantum Machine Learning`, `quantum machine learning Elliptic bitcoin anti-money laundering` | 2026-10-01 | 8 each | targeted lookups |

Crossref hit counts are total relevance-matched records. Crossref does no Boolean matching, so only the ranked top 40 counts.

## Screening flow (title/abstract to full-text where available)

- Records retrieved (deduplicated across S1–S4, S1b–d, E1–E2, CR1–10): about 2,900 unique OpenAlex IDs plus Crossref top-40 lists.
- After title screening against venue quality (IEEE / ACM / Elsevier / Springer / Nature / Wiley / IOP / MDPI-Q1/Q2 / World Scientific / SCITEPRESS) and topic: **110 candidates** in `candidates.csv`.
- **Included: 91** (55 quantum, 34 blockchain-classical, 2 ml-classical reviews).
- **Excluded: 19** (E2 arXiv-only ×5; E3 venue below Q2/unindexed ×5; E4 off-topic ×7; E5 conceptual chapter ×2).
- The QML-included set (55) is larger than the 25–50 target because the coordinator asked for broader 2025–2026 coverage. The 34 classical blockchain studies are deliberately limited to Q1/Q2 venues, and most are 2025–2026 Ethereum papers.
- Several hundred low-quality or non-indexed QML-fraud items from S2 (Zenodo, GSC Online, IJSRA, IJFMR, IRJMETS, etc.) were dropped at title stage as E3. They are not listed one by one.

## Downloads

- 44 PDFs saved, all validated with `file` and `pdfinfo`. 38 are included studies. 6 are excluded but downloaded on request as notable or "strong maybe" items: 5 E2 arXiv-only studies, plus Innan et al. 2023 in IJQI (E3, approx. Q3 venue, highly cited).
- Some files are the **arXiv green-OA copy of a published paper**. The `oa_pdf` column marks these: e.g., Inspection-L, Pocher 2023, ScamSweeper, CircuitHunt, Corli 2025 review, Frehner 2025 QAE, Das 2025 QFDNN, and Innan 2024 QGNN via Unpaywall.
- 53 included studies were not downloaded. Their BibTeX is in `not-downloaded.bib`. Many are gold OA (IEEE Access, BCRA/KeAi, Springer QMI, EPJ) but sit behind publisher bot protection. A human with a browser can get them in seconds.

## Notable arXiv-only items (E2, logged, not counted as included)

- Guddanti, Ray, Kumavat, Prabhakar (2026), *Detecting Phishing in Ethereum Networks using Quantum Machine Learning*, arXiv:2607.12828. This is the extended version of Ray et al. QCE 2023 and uses IBM Heron hardware. It is very likely the "2026 Ethereum QML paper" the user remembers. No peer-reviewed version found as of 2026-10-02.
- Ray et al. (2022), *Classical ensemble of Quantum-classical ML algorithms for Phishing detection in Ethereum transaction networks*, arXiv:2211.00004.
- Cardaioli et al. (2025), *FD4QC*, arXiv:2507.19402.
- Chaves et al. (2026), *Mixture-of-Experts ... Hybrid-Quantum Models in Credit Card Fraud Detection*, arXiv:2603.06473.
- Kölle et al. (2024), *Efficient Quantum One-Class SVMs ...*, arXiv:2407.20753. A published version may exist; check.

The peer-reviewed 2026 Ethereum anomaly papers found are all classical: EPSD-HOT (IEEE TIFS 2026), Tracing Your Account (IEEE TIFS 2026), CMD-EPD (ACM TOPS 2026), dynamic GNN with anonymous walks (Pattern Recognition 2026), HyperSeq-LLM / LETAGNN / multi-view contrastive (ESWA 2026), TRACE (DSS 2026), tree ensembles (BCRA 2026), and the Ethereum ML review (BCRA 2026). No peer-reviewed 2026 QML-on-Ethereum anomaly paper was found.
