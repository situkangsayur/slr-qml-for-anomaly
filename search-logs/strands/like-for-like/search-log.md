# Search log — like-for-like (matched-pair) strand

Strand: comparisons between a classical algorithm and its *direct* quantum counterpart
(SVM↔QSVM, NN↔QNN/VQC, CNN↔QCNN, AE↔QAE, DT↔QDT, RF↔QRF, boosting↔quantum boosting, kNN↔QkNN,
k-means↔q-k-means, PCA↔qPCA, GNN↔QGNN, LSTM↔QLSTM, GAN↔QGAN, OC-SVM/iForest↔quantum OC-SVM).
Runs: 2026-10-01/02 (agent session). Window 2021-01-01 – 2026-09-30.

## 1. Sources and access status

| Source | Status | Notes |
|---|---|---|
| OpenAlex API (`/works`, `filter=title_and_abstract.search:<boolean>`) | used (primary) | Boolean AND/OR/quoted phrases; filter `from_publication_date:2021-01-01,to_publication_date:2026-09-30,type:article\|proceedings-article\|book-chapter`. Retrieval capped at 400 records/query (svm, nn exceeded the cap; top-400 by relevance kept). One 429 rate-limit, rerun with back-off. |
| OpenAlex `search=` (title lookups) | used | Known-item checks (Thanasilp, Shaydulin & Wild, Slattery, Huang, Bowles, Krunic, Des-q, QBoost, etc.). |
| Crossref API (`/works/{doi}`, `query.bibliographic`) | used | Verification of every record (title, authors, venue, volume, pages); found the IEEE QCE 2025 precursor of Cirillo et al. |
| Unpaywall API | used | OA locations for downloads. |
| Semantic Scholar Graph API (batch) | partially | OA/arXiv IDs only (no preprints used as sources); rate-limited (HTTP 429) after first call. |
| arXiv export API | blocked | HTTP 429 / timeouts; arXiv abs pages fetched directly for the 4 E2 items. |
| IEEE Xplore web/PDF | blocked for scripted PDF download | `ielx7` / `stampPDF` return HTML login wrapper; IEEE Access/TQE PDFs not downloadable by script. |
| Springer (link.springer.com) | blocked | idp.springer.com cookie redirect / bot wall for both HTML and `content/pdf`. Abstracts obtained via web search snippets of the publisher page instead. |
| ScienceDirect | blocked | not attempted beyond OA links. |
| SCImago (scimagojr.com) | blocked (Cloudflare) | Quartiles taken from SJR 2024 as reported in web-search snippets of the SCImago page for uncertain journals (QMI Q1, J Comput Virol Hack Tech Q2, Computer Fraud & Security Q4, IJQI Q3); others from standing SJR knowledge — marked "(SJR)"; re-check before submission. |
| Web search (Claude WebSearch) | used | Known-item verification (Bowles et al. publication status; QBoost/CVQBoost; quantum decision trees; abstracts of paywalled Springer/Elsevier items). |

## 2. Query blocks (OpenAlex, title+abstract)

Domain block **D** = `("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)`.
Query = `(P_i) AND D` (except "bench").

| Block | Exact string sent | Hits (OpenAlex count) | Retrieved |
|---|---|---|---|
| svm | `(("support vector" OR SVM) AND (QSVM OR "quantum support vector" OR "quantum kernel")) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 437 | 400 |
| nn | `(("neural network" OR MLP OR "multilayer perceptron") AND ("quantum neural network" OR "variational quantum classifier")) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 651 | 400 |
| bench | `"quantum machine learning" AND (benchmark OR benchmarking) AND (classical OR "classical baseline")` | 269 | 269 |
| cnn | `(CNN AND ("quantum convolutional neural network" OR QCNN)) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 122 | 122 |
| knn | `(("k-nearest" OR kNN) AND ("quantum k-nearest" OR "quantum kNN" OR QkNN)) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 42 | 42 |
| ae | `(autoencoder AND ("quantum autoencoder" OR "hybrid quantum autoencoder" OR "quantum-classical autoencoder")) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 32 | 32 |
| gnn | `(("graph neural network" OR GNN) AND ("quantum graph neural network" OR QGNN)) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 32 | 32 |
| ocsvm | `(("one-class" OR "isolation forest") AND quantum) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 31 | 31 |
| gan | `(GAN AND ("quantum generative adversarial" OR QGAN)) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 29 | 29 |
| lstm | `(LSTM AND ("quantum LSTM" OR QLSTM OR "quantum long short-term memory")) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 25 | 25 |
| kmeans | `("k-means" AND "quantum k-means") AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 17 | 17 |
| rf | `("random forest" AND "quantum random forest") AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 9 | 9 |
| pca | `(PCA AND ("quantum principal component" OR qPCA)) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 8 | 8 |
| dt | `("decision tree" AND "quantum decision tree") AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 6 | 6 |
| boost | `((XGBoost OR "gradient boosting" OR AdaBoost) AND ("quantum boosting" OR QBoost OR "quantum XGBoost" OR "quantum annealing")) AND ("anomaly detection" OR fraud OR intrusion OR classification OR benchmark OR comparison OR comparative)` | 4 | 4 |

Union after DOI de-duplication: **1,240** records.

## 3. Screening pipeline

1. **Venue filter** (scripted): publisher in IEEE / ACM / Elsevier / Springer-Nature / APS / IOP / Wiley / MDPI / Quantum (Verein) / Optica / Taylor & Francis / Frontiers / OUP / AIP → removes Zenodo, Figshare, arXiv, predatory/unindexed outlets.
2. **Title filter** (scripted regex): fraud|intrusion|anomal|financ|cyber|malware|blockchain|credit|bank|DDoS|security|benchmark|compar|classical|concentration|kernel|outlier|transaction|IoT → **214** titles.
3. **Manual title/abstract screening** against the strand question (is there a *direct* classical counterpart?) → 50 shortlisted + 8 known-item additions (Thanasilp 2024, Shaydulin & Wild 2022, Slattery 2023, Huang 2021, Krunic 2022, Des-q 2025, Wang 2022 QA-SVM fraud, Innan 2023 IJQI).
4. **Second pass over the small pair blocks** (boost, dt, rf, pca, kmeans) after noticing that the title regex dropped genuine pairs → +5 (Chatterjee 2023 quantum boosting, DiAdamo 2022 quantum k-means, Lin 2024 qPCA, Tokgoz 2026 PCA/QPCA IDS, Kavitha 2025 QSVC/QRF IDS).
5. **E2 awareness list** (arXiv-only, not counted): Bowles et al. 2024 (2403.07059; no peer-reviewed version found), Kyriienko & Magnusson 2022 (2208.01203), Gillani et al. 2026 (2608.18155), Haider et al. 2025 (2509.23101). Bowles et al. checked explicitly: only arXiv v1/v2 (Mar 2024) found; cited as such by Schnabel & Roth 2025 (QMI).
6. Full-text check (pdftotext + targeted regex) of all downloaded PDFs for: classical counterpart, parameter parity, hyperparameter tuning, seeds/statistical tests, hardware.

Final: **68 records** in `candidates.csv` → **56 included**, 12 excluded (E4×4, E2×4, E3×2, E5×1, E7×1).

## 4. Downloads

- 40 PDFs downloaded (36 published or author/arXiv version of a published paper + 4 arXiv-only E2), all checked as `%PDF` (non-PDF responses deleted).
- Sources: publisher OA (Nature Commun., APS, IOP MLST, Quantum, Frontiers, Sci Rep, EPJ QT, QMI via OpenAlex OA link), arXiv author versions of published papers (Srikumar, Schuhmacher, Schreiber, Wang 2025, Frehner, Chatterjee, DiAdamo, Shaydulin, Slattery, Huang …), INSPIRE-HEP file (Huot 2024).
- 28 records not downloadable (mostly IEEE Access/TQE and Springer/Elsevier behind bot walls or paywalls) → `not-downloaded.bib`.

## 5. Known gaps / threats to validity

- OpenAlex `title_and_abstract.search` misses records with no abstract in OpenAlex (Springer 2025–26 items often lack abstracts) — compensated partly by known-item searches.
- svm and nn blocks truncated at 400/437 and 400/651.
- Coding of `matched`, `winner` for paywalled items is abstract-level and flagged in `key_result`.
- No peer-reviewed matched pair found for: XGBoost/gradient boosting ↔ quantum XGBoost; isolation forest ↔ quantum counterpart; QBoost (annealer) ↔ AdaBoost in 2021–2026 Q1/Q2 (CVQBoost vs XGBoost exists only as arXiv 2503.11273, not added).
