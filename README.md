# Data for "Quantum Machine Learning for Anomaly Detection on Blockchain Ledgers Before and After a Cryptographic Defect: A Systematic Literature Review"

Author: Hendri Karisma (Institut Teknologi Bandung).

This repository holds the data behind the review: the search strings and hit counts, the screening decisions for the 253 records that reached full-text assessment, the coding of the 52 selected studies, the quality scores, the comparison tables, and the survey of blockchain datasets. It contains no papers and no copies of third-party datasets.

## How the data were collected

- **Search.** Boolean strings were run on OpenAlex (title and abstract) on 1–2 October 2026, with the publication window 1 January 2021 to 30 September 2026. The strings combine keyword blocks with OR inside a block and AND between blocks, in four strands: RQ1 (attacks on ledger signatures), RQ2 (QML on ledger data), RQ3 (quantum graph models, trainability, fraud and intrusion detection), and LfL (like-for-like model pairs). Crossref was used for known-item searches and to verify every DOI; its relevance-ranked hit counts are not meaningful and are marked as such. arXiv was not used as a source of records.
- **Screening.** Stage 1 returned 9,246 Boolean hits (RQ1: 771, 713 unique; RQ2: 3,887; RQ3: 2,874; LfL: 1,714, 1,240 unique); stage 2 screened titles and venues and kept 992 unique records. Stage 3 applied the first criteria set (E1–E7: window, peer review, venue rank Q1/Q2, topic, technical content, language, duplicates) and kept 253 studies, including known-item searches and snowballing. Stage 4 applied the inclusion and exclusion criteria (IC1–IC4, EC1–EC6) and selected 52 primary studies.
- **Coding.** Each selected study was coded from its full text: domain, study type, trainability evidence, outcome against the classical baseline, matching level, hardware, and qubit count. Where a paper's text and its own numbers disagree, the numbers were coded. A difference below 0.01 on the headline metric (one point on a percentage scale) without a significance test is coded as a tie. A quantum-inspired model that runs only on classical hardware is not coded as a QML study.
- **Quality assessment.** The 24 empirical QML studies with a classical baseline were scored on five questions, each 1 (yes), 0.5 (partial), or 0 (no or not reported): QA1 same model family, features, and split; QA2 classical baseline tuned with a stated search; QA3 imbalance-aware metric (PR-AUC, MCC, or recall at fixed precision = 1; F1, balanced accuracy, or precision and recall = 0.5); QA4 gate noise modeled or real hardware used (finite-shot sampling only = 0.5); QA5 statistical test or confidence interval (multi-seed dispersion without a test = 0.5). The scores support a sensitivity analysis; they do not exclude or weight studies.
- **Integrity flag.** Fourteen selected studies are flagged because their reported results are not consistent with the stated design or materials (for example, metrics that exceed their arithmetic ceiling, comparison arms evaluated on different test sets, or confusion matrices that do not match the reported tables). Flagged studies remain in every count; the review also reports the headline counts without them. The flag describes the reported results only and implies no judgment about the authors.
- **Dataset survey.** Datasets were collected from the selected studies, their references, and targeted OpenAlex and Crossref searches. Access, license, and links were checked on 29 November 2026.

## Repository layout

| Folder | Content |
|---|---|
| `data/` | the review data (CSV files and `references.bib`, described below) |
| `scripts/recount.py` | recomputes the headline counts from `data/`; output in `results/recount-output.txt` |
| `scripts/search/` | OpenAlex and Crossref search, strand merging, first-stage selection, and the sensitivity re-run |
| `scripts/selection/` | selection rounds, full-text coding, audits, and the export to `data/` |
| `search-logs/strands/` | per strand (RQ1, RQ2, RQ3, like-for-like): search log with every string and hit count, candidate list, included and not-downloaded BibTeX |
| `search-logs/selection/` | master study lists per selection round, full-text decisions, like-for-like, within-study, shared-dataset, and trainability tables |
| `search-logs/sensitivity/` | the ten strings that all contain the chain block, their raw OpenAlex hits (`hits/*.jsonl.gz`), and the 60 records outside the original pool |
| `results/` | counts used in the manuscript (`counts-v7.json`, `selection-stats-v6.json`, `merge-stats.json`, `recount-output.txt`) |

Run `python3 scripts/recount.py` to reproduce the counts. The search and selection scripts were run once in October and November 2026; OpenAlex results change over time, so re-running them returns different hit counts. Some scripts contain absolute paths from the original working directory and need adjusting before reuse.

Several high-volume strings were screened only partly, ordered by citation count (for example RQ2 S4: top 400 of 2,208; RQ2 S1c and S1d: top 600; RQ3 S3: top 150 of 889). The search logs record this per string.

## Data files

| File | Content |
|---|---|
| `search-strings.csv` | One row per query as run. |
| `screening-decisions.csv` | The 253 records assessed at stage 4, with decision and exclusion code (metadata only). |
| `ec4-full-text-not-retrieved.csv`, `.md` | The 39 records excluded under EC4 (full text not retrieved), with venue, DOI, and search strand. |
| `selected-studies.csv` | The 52 selected studies with their coding, quality scores, and integrity flag. |
| `qa-scores.csv` | QA1–QA5 and total for the 23 empirical QML studies with a classical baseline. |
| `like-for-like.csv` | Comparisons in which a paper runs a classical model and its direct quantum counterpart. |
| `within-study-comparisons.csv` | For each of the 23 studies, the dataset, the models run in the paper, and the reported numbers. |
| `datasets.csv` | The dataset survey: 46 entries of the full survey (Appendix A) and 13 entries of the summary table in Section VII (Table 12). |
| `references.bib` | BibTeX entries of all sources cited in the review, including the 52 selected studies. |
| `scripts/recount.py` | Recomputes the headline counts of the review from the CSV files. |

### Columns

**search-strings.csv**: `strand` (RQ1, RQ2, RQ3, LfL); `query_id` (identifier or block formula); `string` (exact string sent); `source` (OpenAlex Boolean search on title and abstract, OpenAlex relevance search, or Crossref); `date` (date run); `hits` (number of records returned, or `relevance-ranked` for Crossref).

**screening-decisions.csv**: `record_id` (internal record number); `study_id` (R001–R052 for selected studies, empty otherwise); `year`; `title`; `authors`; `venue`; `doi`; `decision` (include or exclude); `exclusion_code` (EC1 purely classical; EC3 secondary study or duplicate; EC4 full text not retrieved; EC5 case outside ledgers, cryptography, financial fraud, or IT intrusion; EC6 theory or benchmark without an application case).

**selected-studies.csv**: `id` (R001–R052, as cited in the review); `bibkey`; `authors`; `year`; `title`; `venue`; `doi`; `domain` (cryptography, ledger, financial fraud, IT intrusion); `rq` (research question the study answers); `study_type` (empirical, theory, review; empty for studies that are not QML studies); `outcome_vs_classical` (quantum_better, tie, mixed, classical_better, no_baseline); `matching_level` (yes = same family, features, split, and comparable tuning; partial; no); `trainability_evidence` (measured, discussed, none); `hardware`; `qubits` (n.r. = not reported); `QA1`–`QA5`, `QA_total` (empty if not scored); `integrity_flag` (yes/no); `integrity_note` (short description of the inconsistency).

**qa-scores.csv**: `id`, `bibkey`, `domain`, `matching_level`, `outcome`, `integrity_flag`, `QA1`–`QA5`, `total` (0–5).

**like-for-like.csv**: `pair` (classical model vs its quantum counterpart); `id`; `bibkey`; `winner` (Qu. quantum better, Cl. classical better, Tie, Mix. mixed); `matched` (yes/no); `integrity_flag`.

**within-study-comparisons.csv**: `id`; `bibkey`; `group` (fraud, cyber, ledger); `dataset`; `quantum_model`; `classical_models` (all classical models run in the paper on the same data); `reported_result` (quantum vs classical, as reported); `setting` (S same model family run in the same paper on the same data and split; D different family on the same data; S+D both; L classical numbers copied from earlier papers); `winner`; `integrity_flag`.

**datasets.csv**: `table` (Appendix A or Table 12); `name`; `chain`; `signature_scheme`; `labels`; `size` (as reported by the source); `signature_fields` (Y shipped; D derivable by joining raw chain data; N absent; code = contract code only); `temporal` (temporal information that supports a time-ordered split); `phase` (Pre: signature validity still informative; Post: only content, timing, and graph structure informative; Post*: valid but unauthorized signatures, the closest proxy to a forged-but-valid record; other values describe unlabeled sources); `relevance_1to5`; `source_bibkeys`; `source_paper_doi_or_url`; `dataset_url`; `access` (public; none = no released dataset; partial or fragile release); `preprint_or_workshop_only`; `license` (as stated by the provider, `not stated` if none); `last_checked`.

## Headline counts

Run `python3 scripts/recount.py`. Among the 20 fraud and intrusion studies with a classical baseline, quantum models are reported better in 9 (3 of the 11 unflagged studies), in none of the 3 matched studies. Of 14 like-for-like pairs, 8 favor the quantum model and 4 are matched; the quantum model wins one of the 4 matched pairs. One of the 29 empirical QML studies measures trainability.

### Changes on 11 December 2026

- Tie rule applied to all studies: Satpathy and Swain 2026 (R034, +0.41 accuracy points) and Nayak and Kumar 2026 (R043, +0.003 AUC) are now ties.
- Nagarjun and Rajkumar 2025 (R035) is quantum-inspired and runs on classical hardware only; it is no longer coded as an empirical QML study (29 empirical studies, 23 with a classical baseline).
- Added the EC4 list and exact stage-1 hit counts.

## Citation

If you use these data, please cite the review:

> H. Karisma, B. R. Trilaksono, and A. B. Suksmono, "Quantum Machine Learning for Anomaly Detection on Blockchain Ledgers Before and After a Cryptographic Defect: A Systematic Literature Review," [journal, volume, pages, year, DOI to be added after publication].

## License

Data (CSV and BibTeX files): Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE-DATA`. Scripts: MIT, see `LICENSE`. Third-party datasets described in `datasets.csv` keep their own licenses.
