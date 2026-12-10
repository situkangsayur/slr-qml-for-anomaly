# Fairness of classical-vs-quantum comparisons (like-for-like strand)

Scope: 56 included peer-reviewed studies (2021–2026, Q1/Q2 or IEEE/ACM). One study (L4L-45, Thanasilp et al. 2024)
is theory and has no comparison, so the matrix counts **55 comparisons**, one per study (main pair / main
claim). IDs refer to `candidates.csv`; `*` = matched = yes.

**Coding rule for `matched`.** *yes* only if the comparison uses the same model family (a kernel swap inside
the same SVM, an AE with a PQC bottleneck versus the same AE, a classical surrogate of the same circuit, etc.),
the same features and preprocessing, the same data split or seeds, and a comparable parameter budget or tuning
effort. *partial* means the same family and data but at least one of these is missing (usually parameter parity
or tuning of the classical side). *no* means a different classical family (e.g. QSVM vs XGBoost) or numbers
copied from other papers. *unverified* means the full text is not accessible and the abstract is not enough to
decide.

## 1. Pair × outcome matrix

"Classical/Quantum better" is the authors' headline result for the main metric. *Mixed* means the winner
depends on the dataset or regime.

| Pair (classical vs quantum) | Classical better | Quantum better | Tie | Mixed | Not reported | Total | matched = yes |
|---|---|---|---|---|---|---|---|
| SVM vs QSVM | 5 (05*, 06*, 07, 27, 53*) | 2 (24, 33) | 6 (02, 22*, 25, 50*, 62*, 63*) | 4 (04, 23, 64, 68) | 2 (01, 26) | 19 | 7 |
| NN/MLP/RNN vs QNN/VQC | 2 (08*, 52) | 1 (37) | 2 (20*, 51*) | 1 (21*) | 0 | 6 | 4 |
| Cross-family (different classical family) | 0 | 5 (19, 31, 43, 49, 59) | 1 (58) | 0 | 0 | 6 | 0 |
| AE vs QAE/HAE | 0 | 4 (28, 30, 60, 61*) | 0 | 1 (13) | 0 | 5 | 1 |
| OC-SVM/SVDD vs quantum OC-SVM/QSVDD | 0 | 2 (38, 41) | 0 | 0 | 1 (03) | 3 | 0 |
| CNN vs QCNN | 2 (09*, 12) | 1 (57*) | 0 | 0 | 0 | 3 | 2 |
| GAN vs QGAN | 0 | 0 | 2 (10, 67*) | 0 | 0 | 2 | 1 |
| GNN vs QGNN | 0 | 2 (11, 42) | 0 | 0 | 0 | 2 | 0 |
| LSTM vs QLSTM | 0 | 2 (29, 40) | 0 | 0 | 0 | 2 | 0 |
| PCA vs qPCA | 1 (14*) | 0 | 1 (46) | 0 | 0 | 2 | 1 |
| Decision tree vs quantum DT | 0 | 0 | 1 (32) | 0 | 0 | 1 | 0 |
| RF vs QRF | 0 | 0 | 0 | 1 (39) | 0 | 1 | 0 |
| kNN vs QkNN | 1 (44*) | 0 | 0 | 0 | 0 | 1 | 1 |
| Boosting (AdaBoost) vs quantum boosting | 0 | 1 (54*) | 0 | 0 | 0 | 1 | 1 |
| k-means vs quantum k-means | 1 (65) | 0 | 0 | 0 | 0 | 1 | 0 |
| **All** | **12** | **20** | **13** | **7** | **3** | **55** | **18** |

| matched | Classical better | Quantum better | Tie | Mixed | n.r. | Total | Quantum-better share |
|---|---|---|---|---|---|---|---|
| yes | 7 | 3 | 7 | 1 | 0 | 18 | 17% |
| partial | 5 | 12 | 5 | 6 | 2 | 30 | 40% |
| no | 0 | 5 | 1 | 0 | 0 | 6 | 83% |
| unverified | 0 | 0 | 0 | 0 | 1 | 1 | 0% |

## 2. Headline numbers

- **Share of comparisons that are truly matched: 18 / 55 = 33%.** Partial: 30 (55%). Mismatched: 6 (11%).
  Unverifiable: 1.
- **Matched comparisons:** the quantum model is better in only **3 of 18 (17%)**: Hur 2022 QCNN vs CNN at
  equal parameters, Sakhnenko 2022 hybrid AE, and Chatterjee 2023 boosting convergence on 32 samples. The
  classical model is better or tied in **14 of 18 (78%)**.
- **Mismatched comparisons:** the quantum model is better in **5 of 6 (83%)**: QuIDS, DEQSVC, XAI-QNN,
  Kalinin, and QAE-FD (which compares against numbers copied from other papers).
- **Partial comparisons:** the quantum model is better in 12 of 30 (40%). Most of these wins are
  *parameter-efficiency* claims (the quantum model has 10–230× fewer parameters but is not compared against a
  classical model shrunk to the same budget: Frehner 2025, Ngairangbam 2022, Wang PEQAD 2025,
  Oh QSVDD 2024), or the classical side was not tuned (Innan QGNN 2024).
- The "quantum better" rate falls steadily as rigour rises (83% → 40% → 17%). This is the central finding of
  the strand. It supports the dissertation's requirement that every QML claim (RQ2/RQ3) be judged against a
  *tuned, same-family* classical baseline.
- Kernel methods (SVM↔QSVM) dominate the evidence (19/55). With tuned bandwidths or regularisation they tie
  with RBF kernels or lose to them (Shaydulin & Wild 2022; Slattery 2023; Schnabel & Roth 2025; Hashmi 2026;
  Caleb 2026). The only kernel "wins" are on ad hoc or quantum-structured data (Alvarez-Estevez 2025;
  Huang 2021), on small image sets (Tomono 2025), or on one of two ICS testbeds (Badami 2026, HAI).
- Security/fraud/anomaly data appear in 25/55 comparisons. **No included study uses blockchain-ledger data.**
  The closest are graph-based financial fraud (Innan 2024 QGNN) and the arXiv-only Haider 2025 (no quantum
  model run).

## 3. Pairs with no peer-reviewed matched evidence (2021–2026, Q1/Q2)

- XGBoost / gradient boosting ↔ "quantum XGBoost": none. QBoost/CVQBoost vs XGBoost exists only as arXiv
  (2503.11273). The only boosting pair is the theoretical QRealBoost/QAdaBoost vs AdaBoost (Chatterjee 2023).
- Isolation forest ↔ quantum counterpart: none.
- Quantum one-class SVM vs classical OC-SVM on fraud: only arXiv (Kyriienko & Magnusson 2022). Dutta 2026
  (biometrics) is unverifiable.
- GNN ↔ QGNN on blockchain transaction graphs: none (Innan 2024 uses a card-fraud graph; Sammartino 2026
  uses an IoT botnet graph). **This gap justifies RQ3.**

## 4. Fairness criteria derived from the included papers

| # | Criterion | What it means operationally | Sources that apply or demand it |
|---|---|---|---|
| F1 | Same model family / ablation design | Swap only the component under test (kernel, bottleneck, layer, generator) and keep the rest identical | Hur 2022; Sakhnenko 2022; Herr 2021; Wang 2025 (layer swap); Schuhmacher 2023; Krunic 2022 |
| F2 | Same features and preprocessing | Identical feature selection or PCA and identical scaling for both arms. Scaling or PCA is fitted on train only (leakage control) | Hashmi 2026; Caleb 2026; Kerkatou 2026; Rehman 2026; Tokgoz 2026; Gillani 2026 (E2) |
| F3 | Same split and seeds; temporal split where data are sequential | Identical train/val/test indices. Multiple seeds. Chronological split for transaction streams (none of the security papers does this; recommended for ledger data) | Badami 2026 (5-seed CV); Basilewitsch 2025 (10 inits); Fellner 2026; Schnabel 2025 |
| F4 | Tuned classical baseline | HPO of the classical arm with a budget comparable to the quantum arm. No default-only baselines unless explicitly argued | Fellner 2026 (equal-size grids); Schnabel 2025; Grossi 2022; Shaydulin 2022; Gillani 2026 (E2); Bowles 2024 (E2) |
| F5 | Tuned quantum hyperparameters (bandwidth, feature-map scaling, depth) | Untuned quantum kernels concentrate. Tuning is needed for a fair test *of the quantum side* too | Shaydulin & Wild 2022; Thanasilp 2024; Caleb 2026 |
| F6 | Parameter-count parity (or a parameter-sweep curve) | Compare at equal trainable parameters, or report accuracy versus #params for both. "Fewer parameters" is not an advantage unless a classical model of the same size is tested | Hur 2022; Rizzo 2026; Ventocilla 2026; Fellner 2026; counter-examples: Frehner 2025, Ngairangbam 2022 |
| F7 | Classical-surrogate / simulability control | Benchmark against a classical surrogate of the same circuit (Fourier/re-uploading surrogate, Pauli propagation, random-feature kernel) and check whether the tuned quantum kernel ≈ an RBF kernel | Schreiber 2023; Bermejo 2026; Slattery 2023; Huang 2021 (geometric difference); Gillani 2026 (E2) |
| F8 | Shot noise / finite measurement budget | Report the shots used and the kernel/expectation variance. Exponential concentration makes predictions input-independent at polynomial shots | Thanasilp 2024; Caleb 2026 (measured concentration) |
| F9 | Hardware noise | Report noiseless sim, noisy sim (device model) and real-device results separately. Quantify the sim-to-hardware gap | Badami 2026 (17–20% fidelity loss); Cirillo 2026; Kukliansky 2024; Wang PEQAD 2025; DiAdamo 2022 |
| F10 | Compute / wall-clock budget | Report training and inference time and resource cost for both arms | Hashmi 2026 (QSVM 50–220× slower); Kerkatou 2026; Des-q 2025 (asymptotic only) |
| F11 | Statistical testing / equivalence testing | Paired tests across seeds or datasets (Wilcoxon, Bonferroni/FDR), effect sizes (Cliff's δ), and an equivalence (TOST) test when claiming "comparable" | Caleb 2026; Basilewitsch 2025 ("statistically equivalent"); Gillani 2026 (FDR); Bowles 2024 |
| F12 | Data regime disclosure | State dataset size and subsampling. Most QSVMs are trained on ≤1,000 samples while classical baselines could use all data. Compare at equal *and* at full data size | Rehman 2026 (1,000 samples); Grossi 2022; Hidalgo 2025; Krunic 2022 (configuration space) |
| F13 | Imbalance-aware, calibrated metrics | AUPRC, recall at fixed FPR, G-mean, calibration, rather than accuracy only, for fraud/IDS | Grossi 2022 (recall/FPR); Huot 2024 (G-mean); Gillani 2026 (E2) |
| F14 | Entanglement / "quantumness" ablation | Remove entanglement or replace the circuit with a product state to see whether the gain is quantum | Bowles 2024 (E2); Basilewitsch 2025; Tomono 2025 (CNOT effect) |
| F15 | No copied baselines | All arms are run in the same codebase on the same split. No comparison against numbers reported in other papers | violated by Huot 2024; QuIDS 2024; DEQSVC 2023 |
| F16 | Dataset non-triviality | Avoid "locally easy" / ad hoc datasets that favour the quantum model by construction, or report both | Bermejo 2026; Alvarez-Estevez 2025; Huang 2021 |

### Proposed minimal checklist for the dissertation's own experiments (RQ2/RQ3)

1. Same-family pairs: QSVM↔RBF-SVM, VQC/QNN↔MLP of equal #params, QAE↔AE of equal #params, QGNN↔GNN with
   identical message passing. Plus strong cross-family references (RF, XGBoost, GNN), which are reported
   separately.
2. Identical features (pre-defect: with the signature-validity feature; post-defect: without it), a
   chronological (block-height) split, and multiple seeds.
3. An equal HPO budget for both arms, with quantum bandwidth/scaling tuned (F4–F5).
4. A classical surrogate / random-feature control and a kernel-concentration diagnostic (F7–F8).
5. Noiseless sim, noisy sim and (where possible) hardware, with shots reported (F8–F9).
6. AUPRC and recall@FPR with paired Wilcoxon + Holm/FDR across seeds, Cliff's δ, and a TOST equivalence
   test for "tie" claims (F11, F13).
