# RQ2 summary: QML for anomaly / fraud / intrusion detection vs. classical baselines

Scope: peer-reviewed studies, 2021-01 to 2026-09. The included set has 91 studies: 55 QML (category `quantum`), 34 classical blockchain-anomaly comparators (`blockchain`) and 2 classical financial-fraud reviews (`ml`). Five arXiv-only QML papers are logged as E2, including Guddanti et al. 2026 (Ethereum phishing) and FD4QC 2025. Data were extracted from abstracts plus a keyword scan of every full text that could be downloaded. "n.r." means not reported in the material read. Quartiles are approximate because SJR was unreachable (HTTP 403).

## Synthesis

**QML on blockchain data is almost empty in peer-reviewed venues.** Only one peer-reviewed study runs genuine QML on ledger *transaction* data: Ray et al., IEEE QCE 2023. It applies QSVM and VQC with QRAC encoding to Ethereum phishing nodes on simulators and IBM hardware, with a few qubits (QRAC compression) and a small balanced subsample of nodes (the 2026 extension trains on 160 + 160 nodes). QRAC improves VQC by about 13% and QSVM by about 3% over ZZ encoding. QSVM gives the fewest false negatives, but a classical GCN stays best overall. The 2026 extension (Guddanti et al., IBM Heron) is still arXiv-only.

The other blockchain-flavoured QML papers do not test ledger-anomaly detection:
- Durgut 2025 and Sridhar 2025 detect smart-contract code vulnerabilities.
- Baker 2025 (QVR) detects market/blockchain time-series anomalies on IBM Falcon, with no classical baseline.
- Quantum-Enhanced AML (IEEE Access 2026) uses a time-aware split but does not isolate the contribution of the quantum layer.
- QuanFraud (IEEE TSC 2025) is the clearest negative result: QSVC reaches 42% balanced accuracy versus over 77% for RF/XGBoost.

No peer-reviewed study evaluates QML on Elliptic or on any Bitcoin/Ethereum graph with a temporal split against tuned GNN/GBDT baselines. This is a clear gap for the dissertation.

**Against tuned classical baselines, QML does not win yet.** The few studies with *tuned* baselines and imbalance-aware metrics all favour classical models:
- Dinuț et al. 2026 (Electronics): ULB credit-card data, 4 qubits, AUPRC. CatBoost/XGBoost/LightGBM score 0.60–0.74, VQC 0.49 and QSVM 0.24.
- Bellante et al. 2025 (Computers & Security): QML is unlikely to beat classical IDS on realistic data sizes; any advantage is only asymptotic.
- QuanFraud 2025: see above.
- FD4QC (arXiv, E2): RF F1 0.87 is well above all QML models.

Studies reporting QML superiority mostly have one or more of these weaknesses:
- untuned or literature-quoted baselines (QAE-FD IEEE Access 2024, HQRNN-FD, QFDNN, the IDS papers in Cluster Computing, Scientific Reports and J. Supercomputing);
- accuracy on SMOTE-balanced data rather than PR-AUC;
- random rather than temporal splits;
- heavy PCA reduction to 2–12 qubits;
- simulator-only runs.

Real-hardware evidence exists but is small-scale:
- IonQ Aria-1: Kukliansky 2024, F1 0.86 on NF-UNSW-NB15;
- IBM: Grossi 2022 on card payments, Baker 2025 QVR, Ray 2023;
- D-Wave annealers: Wang 2022 QA-SVM, Salek 2023 CAN IDS, Stein 2024 QBM.

Recurring positives, worth testing as hypotheses rather than claims:
- QSVM tends to have lower false-negative or false-positive rates (Ray 2023, Guddanti 2026, FD4QC precision);
- QSVM keeps its score ranking under depolarizing noise (Dinuț 2026);
- mixed quantum–classical ensembles add complementary signal (Grossi 2022, Ray/Guddanti);
- QAE and QSVDD reach comparable AUC with far fewer parameters (Frehner 2025, Oh 2024, Sakhnenko 2022).

The classical 2025–2026 Ethereum literature (TIFS, ESWA, Pattern Recognition, ACM TOPS, DSS, Information Fusion, BCRA) is moving towards dynamic, temporal and higher-order graph models; EPSD-HOT reports AUC-ROC 0.997. Tuned tree ensembles remain very strong on tabular Ethereum features (BCRA 2026: Gradient Boosting MCC 0.974). Any QML claim for the post-defect setting, where only content, timing and graph structure are available, must therefore beat:
1. tuned GBDT on account features, and
2. a temporal GNN,

under a temporal split with PR-AUC. No current QML paper meets this bar.

Limitations: quartiles are approximate; 53 included papers (mostly gold-OA IEEE Access, Springer QMI and KeAi BCRA behind bot protection) were screened at abstract level only; for classical comparators, split and baseline details were not extracted.

## QML studies (included, sorted by importance then year)

| Study | Venue (rank) | Technique | Qubits / HW | Data | Classical baseline | Metric / split | Result vs classical | DL |
|---|---|---|---|---|---|---|---|---|
| Majumder et al. 2026 [10.1109/tsc.2025.3635525] | IEEE Transactions on Services Computing (Q1) | QSVC + GHZ state verification + DID on blockchain | PCA-reduced (n.r.) / simulator (NISQ discussion) | financial dataset 20,000 x 117 features | RF, XGBoost (10-fold CV) | balanced accuracy / 10-fold CV | QSVC 42.1% vs RF/XGBoost >77% balanced acc.: QML clearly worse; contribution is verifiability | no |
| Dinuț et al. 2026 [10.3390/electronics15112489] | Electronics (Q2) | QSVM (ZZFeatureMap kernel), VQC (EfficientSU2/RealAmplitudes) | 4 / simulator with depolarizing noise | ULB credit-card fraud (284,807, 0.17%) | TUNED SVM x4 kernels, RF, XGBoost, LightGBM, CatBoost | AUPRC primary; 3 folds x 5 seeds, bootstrap CI / stratified folds (not temporal) | Classical AUPRC 0.60-0.74 (CatBoost best) > VQC 0.494 > QSVM 0.240 | yes |
| Bellante et al. 2025 [10.1016/j.cose.2025.104341] | Computers & Security (Q1) | Quantum PCA-based IDS: complexity analysis + simulation | 2+ / simulator | CIC-IDS2017 | classical PCA IDS (Optuna-tuned) | F1 / random | QML unlikely to beat classical on small datasets; advantage only asymptotically | yes |
| Innan et al. 2024 [10.1007/s42484-024-00143-6] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | Quantum graph neural network (QGNN) | 6 / simulator | European credit-card fraud (graph-constructed) | GCN, GraphSAGE (tuning n.r.) | AUC / random | QGNN AUC 0.85 > classical GNN | yes |
| Ray et al. 2023 [10.1109/qce57702.2023.00125] | 2023 IEEE International Conference on Qu (IEEE QCE 2023 (IEEE conf, Scopus-indexed)) | QSVM (gate kernel + annealer) and VQC with cascaded QRAC encoding | 3-5 (QRAC compresses features) / simulator + IBM real hardware | Ethereum phishing transaction network (Chen et al. features) | GCN, LGBM, SVM (tuning n.r.) | F1 / false negatives / random, balanced subsample | QRAC-VQC +13%, QRAC-QSVM +3% over ZZ baseline; QSVM fewest false negatives even vs GCN, but GCN best overall | no |
| Grossi et al. 2022 [10.1109/tqe.2022.3213474] | IEEE Transactions on Quantum Engineering (Q1) | QSVM + quantum feature selection; QSVM-classical ensemble | few (drastically reduced data) / IBM Quantum hardware (ibm_cairo) + simulator | real card-payment data (IBM Safer Payments) | RF, XGBoost, expert rules | Accuracy, Recall, FPR / chronological (paper mentions) | QSVM alone not better; mixed quantum-classical ensemble improves accuracy | yes |
| Nayak et al. 2026 [10.1109/access.2026.3692342] | IEEE Access (Q1) | Hybrid quantum-classical temporal graph embedding + entity resolution (AML) | n.r. (lightweight quantum layer) / simulator (assumed; n.r.) | AML transaction-entity graph | classical graph baselines (n.r.) | F1, AUC / time-aware split | F1 up to 0.969, AUC 0.995; quantum contribution not isolated | no |
| El Alami et al. 2026 [10.1007/s10489-026-07110-7] | Applied Intelligence (Q2 (approx.)) | Comparison of several QML architectures (QNN variants, QSVM) | n.r. (PCA) / simulator | European credit card (ULB) | RF, XGBoost referenced | F1 / 80/20 random | Comparative ranking of QML architectures; see paper | yes |
| Cirillo et al. 2026 [10.1007/s42484-026-00379-4] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | Pegasos-QSVC, VQC, hybrid QNN | n.r. / IBM simulators ideal + noisy | ToN_IoT, NSL-KDD | classical models (contextual) | F1 94.1% / random | Pegasos-QSVC best quantum; classical used as context | no |
| Kerkatou et al. 2026 [10.1109/access.2026.3693627] | IEEE Access (Q1) | Hybrid QNN and QSVM (angle/amplitude/IQP) | n.r. (PCA) / simulator | NSL-KDD | strong classical baselines, identical preprocessing | Acc/F1 / standard train/test | Competitive; superior in some multiclass settings | no |
| Kaissar et al. 2026 [10.3390/fi18050234] | Future Internet (Q2) | survey: QML for network IDS (to Jan 2026) | - / - | - | - | - / - | Most studies simulated, legacy datasets, inconsistent metrics | yes |
| Sammartino et al. 2026 [10.1016/j.future.2026.108650] | Future Generation Computer Systems (Q1) | Hybrid quantum GNN | n.r. / simulator (n.r.) | IoT botnet datasets | classical GNN (n.r.) | n.r. / n.r. | Abstract unavailable; not downloaded | no |
| Baker et al. 2025 [10.1609/aaaiss.v7i1.36902] | Proceedings of the AAAI Symposium Series (AAAI Symposium Series proceedings (AAAI Press); Scopus status unverified) | Quantum Variational Rewinding (time-series anomaly detection) | up to 7 / IBM Falcon r5.11H (ibm_perth, ibm_lagos) + simulator | cryptocurrency market / blockchain time series | none classical (QVR variants) | F1 / anomaly score / temporal windows | Works on real QPU; error mitigation cuts score error by up to 14% | yes |
| Corli et al. 2025 [10.1016/j.future.2024.107632] | Future Generation Computer Systems (Q1) | review: QML algorithms for anomaly detection | - / - | - | - | - / - | Taxonomy + hardware resource estimates | yes |
| Frehner et al. 2025 [10.1007/s42484-025-00285-1] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | Quantum autoencoder for time-series AD | n.r. / simulator + real hardware | UCR-style time-series benchmarks | classical deep AEs | F1/AUC / temporal series | QAE beats classical AEs with 60-230x fewer params; hardware on par | yes |
| Huot et al. 2024 [10.1109/access.2024.3496901] | IEEE Access (Q1) | Quantum autoencoder (QAE-FD) | n.r. / simulator | credit-card (ULB/European) | literature models (not re-tuned) | G-mean 0.946, AUC 0.947 / random | Claims superior to existing models | no |
| Oh et al. 2024 [10.1088/2632-2153/ad6be8] | Machine Learning: Science and Technology (Q1) | Quantum support vector data description (QSVDD) | small (log-param scaling) / simulator | MNIST, Fashion-MNIST, credit-card fraud | quantum AE, deep SVDD | AUC / random | QSVDD > QAE and deep SVDD under similar training | yes |
| Tudisco et al. 2024 [10.1109/access.2024.3432312] | IEEE Access (Q1) | Variational quantum circuit classifier | n.r. (PCA) / simulator | Intesa Sanpaolo real transactions (500k x 15, PCA reduced) | LR, RF, XGBoost, SVM, NN (equal terms) | Recall / random subsample | Better recall than classical on reduced set; preliminary | no |
| Kukliansky et al. 2024 [10.1109/tqe.2024.3359574] | IEEE Transactions on Quantum Engineering (Q1) | Multi-layer QNN classifier | small (IonQ Aria-1) / IonQ Aria-1 real hardware + simulator | NF-UNSW-NB15 | classical (RF mentioned) | F1 0.86 on hardware / random | Feasible on trapped-ion hardware; certainty factor proposed | yes |
| Wang et al. 2022 [10.1109/access.2022.3190897] | IEEE Access (Q1) | SVM trained with quantum annealing (D-Wave) + feature selection | annealer / D-Wave annealer | Israel credit-card; bank-loan time series | 12 classical ML methods | Accuracy, speed / time series for loan data | QA-SVM best on bank loan (highly imbalanced); similar on credit card | no |
| Herr et al. 2021 [10.1088/2058-9565/ac0d4d] | Quantum Science and Technology (Q1) | Hybrid quantum-classical Wasserstein GAN (AnoGAN) | 9 / simulator | credit-card fraud (Kaggle ULB) | classical WGAN / AnoGAN | F1 / random | On par with classical in F1 | yes |
| Weinberg et al. 2026 [10.1007/s42484-026-00418-0] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | review/mapping framework: QML vs ML for financial crime incl. crypto | - / - | - | - | - / - | Conceptual feasibility map; no experiments | yes |
| Doosti et al. 2026 [10.1088/2632-2153/ae51df] | Machine Learning: Science and Technology (Q1) | review: QML for finance (fraud, credit, risk) | - / - | - | - | - / - | Overview of QSVM/VQC/QNN/QGNN for finance | yes |
| Danasabe et al. 2026 [10.1109/tqe.2026.3674396] | IEEE Transactions on Quantum Engineering (Q1) | Amplitude encoding + shallow VQC + TabNet (QATNet) | <=6 / simulator + FakeNairobi noise | OD-IDS2022, CIC-IDS2018 | PCA-TabNet, amplitude-only | Acc, macro-F1, AUROC / random | Outperforms PCA-TabNet ablations | no |
| Araz et al. 2026 [10.1007/s42484-026-00404-6] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | Quantum autoencoder; embedding study | 2-3 / simulator | credit-card (ULB) + others | classical AE (n.r.) | AUC / random | Embedding choice strongly drives QAE AD performance | yes |
| Acampora et al. 2026 [10.1016/j.asoc.2026.115664] | Applied Soft Computing (Q1) | Evolutionary-tailored quantum kernels | n.r. / simulator | SWaT industrial testbed | classical kernels (n.r.) | n.r. / n.r. | Viability shown; not downloaded | no |
| Durgut et al. 2025 [10.3390/app15074037] | Applied Sciences (Q2) | Hybrid quantum-classical DNN (2- and 4-qubit layers) | 2,4 / simulator | SmartBugs Wild (Solidity contracts, TF-IDF) | classical DNN + literature | Acc, F1 / random | F1 0.80-0.97; better than literature baselines (not re-tuned) | yes |
| Sridhar et al. 2025 [10.3390/e27090933] | Entropy (Q2) | QNN, QSVM, VQC, QRF | 2+ / simulator | Smart-contract vulnerability datasets + SolidiFI | classical ML (grid search mentioned) | Acc, McNemar test / random + several partitions | QNN best QML at 82.4% accuracy | yes |
| Aparcana-Tasayco et al. 2025 [10.1140/epjqt/s40507-025-00414-6] | EPJ Quantum Technology (Q1) | systematic review: ML/QML anomaly detection for IoT | - / - | - | - | - / - | QML promising but immature; scalability gaps | no |
| Das et al. 2025 [10.1109/tcss.2025.3568618] | IEEE Transactions on Computational Socia (Q1) | Quantum feature deep NN (QFDNN) | 3-12 / simulator + 6 noise models | credit-card fraud; loan eligibility | classical ML (RF etc.) | Accuracy 82.2% / random | Competitive, noise-robust; not clearly above tuned classical | yes |
| Li et al. 2025 [10.3390/e27090906] | Entropy (Q2) | Hybrid quantum RNN + self-attention (VQC with re-uploading) | 2-6 / simulator + noise | public fraud datasets | conventional models | Accuracy 0.972 / random + SMOTE | +2.4% accuracy over conventional | yes |
| Innan et al. 2025 [10.1109/qsw67625.2025.00015] | 2025 IEEE International Conference on Qu (IEEE QSW 2025 (IEEE conf, Scopus-indexed)) | Quantum federated neural network | 4 / simulator + noise | financial fraud dataset | n.r. | precision >95%, accuracy / random | Robust under noise; no tuned classical baseline | yes |
| Sawaika et al. 2025 [10.1109/qce65121.2025.00175] | 2025 IEEE International Conference on Qu (IEEE QCE 2025 (IEEE conf, Scopus-indexed)) | Federated quantum LSTM + FedRansel | 5-9 / simulator | card fraud (Kaggle) | conventional LSTM/DL | AUC etc. / random | ~5% gain over conventional | yes |
| Lancellotti et al. 2025 [10.1109/qai63978.2025.00014] | 2025 IEEE International Conference on Qu (IEEE QAI 2025 (IEEE conf)) | Quantum PCA anomaly detection (fault-tolerant circuit + resource estimate) | resource estimate / none (resource analysis) | financial fraud ~1e6 x 20 | classical PCA anomaly detection (complexity) | circuit depth, T-count / - | Exponential speed-up in depth claimed; no empirical accuracy | no |
| Kumar et al. 2025 [10.1016/j.jnca.2024.104072] | Journal of Network and Computer Applicat (Q1) | QSVM IDS for IoT (QuIDS) | n.r. / simulator (n.r.) | IoT IDS datasets | classical SVM etc. | n.r. / n.r. | Abstract unavailable; not downloaded | no |
| Rajkumar et al. 2025 [10.1016/j.jpdc.2025.105133] | Journal of Parallel and Distributed Comp (Q1) | QNN + SHAP feature selection | n.r. / IonQ hardware | IoT IDS dataset | n.r. | n.r. / n.r. | Abstract unavailable; not downloaded | no |
| Sheoran et al. 2025 [10.1038/s41598-025-28412-9] | Scientific Reports (Q1) | QSVM, QkNN, VQC vs 5 classical | up to 8 / simulator | 5 UCI datasets (non-security) | DT, kNN, RF, LR, SVM (grid search) | Acc, F1 / random + noise/imbalance injection | LR best overall; QSVM robust to noise/imbalance | yes |
| Hdaib et al. 2024 [10.1007/s42484-024-00163-2] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | QAE + quantum OCSVM / QRF / QkNN | n.r. / simulator | network & IoT flow benchmarks | n.r. | Accuracy / random | QAE+QkNN best among quantum frameworks | no |
| Salek et al. 2023 [10.1109/access.2023.3304331] | IEEE Access (Q1) | Classical NN + quantum RBM (D-Wave) | annealer / D-Wave quantum annealer | CAN-bus fuzzy attack dataset | classical-only NN+RBM | Accuracy, recall / n.r. | Hybrid 97-98% vs classical 87-95% accuracy | yes |
| Kalinin et al. 2022 [10.1007/s11416-022-00435-0] | Journal of Computer Virology and Hacking (Q2) | QSVM, QCNN | n.r. / simulator | own network-traffic dataset | conventional ML (untuned) | Accuracy 98% / n.r. | Similar accuracy, claimed 2x faster | no |
| Sakhnenko et al. 2022 [10.1007/s42484-022-00075-z] | Quantum Machine Intelligence (Q1 (QMI, approx.)) | Hybrid classical-quantum autoencoder | few (1-4 qubit blocks) / simulator | image/tabular anomaly benchmarks | classical AE | F1 / random | HAE comparable/better than classical AE on some datasets | yes |
| Murugaraj et al. 2026 [10.1016/j.dsm.2026.01.001] | Data Science and Management (Q1 (approx.)) | systematic review: classical vs quantum ML in finance | - / - | - | - | - / - | Suitability framework for QML in finance | no |
| Bhuvaneswari et al. 2026 [10.1007/s11416-026-00633-0] | Journal of Computer Virology and Hacking (Q2) | Hybrid quantum-classical phishing website detector | n.r. / n.r. | phishing URL datasets | n.r. | n.r. / n.r. | Not downloaded; web phishing (not blockchain) | no |
| Ngo et al. 2026 [10.1109/tsg.2026.3705645] | IEEE Transactions on Smart Grid (Q1) | Partitioned QNN (QUPID) | n.r. / n.r. | smart-grid measurements | n.r. | n.r. / n.r. | Not downloaded | no |
| Nagarjun et al. 2025 [10.1038/s41598-025-22408-1] | Scientific Reports (Q1) | Quantum-inspired VAE (classical) inside Ethereum/GNN/transformer security stack | none (quantum-inspired) / classical only | CICIDS2017, Elliptic, others | various DL (tuning n.r.) | Acc/detection rate / n.r. | Claims 92% zero-day detection; not genuine QML | yes |
| Atban et al. 2025 [10.1140/epjs/s11734-025-01703-y] | The European Physical Journal Special To (Q2) | VQC + PSO/ACO/ASO feature selection | n.r. / simulator | European cardholder (ULB) | K-best + VQC variants (no tuned GBDT) | Accuracy 94.5% / random + SMOTE-ENN | PSO+VQC best accuracy; no tuned classical comparison | no |
| Sasikala et al. 2025 [10.1007/s10614-025-11127-4] | Computational Economics (Q2) | Hybrid QML framework (TransGuard-QNet) + LP optimization | n.r. / simulator (n.r.) | financial transactions | n.r. | n.r. / n.r. | Abstract unavailable; not downloaded | no |
| Innan et al. 2025 [10.1109/qai63978.2025.00073] | 2025 IEEE International Conference on Qu (IEEE QAI 2025 (IEEE conf)) | Automated quantum circuit screening for VQC | n.r. / simulator | credit-card fraud | n.r. | n.r. / n.r. | Abstract unavailable; not downloaded | yes |
| Stein et al. 2024 [10.5220/0012326100003636] | Proceedings of the 16th International Co (ICAART 2024 (SCITEPRESS, Scopus-indexed, CORE B)) | Quantum Boltzmann machine (annealing) unsupervised | annealer / D-Wave + simulation | synthetic EDR dataset | RBM | F1 / - | QBM beats RBM in special cases; hardware needs more QPU time | yes |
| Elsedimy et al. 2024 [10.1007/s10586-024-04458-8] | Cluster Computing (Q1 (approx.)) | QSVM + improved grey wolf optimizer | n.r. / simulator | IoT IDS benchmarks | recent detection models | Acc, F1, ROC / n.r. | Better than compared models (not re-tuned) | no |
| Kim et al. 2024 [10.1038/s41598-024-78389-0] | Scientific Reports (Q1) | QNN with angle embedding + outlier analysis (min-entropy, fidelity) | 4 / simulator | own DDoS traffic dataset | AMM-CNN, ANN | Accuracy 99.87% / n.r. | Outperforms CNN/ANN (untuned) | yes |
| Gong et al. 2024 [10.1007/s11227-024-05919-y] | The Journal of Supercomputing (Q2) | Variational quantum CNN for NIDS | n.r. / simulator (n.r.) | IDS benchmarks | n.r. | n.r. / n.r. | Not downloaded | no |
| Wang et al. 2023 [10.3390/e25030427] | Entropy (Q2) | Quantum-classical hybrid DNN (VQC) for image AD | n.r. / simulator | MNIST/CIFAR-type image AD benchmarks | classical counterpart with same #params | AUC / one-class protocol | Hybrid >= classical at equal parameter count | yes |
| Gong et al. 2022 [10.1007/s11227-022-04542-z] | The Journal of Supercomputing (Q2) | Variational QNN for network attack detection | n.r. / simulator | KDD-style IDS data | classical NN (n.r.) | Accuracy / n.r. | Abstract unavailable; not downloaded | no |
| Ngairangbam et al. 2022 [10.1103/physrevd.105.095004] | Physical Review D (Q1) | Quantum autoencoder (VQC) | 2-4 / simulator + IBM hardware | LHC ttbar vs heavy Higgs | classical AE same inputs | AUC / - | QAE beats classical AE, reproducible on hardware | yes |

## Classical comparators (included; abstract-level extraction)

| Study | Venue (rank) | Technique | Data | Key result (abstract-level) | DL |
|---|---|---|---|---|---|
| Wu et al. 2027 [10.1016/j.eswa.2026.133528] | Expert Systems with Applications (Q1) | Label-enhanced time-aware GNN | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Feng et al. 2027 [10.1016/j.eswa.2026.133574] | Expert Systems with Applications (Q1) | Flow-aware GNN-transformer | blockchain fraud | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Chen et al. 2026 [10.1109/tifs.2026.3683272] | IEEE Transactions on Information Forensi (Q1) | Higher-order topology (EPSD-HOT) | Ethereum phishing | Avg AUC-ROC 0.997 over ten subgraphs; +0.018 to +0.166 vs baselines (abstract) | no |
| Miao et al. 2026 [10.1109/tifs.2026.3674425] | IEEE Transactions on Information Forensi (Q1) | Gradient-aware dynamic window graph | Ethereum (privacy-preserving) | reports improvement over its baselines (details not extracted; abstract-level screening) | yes |
| Alsunaidi et al. 2026 [10.1016/j.bcra.2026.100506] | Blockchain: Research and Applications (Q1 (approx.)) | Tree-based ensembles (tuned) | Ethereum phishing transactions | Gradient Boosting MCC 0.974; CatBoost ~1.54 us/tx inference (abstract) | no |
| Li et al. 2026 [10.1109/tifs.2025.3646027] | IEEE Transactions on Information Forensi (Q1) | ScamSweeper transaction analysis | Web3 scams (Ethereum) | reports improvement over its baselines (details not extracted; abstract-level screening) | yes |
| Li et al. 2026 [10.1016/j.patcog.2026.114343] | Pattern Recognition (Q1) | Dynamic GNN with anonymous walks | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Yan et al. 2026 [10.1145/3812797] | ACM Transactions on Privacy and Security (Q1 (ACM TOPS)) | Graph contrastive multi-dimensional fusion | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Crisostomo et al. 2026 [10.1016/j.bcra.2026.100469] | Blockchain: Research and Applications (Q1 (approx.)) | review: ML for Ethereum fraud | - | 2026 review | no |
| Lin et al. 2026 [10.1038/s41598-025-23901-3] | Scientific Reports (Q1) | Wavelet-temporal graph transformer | Elliptic Bitcoin | reports improvement over its baselines (details not extracted; abstract-level screening) | yes |
| Kang et al. 2026 [10.1016/j.dss.2026.114753] | Decision Support Systems (Q1) | Transaction representation learning (TRACE) | large-scale Ethereum phishing, limited labels | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Ye et al. 2026 [10.1016/j.knosys.2025.114895] | Knowledge-Based Systems (Q1) | Temporally evolving graph sequences (GraphSeqGuard) | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Ye et al. 2026 [10.1016/j.eswa.2026.131101] | Expert Systems with Applications (Q1) | Hypergraph sequence learning + LLM | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Liu et al. 2026 [10.1016/j.eswa.2026.132189] | Expert Systems with Applications (Q1) | Multi-view contrastive learning on higher-order networks | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Sun et al. 2025 [10.1016/j.inffus.2025.103074] | Information Fusion (Q1) | Transaction language model + graph representation fusion | Ethereum fraud | reports improvement over its baselines (details not extracted; abstract-level screening) | yes |
| Huang et al. 2025 [10.1109/tifs.2025.3589015] | IEEE Transactions on Information Forensi (Q1) | Structure-aware Mamba (SAMamba) | Ethereum fraud | Outperforms SOTA GNNs (1-WL limit) on real Ethereum data (abstract) | no |
| Liu et al. 2025 [10.1109/tifs.2025.3637670] | IEEE Transactions on Information Forensi (Q1) | Heterogeneous temporal graph (Trans2Graph) | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Du et al. 2025 [10.1109/tifs.2025.3612194] | IEEE Transactions on Information Forensi (Q1) | Dynamic graph, class-incremental learning | Ethereum malicious accounts | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Ghosh et al. 2025 [10.1016/j.bcra.2025.100424] | Blockchain: Research and Applications (Q1 (approx.)) | systematic review + empirical insights: Ethereum phishing | - | SLR of 90 studies 2020-2024; three-fold taxonomy (abstract) | no |
| Che et al. 2025 [10.1109/tifs.2025.3565130] | IEEE Transactions on Information Forensi (Q1) | Cross-platform interaction feature learning | multi-chain malicious accounts | Outperforms SOTA in four scenarios (abstract) | no |
| Sui et al. 2025 [10.1016/j.eswa.2025.128227] | Expert Systems with Applications (Q1) | Graph contrastive learning (EPAD) | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Kang et al. 2025 [10.1016/j.ins.2025.122534] | Information Sciences (Q1) | Transformer with random traversal (FORTRESS) | Ethereum fraud | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Yi et al. 2025 [10.1109/tifs.2025.3628110] | IEEE Transactions on Information Forensi (Q1) | Anomaly detection on private transactions | privacy blockchain | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Asiri et al. 2025 [10.1038/s41598-025-95672-w] | Scientific Reports (Q1) | GCN | Elliptic Bitcoin | GCN AUC 0.944 on Elliptic, better than Weber et al. (abstract) | yes |
| Chen et al. 2025 [10.1002/aisy.202400898] | Advanced Intelligent Systems (Q1) | Multi-distance spatial-temporal GNN | blockchain transactions | Elliptic: +1.5% AUC-ROC, +2.9% AUC-PR over SOTA (abstract) | no |
| Chen et al. 2025 [10.1007/s10115-025-02494-3] | Knowledge and Information Systems (Q2) | Local+global variational graph autoencoder | crypto money laundering (Elliptic) | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Cheng et al. 2025 [10.1007/s11704-024-40474-y] | Frontiers of Computer Science (Q1 (approx.)) | review: GNN for financial fraud | - | GNN taxonomy for fraud | yes |
| Zhang et al. 2024 [10.1109/tsc.2024.3411449] | IEEE Transactions on Services Computing (Q1) | Temporally evolving GNN (GrabPhisher) | Ethereum phishing | Recall 95%, F1 88%; beats prior SOTA (abstract) | no |
| Liu et al. 2024 [10.1109/tifs.2024.3359000] | IEEE Transactions on Information Forensi (Q1) | Graph analysis of phishing gangs | Ethereum | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Hasan et al. 2024 [10.1016/j.bcra.2024.100207] | Blockchain: Research and Applications (Q1 (approx.)) | ML classifiers + XAI | blockchain transactions | XGBCLUS sampling + ensembles beat single tree models (abstract) | no |
| Lo et al. 2023 [10.1007/s10489-023-04504-9] | Applied Intelligence (Q2 (approx.)) | Self-supervised GNN (DGI) embeddings + RF | Elliptic Bitcoin | reports improvement over its baselines (details not extracted; abstract-level screening) | yes |
| Pocher et al. 2023 [10.1007/s12525-023-00654-3] | Electronic Markets (Q1) | Supervised ML (RF etc.) for AML/CFT | Bitcoin (Elliptic) | GCN outperforms classic approaches; GAT applied to Bitcoin anomalies (abstract) | yes |
| Wang et al. 2023 [10.1016/j.ipm.2023.103412] | Information Processing & Management (Q1) | Temporal graph attention network | Ethereum phishing | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Aziz et al. 2022 [10.1007/s41870-022-00864-6] | International Journal of Information Tec (Q2 (approx.)) | LightGBM | Ethereum fraud accounts (Kaggle) | reports improvement over its baselines (details not extracted; abstract-level screening) | no |
| Kabla et al. 2022 [10.1109/access.2022.3220780] | IEEE Access (Q1) | ML pipeline (Eth-PSD) | Ethereum phishing transactions | Accuracy 98.11%, FPR 0.01 (abstract) | no |
| Al-Hashedi et al. 2021 [10.1016/j.cosrev.2021.100402] | Computer Science Review (Q1) | review: data mining for financial fraud 2009-2019 | - | Classical baseline landscape | no |

## Excluded but notable (E2 arXiv-only, E3)

| Study | Why excluded | Note |
|---|---|---|
| Guddanti, Ray, Kumavat, Prabhakar 2026, arXiv:2607.12828 | E2 | Ethereum phishing; QSVM/VQC + QRAC on IBM Heron (ibm_kingston), 2–3 qubits; QML < GCN, QSVM lowest FN; ensemble with GCN helps. PDF downloaded. |
| Ray et al. 2022, arXiv:2211.00004 | E2 | Ethereum phishing; classical ensemble of QSVM/VQC; 12k test nodes on IBM hardware. PDF downloaded. |
| Cardaioli et al. 2025 (FD4QC), arXiv:2507.19402 | E2 | IBM AML; RF F1 0.87 >> QSVM/VQC/HQNN (4 qubits). PDF downloaded. |
| Chaves et al. 2026, arXiv:2603.06473 | E2 | MoE hybrid QML + XGBoost: AP 0.793 vs XGBoost 0.770 (overlapping SD). PDF downloaded. |
| Kölle et al. 2024, arXiv:2407.20753 | E2 | Linear-time quantum OC-SVM. PDF downloaded; check for a published version. |
| Innan et al. 2023, Int. J. Quantum Inf. | E3 (approx. Q3) | Highly cited QML fraud comparison (QSVC best); no tuned classical baseline. PDF downloaded. |
| FedQ-Fraud (ACM MobiHoc 2025) | E4 | Quantum used only for QKD, not learning. |
