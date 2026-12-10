# RQ3 search log: QGNN, geometric QML, trainability, and the classical GNN comparator

Run date: 2026-10-01/02 (Asia/Jakarta). Window: 2021-01-01 to 2026-09-30. Agent: RQ3 strand.

## Sources and access status
| Source | Status | Notes |
|---|---|---|
| OpenAlex API (`/works`, `filter=title_and_abstract.search:<boolean>`) | used (primary) | Boolean OR/AND and quoted phrases are supported. Filters: `from_publication_date:2021-01-01,to_publication_date:2026-09-30,type:article\|proceedings-article\|review`. The type filter removes OpenAlex `preprint` records, so arXiv-only items do not appear. |
| Crossref API (`query.bibliographic`, `filter=from-pub-date:2021-01-01,until-pub-date:2026-09-30`) | used (supplementary + verification) | Relevance-ranked; Crossref reports total-results in the millions because ranking is fuzzy, so only the top 10 per query were screened. Every included record was verified via `api.crossref.org/works/{doi}`. |
| IEEE Xplore | blocked | The REST search endpoint returned HTTP 418 to scripted access. IEEE venues were covered through OpenAlex/Crossref (the IEEE journals and conferences listed in candidates.csv). |
| ACM DL | partially blocked | Cloudflare blocks scripted search and PDF access. ACM records (WWW, KDD, CCS, ACSAC, MM) were found through OpenAlex/Crossref. |
| Scopus | not available | No API key. Venue indexing was inferred from the publisher (IEEE/ACM/Elsevier/Springer/APS/Nature/IOP/MDPI). |
| Semantic Scholar batch API | metadata only | Used only to find an arXiv ID or OA PDF link for published papers. It was not used as a source of studies. |
| Web search | spot checks | Used to confirm the details of individual papers (FGCS 2026 QGNN botnet, QMI QVGAE) and to look for any QGNN-on-blockchain paper. |
| Unpaywall API | download links | Used for `oa_locations.url_for_pdf`. |

## Query strings (OpenAlex `title_and_abstract.search`)
| ID | Exact Boolean string | Hits (OpenAlex) | Screening outcome |
|---|---|---|---|
| S1 = G | ("quantum graph neural network" OR "QGNN" OR "quantum graph" OR "graph quantum neural" OR "quantum message passing") | 409 | Most hits were mathematical "quantum graphs" (spectral theory, photonics). A title filter (neural/learning/convolution/classification/detection/equivariant/attention/embedding) left about 85, and venue/topic screening left 24 QGNN studies. |
| S2 = Q AND E | ("quantum neural network" OR "variational quantum" OR "parameterized quantum circuit") AND ("equivariant" OR "geometric quantum machine learning" OR "permutation" OR "symmetry") | 248 | Most hits were VQE chemistry/physics symmetry papers (E4). 6 GQML/equivariant QNN papers included. |
| S3 = Q AND T | ("quantum neural network" OR "variational quantum" OR "parameterized quantum circuit") AND ("barren plateau" OR "trainability" OR "vanishing gradient") | 889 | The top 150 by citations were screened, plus targeted checks of known works. 14 included (theory papers relevant to QML/QGNN trainability). |
| S4 = N AND C AND A | ("graph neural network" OR "GNN" OR "graph convolutional" OR "graph attention" OR "GraphSAGE") AND ("blockchain" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency") AND ("anomaly" OR "fraud" OR "illicit" OR "phishing" OR "money laundering") | 227 | Kept only Q1 journals and top venues (TIFS, TDSC, TSC, TNSE, TCSS, IPM, ESWA, KBS, PR, Inf. Fusion, WWW, KDD, CCS, NDSS, ACSAC, MM), with priority on 2025–2026. 31 included in the blockchain category. |
| S5 (scope extension requested by supervisor) | ("quantum walk" OR "quantum kernel" OR "graph kernel" OR "QAOA" OR "quantum reservoir" OR "quantum annealing" OR "QUBO" OR "quantum-inspired" OR "tensor network" OR "quantum graph kernel") AND ("graph" OR "network") AND ("anomaly" OR "fraud" OR "community detection" OR "classification" OR "blockchain") | 683 | Titles had to contain quantum/QUBO/tensor AND graph/network/walk/kernel. Image/medical hits were removed. 13 included as `other-quantum-graph`. |
| S6 = G AND C | (G) AND ("blockchain" OR "Ethereum" OR "Bitcoin" OR "cryptocurrency") | 2 | Both off-topic: blockchain used only as provenance or storage (QuantumTrust-FedChain is kept as a QGNN-for-IIoT study, not a blockchain-data study). |
| S7 | ("quantum") AND N AND C | 23 | No QGNN on ledger data. Mostly post-quantum crypto or IoT frameworks (E4). |
| S8 | ("quantum") AND C AND A | 364 | Post-quantum, QKD and "quantum blockchain" items excluded (E4). Relevant hit: QCE 2023 Ethereum phishing QML. |
| S9 | ("quantum") AND ("Elliptic" OR "Ethereum" OR "bitcoin" OR "cryptocurrency") AND ("graph" OR "transaction network") AND ("illicit" OR "phishing" OR "fraud" OR "anomaly" OR "money laundering") (no type filter) | 29 | Found QCE 2023 (included) and BCCA 2025 "quantum-ready" ensemble GNN (included, classical). The arXiv/SSRN/Zenodo-only items are logged as E2 in candidates.csv. |

## Crossref supplementary queries (top 10 screened each, 2021-01-01 to 2026-09-30)
- "quantum graph neural network blockchain fraud" → BCCA 2025 (already found); the rest were classical or preprints.
- "quantum graph neural network bitcoin" → no QGNN-on-Bitcoin paper.
- "quantum graph neural network ethereum" → no QGNN-on-Ethereum paper.
- "hybrid quantum graph neural network anti-money laundering" → only classical GNN papers and preprints.
- "variational quantum circuit Elliptic bitcoin dataset" → nothing relevant.
- "quantum machine learning ethereum phishing" → QCE 2023 (Ray et al.) and NDSS 2026 "Phishing in Wonderland" (classical, included).

## Targeted verification of known works (OpenAlex title search, then Crossref)
All of these were found and included: Schatzki 2024 npj QI; Larocca 2022 PRX Quantum; Nguyen 2024 PRX Quantum; Ragone 2024 Nat Commun; Cerezo 2025 Nat Commun; Larocca 2025 Nat Rev Phys; Tüysüz 2021 QMI; GADBench (Tang et al., NeurIPS 2023 D&B, DOI 10.52202/075280-1289). Weber et al. 2019 Elliptic is noted only (E1). Verdon et al. 2019 QGNN and Ai et al. 2022 ego-graph QGNN are arXiv-only (E2).

## Downloads
- 56 PDFs were saved (55 included studies plus 1 excluded). Each was checked with `file` and its first-page title matched against the Crossref title.
- Where the publisher PDF was blocked for scripts (Springer, ACM, MDPI main site), the legal OA copy of the same published paper was taken from arXiv, an institutional repository (Lancaster eprints, White Rose, CERN), Zenodo (author upload), or mdpi-res.com. The `oa_pdf` column records the exact source. arXiv was used only as a download host for the full text of peer-reviewed papers, never as a source of studies.
- 38 included studies have no retrievable OA PDF. They are listed in `not-downloaded.bib`. Five ACM papers there are gold OA but Cloudflare blocks scripted download: CATALOG WWW'25, TokenScout CCS'24, TGC and FraudLens ACSAC'23, SIEGE MM'23. Download them manually from dl.acm.org.

## Caveats
- The `quartile_or_rank` values were assigned from SJR/CORE knowledge and have not been looked up one by one on scimagojr.com. Check them before publication, especially Axioms, Entropy, Future Internet, IEEE TAI and Applied Intelligence (Q1/Q2 borderline). QCE, BCCA and CCC are IEEE proceedings and Scopus-indexed but have no CORE rank.
- For LETAGNN (ESWA), Crossref gives the issue year as 2027; it was published online in 2026 and is recorded as 2026.
