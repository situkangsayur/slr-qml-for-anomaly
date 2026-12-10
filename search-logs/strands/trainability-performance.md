# Trainability evidence x QML-vs-classical performance (per-study coding)

Generated 2026-10-02. Per-study data: `trainability-performance.csv` (one row per study).

**Scope.** Rows in `master-studies.csv` with decision=include, category=quantum and strand RQ2, RQ2-LfL or RQ3: **146 studies**.
Evidence: full text 90, abstract/TLDR from Semantic Scholar 40, metadata only 16. "Metadata only" means no PDF and no abstract from S2 or Crossref, so the row was coded only from the screening columns and conservatively, with n.r. used liberally.
Study type: empirical: 112 | theory: 23 | review: 10 | n.r.: 1.

Codebook as specified in the task. Extra codes used: `n.r.` = not reported or not determinable from the available evidence; `n/a` = theory/review paper with no QML-vs-classical experiment.

## 1. Trainability category

| scope | measured | proven | discussed | none | n.r. |
|---|---|---|---|---|---|
| all (146) | 7 | 14 | 38 | 81 | 6 |
| empirical only (112) | 6 | 1 | 26 | 75 | 4 |

## 2. Outcome vs classical

| scope | quantum_better | tie | mixed | classical_better | no_baseline | n.r. | n/a |
|---|---|---|---|---|---|---|---|
| all (146) | 44 | 14 | 20 | 13 | 10 | 16 | 29 |
| empirical only (112) | 44 | 13 | 18 | 12 | 10 | 15 | 0 |

Four theory papers also report a numerical QML-vs-classical comparison and get an outcome code: S019 tie, S042 classical_better, S053 mixed, S217 mixed. The tables below cover **empirical studies only** (112).

### 2a. By matched (like-for-like)

| matched | quantum_better | tie | mixed | classical_better | no_baseline | n.r. | total |
|---|---|---|---|---|---|---|---|
| yes | 6 | 5 | 4 | 6 | 0 | 0 | 21 |
| partial | 20 | 4 | 11 | 6 | 0 | 1 | 42 |
| no | 14 | 0 | 2 | 0 | 0 | 0 | 16 |
| n/a | 0 | 0 | 0 | 0 | 10 | 0 | 10 |
| n.r. | 4 | 4 | 1 | 0 | 0 | 14 | 23 |

### 2b. By hardware

Hardware is grouped by the most realistic execution reported: any real QPU or annealer counts as real_hardware. "Quantum-inspired (classical)" means a quantum-walk or quantum-inspired model computed on classical hardware.

| hardware | quantum_better | tie | mixed | classical_better | no_baseline | n.r. | total |
|---|---|---|---|---|---|---|---|
| simulator (ideal) | 16 | 7 | 9 | 7 | 7 | 3 | 49 |
| noisy_simulator | 5 | 2 | 2 | 2 | 2 | 1 | 14 |
| real_hardware (any) | 10 | 2 | 7 | 1 | 1 | 2 | 23 |
| quantum-inspired (classical) | 5 | 0 | 0 | 0 | 0 | 0 | 5 |
| n.r./n.a. | 8 | 2 | 0 | 2 | 0 | 9 | 21 |

### 2c. By evidence source

| evidence | quantum_better | tie | mixed | classical_better | no_baseline | n.r. | total |
|---|---|---|---|---|---|---|---|
| fulltext | 27 | 7 | 13 | 5 | 9 | 0 | 61 |
| abstract | 11 | 5 | 4 | 5 | 1 | 11 | 37 |
| metadata | 6 | 1 | 1 | 2 | 0 | 4 | 14 |

## 3. Cross-tab: trainability x outcome

Empirical studies:

| trainability | quantum_better | tie | mixed | classical_better | no_baseline | n.r. | total |
|---|---|---|---|---|---|---|---|
| measured/proven | 0 | 3 | 1 | 2 | 1 | 0 | 7 |
| discussed/none/n.r. | 44 | 10 | 17 | 10 | 9 | 15 | 105 |

All studies with a decisive comparison (quantum_better/tie/mixed/classical_better, n=91, including the 4 theory papers with numerics):

| trainability | quantum_better | tie | mixed | classical_better |
|---|---|---|---|---|
| measured/proven | 0 | 3 | 2 | 2 |
| discussed/none/n.r. | 44 | 11 | 18 | 11 |

**Reading.** No study that measured or proved trainability reports a clean quantum win over classical. Every one of the 44 quantum_better outcomes comes from studies that only discuss trainability or do not address it. The quantum_better share also falls under stricter matching: 6 of 21 matched=yes studies, against 14 of 16 matched=no studies.

## 4. Studies that measured or proved trainability (21)

| sid | year | type | trainability | bp_result | outcome |
|---|---|---|---|---|---|
| S009 | 2026 | empirical | measured | Kernel concentration observed: at N>=8 qubits off-diagonal ZZFeatureMap kernel values approach 1/2^N (near-degenerate matrix); informative only at N=4 | classical_better |
| S017 | 2026 | empirical | measured | kernel similarity concentrates already at 3 qubits: same- vs different-class means both ~0.192, 94.1% overlap | classical_better |
| S027 | 2025 | empirical | measured | Gram/feature-matrix variance diagnostics: var(G)->0 (ill-conditioned) for some encodings, linked to poor MSE; no clear FQK-vs-PQK concentration gap up to 15 qubits with bandwidth tuning | tie |
| S032 | 2024 | theory | proven | Proves S_n-equivariant QNNs have no BP (gradient variance decays only polynomially), reach overparametrization at polynomial depth and generalize from few data; numerics n=4-16 show polynomial variance decay for mixed dataset (exponential for connected-graph inputs alone) | n/a |
| S033 | 2024 | theory | proven | Exact loss-variance formula for deep PQCs via dynamical Lie algebra: variance scales inversely with DLA dimension (g-purity); exponential DLA => BP, unifying expressiveness/entanglement/locality/noise; numerics in SI | n/a |
| S036 | 2024 | theory | proven | Theorems: fidelity/projected kernels concentrate exponentially in n under expressivity, global measurement, entanglement, noise; numerics (MNIST-PCA HEE, up to 40 qubits) show kernel variance decays exponentially with n for large L (L>=16 projected, L>=75 fidelity) | n/a |
| S043 | 2023 | empirical | measured | Max kernel eigenvalue decays to 1/N (flat spectrum) with qubits 4-18/20 unless bandwidth tuned; geometric difference to classical kernels decays with qubits | tie |
| S047 | 2022 | theory | proven | Proves the G-invariant (O(d)) time-reversal model's predictions still concentrate exponentially in qubit number (App. F); trainability benefit of invariance otherwise only discussed | n/a |
| S048 | 2022 | empirical | measured | Kernel values decay exponentially with qubit count (fidelity kernels, up to 26 qubits); bandwidth scaling mitigates, accuracy no longer collapses | tie |
| S051 | 2021 | theory | proven | Global cost -> BP for all depths; local cost -> at worst polynomially vanishing gradient for depth O(log n); numerics up to 100 qubits | n/a |
| S052 | 2021 | theory | proven | Theorem: under local Pauli noise gradient vanishes exponentially in n when depth ~n; numerics: QAOA on IBM-Ourense noise model and HVA on ibmq_montreal show noisy gradient decaying ~exponentially up to n~9 (shot-noise floor) | n/a |
| S053 | 2021 | theory | measured | fidelity quantum kernel effective dimension saturates and kernel matrix approaches identity as qubits grow (up to n=28), giving small geometric difference; projected kernel avoids this (proxy for concentration, no explicit kernel-value variance) | mixed |
| S099 | 2025 | empirical | proven | Analytical (App. F): t-design ansatz -> gradient variance O(1/2^{3q}); for the used structured layered ansatz variance decays but stays significant at practical sizes (not measured) | mixed |
| S108 | 2024 | theory | proven | Exact gradient variance = f(DLA dimension) for Lie-algebra-supported ansatze under proven mixing; numerics 2-18 qubits match | n/a |
| S115 | 2023 | empirical | measured | gradient variance vs N=4-16: equivariant TFIM ansatz decays polynomially, non-equivariant decays exponentially (Fig. 11, VQE setting) | no_baseline |
| S116 | 2023 | theory | proven | gradient-variance BPs proven for QML losses (global measurement, embedding, dataset-induced BPs); numerics show Var[dL] and empirical FI eigenvalues vanish exponentially with qubits up to n=14 | n/a |
| S125 | 2022 | theory | proven | Gradient variance bounded by expressibility; more expressive ansatze -> flatter landscapes; numerics of Var(dC) vs qubits/depth confirm | n/a |
| S126 | 2022 | theory | proven | proves shallow BP-free VQAs have superpolynomially few good local minima; numerics: QCNN/teacher-student 4-16 qubits, optimiser fails to recover optimum past ~8 qubits | n/a |
| S134 | 2021 | theory | proven | Gradient variance of QCNN vanishes no faster than polynomially in n (Theorem 1/2); numerics n=4-26 qubits (200 random inits, TFQ) show sub-exponential decay | n/a |
| S191 | 2024 | theory | proven | Proves shallow HEA untrainable (loss concentration) for volume-law-entangled inputs and trainable/anti-concentrated for area-law inputs; numerics show saturated gradient norm decays polynomially with n | n/a |
| S212 | 2023 | theory | proven | Proves critical parameter count Mc bounded by DLA dimension; overparametrization removes spurious local minima (landscape trainability); numerics n=2-10 (VQE, compilation, autoencoder) | n/a |

Borderline codes (reviewer check advised):
- **S027** is coded measured. It measures Gram-matrix variance, not a scaling-with-qubits test.
- **S053** is coded measured on a proxy: effective dimension, with the kernel matrix approaching identity.
- **S099** is coded proven. The bound is analytical only (App. F), and gradients are not measured.
- **S115** is coded measured. Its gradient-variance scan uses a VQE setting, not its QML task.
- **S047** is coded proven on the strength of one concentration example.
- **S024** (perspective) and **S085**, **S050** and **S148** (BP claims without a variance measurement) are coded discussed.

## 5. Caveats

- **Metadata-only rows (16 studies)** have weak evidence. Their outcomes come from screening notes, for example S174 and S175 with "quantum (claimed)".
- **Full text overrode screening notes in several rows:**
  - S046: noisy simulator, not real ibm_cairo.
  - S087: mixed, not quantum_better.
  - S097: quantum_better, not mixed.
  - S106: mixed, because its baselines are literature-quoted.
- **Quantum-inspired models** (S068, S090, S109, S193, S230, S231, S235) run on classical hardware, so they are not QML-vs-classical comparisons in the hardware sense.
