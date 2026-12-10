# Ringkasan paper EC4 terunduh, gelombang kedua (SLR v4)

Sepuluh paper yang di v3 masih tercatat EC4, lalu full text-nya (atau salinan yang paling dekat) berhasil diunduh ke folder `yang-blm-terunduh-yang-sudah-terunduh/`. Semua dibaca penuh pada 27 Nov 2026 dengan aturan v3: IC1–IC4 dan EC1–EC6, angka dikode dari tabel (bukan dari klaim penulis), dan definisi *matched* sama (famili model, fitur, split, dan tuning yang sebanding). Coding lengkapnya ada di `coding-v4.json`. "Tidak disebutkan" berarti paper tidak melaporkannya.

Hasil singkat: 5 masuk (S003, S076, S221, S072, S229; S038 menjadi yang keenam hanya jika preprint diterima sebagai pengganti), 4 keluar (S234 dan S017 lewat EC5, S086 dan S152 lewat EC6). Rekomendasi untuk S038: tetap EC4.

## Ikhtisar

| SID | Penulis, tahun | Judul | Keputusan | Penilaian |
|---|---|---|---|---|
| S003 | Ouadrassi dkk. 2026 | Toward Quantum-Safe Permissioned Blockchains: Evaluating Hybrid ML-DSA-65/ECDSA Signatures on Hyperledger Fabric | Masuk, ledger, RQ1 | Bagus |
| S076 | Hu & Lin 2025 | A Prototype for Post-Quantum Cryptographic Migration in Hyperledger Fabric | Masuk, ledger, RQ1 | Lemah sampai cukup |
| S038 | Ray dkk. 2022 (preprint) | Classical ensemble of Quantum-classical ML algorithms for Phishing detection in Ethereum transaction networks | Tetap EC4 (preprint bukan studi yang sama) | Cukup sebagai latar |
| S221 | Kalinin & Krundyshev 2022 | Security intrusion detection using quantum machine learning techniques | Masuk, siber, RQ3 | Lemah |
| S072 | Tokgoz & Mosaiyebzadeh 2026 | Conventional and Quantum Feature Selection and Federated Learning Applications for Anomaly Detection in IoT Healthcare Networks | Masuk, siber, RQ3 | Cukup |
| S229 | Ngo dkk. 2026 | QUPID: A Partitioned Quantum Neural Network for Anomaly Detection in Smart Grid | Masuk, siber, RQ3 | Lemah sampai cukup |
| S234 | Rosales Ventocilla dkk. 2026 | Comparative Analysis Between Classical CNNs and Quantum Convolutional Neural Networks for Cacao Pod Disease Classification | Keluar, EC5 | – |
| S017 | Caleb & Pushparaj 2026 | Empirical Evidence of Quantum Kernel Concentration in Few-Shot Keyword Spotting | Keluar, EC5 | – |
| S086 | Liu dkk. 2025 | Rotation- and Permutation-Equivariant Quantum Graph Neural Network for 3D Graph Data | Keluar, EC6 | – |
| S152 | Yu dkk. 2026 (preprint GQWformer) | Enhancing graph learning with quantum structural encoding | Keluar, EC6 | – |

Penilaian: **bagus** berarti desain dan perbandingannya bisa dipegang; **cukup** berarti dapat dikutip dengan catatan; **lemah** berarti angkanya tidak bisa dijadikan bukti keunggulan kuantum.

## Migrasi ledger (RQ1)

### S003 · Ouadrassi dkk. 2026: Toward Quantum-Safe Permissioned Blockchains: Evaluating Hybrid ML-DSA-65/ECDSA Signatures on Hyperledger Fabric

*IEEE Access*, vol. 14, hlm. 146672–146703 · DOI [10.1109/ACCESS.2026.3735938](https://doi.org/10.1109/ACCESS.2026.3735938) · [pdf](yang-blm-terunduh-yang-sudah-terunduh/Toward_Quantum-Safe_Permissioned_Blockchains_Hybrid_ML-DSA-65_ECDSA_Hyperledger_Fabric.pdf)

**Ringkasan.** Paper ini menambahkan signature ML-DSA-65 di lapisan aplikasi Hyperledger Fabric melalui microservice penandatangan eksternal, sementara identitas MSP/X.509, endorsement, TLS, dan signature blok tetap ECDSA P-256. Signature dan public key ML-DSA-65 disimpan di ledger sebagai bukti kriptografis, dan chaincode memelihara registry kunci PQC per organisasi. Evaluasinya dilakukan pada jaringan Fabric 2.5.13 dengan uji statistik yang rapi. Hasilnya: throughput dan latensi tidak berbeda signifikan, dan biaya utamanya ada di ukuran blok (1,43× terhadap baseline ECDSA aplikasi yang setara).

| Aspek | Isi |
|---|---|
| Tujuan | Mengukur biaya sistem dari jalur migrasi bertahap ke PQC di Fabric tanpa mengubah binary inti Fabric. |
| Metode | Bukan QML. Microservice FastAPI + liboqs-python (ML-DSA-65); chaincode Go sebagai CaaS. Chaincode memeriksa pengikatan MSP ke kunci PQC dan status kunci, tetapi tidak memverifikasi signature ML-DSA-65; verifikasi dilakukan off-chain oleh klien atau auditor. Hyperledger Caliper; Welch t-test, Cohen's d, dan TOST eksploratif ±10%. |
| Dataset | Testbed: 2 organisasi, 4 peer, 3 orderer Raft, CouchDB, semuanya di satu host (Docker bridge). Enam skenario: S1/S2 n = 30, stress S3/S4 n = 5, payload S5 n = 9–10, sumber daya S6 n = 5; ditambah analisis 478 dan 576 blok, uji ML-DSA-44/65/87, dan uji dua instans signer. |
| Baseline | ECDSA "latency-matched": panggilan ke microservice PQC diganti delay sintetis 2,44 ms dan tidak ada signature ECDSA aplikasi yang disimpan. Untuk perbandingan penyimpanan ada kontrol tambahan ECDSA P-256 di lapisan aplikasi (505 transaksi). |
| Metrik | TPS, latensi rata-rata/maks/min, kegagalan, CPU dan memori kontainer, ukuran blok. |
| Hasil | S1 CreateDocument: 31,55 vs 30,52 TPS (p = 0,366), latensi 6,244 vs 6,381 s (p = 0,816). S2 SignDocument: 18,76 vs 18,51 TPS (p = 0,620), latensi 1,591 vs 1,593 s. Stress, payload 1 KB/10 KB, CPU, dan memori tidak signifikan. Blok aktif 43.551 B vs 30.479 B (1,43×; 1,48× terhadap baseline latency-matched); artefak ML-DSA 7.016 karakter vs 336 untuk ECDSA (20,9×). Signing ML-DSA-65 0,226 ms (liboqs, 522× lebih cepat dari dilithium-py). |
| Penilaian | **Bagus** untuk pertanyaan biaya performa. Desain statistiknya jelas, batas klaim disebut terus terang (TOST tidak mendukung ekuivalensi latensi), dan paket replikasi ada di Zenodo. Batasnya: satu host fisik, baseline ECDSA berupa delay sintetis, dan signature PQ hanya disimpan, tidak diverifikasi on-chain. |
| Keterbatasan | Tidak ada latensi WAN. "Hybrid" di sini berarti dua signature di dua lapisan, bukan satu skema hybrid gabungan. Idemix tidak dibahas. |
| Relevansi untuk SLR | RQ1, famili *Migration of ledgers* bersama PQFabric (R011). Untuk SPE-GRK, paper ini memberi bentuk jejak yang konkret: setiap record membawa signature ML-DSA dan public key di samping endorsement ECDSA, ditambah registry kunci dengan status. Detektor sesudah defect bisa memakai ketidakcocokan antara keduanya. Karena identitas native tetap ECDSA, defect pada ECDSA tetap memungkinkan penyerang menulis record. |

**Detail penting.**

- Batas verifikasi (hlm. 146684): chaincode menolak kunci yang tidak terdaftar atau tidak aktif, tetapi tidak menjalankan algoritma verifikasi ML-DSA. Record dengan artefak PQ yang salah tetap bisa masuk ledger selama pengikatan kuncinya cocok.
- Dua rasio penyimpanan dipakai di tempat berbeda: abstrak memakai 1,43×, sedangkan bagian ringkasan hasil dan diskusi masih menyebut 1,48× sebagai satu-satunya perbedaan yang berarti.
- Model estimasi ukuran blok (dua transaksi per blok) cocok dengan pengukuran ML-DSA-65 dalam 0,4%; angka ML-DSA-44 dan -87 hanya estimasi model.

### S076 · Hu & Lin 2025: A Prototype for Post-Quantum Cryptographic Migration in Hyperledger Fabric

*Proc. IEEE ICBC 2025* (short paper, 2 hlm.) · DOI [10.1109/ICBC64466.2025.11114457](https://doi.org/10.1109/ICBC64466.2025.11114457) · [pdf](yang-blm-terunduh-yang-sudah-terunduh/A_Prototype_for_Post-Quantum_Cryptographic_Migration_in_Hyperledger_Fabric.pdf)

**Ringkasan.** Paper pendek ini memasang signature hybrid Ed448 + Dilithium3 (skema `eddilithium3` dari pustaka cfgo milik Cloudflare) langsung ke BCCSP, cryptogen, dan TLS Fabric v3.0, lalu mengukur TPS dan penyimpanan pada konsensus ZFT, CFT, dan BFT. Berbeda dengan S003, di sini identitas native, transaksi, dan TLS antar-node ikut memakai signature hybrid. TPS turun 10–26%, sedangkan penyimpanan naik kira-kira sembilan kali lipat.

| Aspek | Isi |
|---|---|
| Tujuan | Memperbarui PQFabric (berbasis Fabric 1.4, tanpa PQ TLS dan BFT) ke Fabric v3.0. |
| Metode | Bukan QML. Dukungan kunci `eddilithium3` ditambahkan ke crypto/x509 cfgo, BCCSP, cryptogen, serta TLS HTTPS dan gRPC. |
| Dataset | 4 orderer, 1 CA, 3 peer, masing-masing di VM terpisah (Xeon Gold 2,6 GHz, 32 GB); 100 transaksi pembuatan aset per benchmark. |
| Baseline | ECDSA P-256 pada topologi dan konsensus yang sama. |
| Metrik | TPS, penyimpanan peer dan orderer (MB). |
| Hasil | TPS hybrid vs ECDSA: ZFT 98 vs 121 (−19%), CFT 94 vs 105 (−10%), BFT 70 vs 94 (−26%). Penyimpanan orderer 3.180 vs 328 MB (+870%), 3.184 vs 328 (+871%), 6.204 vs 644 (+863%); penyimpanan peer 3.208 vs 356 MB dan seterusnya (sekitar +800%). Penulis menyarankan CFT. |
| Penilaian | **Lemah sampai cukup.** Implementasinya relevan karena menyentuh lapisan native, termasuk konsensus BFT, tetapi pengukurannya satu kali jalan tanpa variasi atau uji statistik, dengan 100 transaksi saja. |
| Keterbatasan | Tidak ada analisis keamanan, tidak ada Idemix. Salinan yang diunduh adalah naskah penulis (dibuat dari Word, 26 Mar 2025, tanpa header IEEE), bukan versi terbitan; isinya tampak lengkap (teks, Tabel I, referensi [1]–[5]). |
| Relevansi untuk SLR | RQ1, famili *Migration of ledgers*. Melengkapi S003: satu memindahkan identitas native ke hybrid, yang lain hanya menambah lapisan aplikasi. Jejak yang bisa diturunkan: setelah cut-over, record atau sertifikat yang masih bersignature ECDSA saja menjadi anomali. |

**Detail penting.**

- Persentase penyimpanan di teks (863–871%) hanya cocok dengan kolom orderer; kolom peer naik sekitar 792–801%.
- Header Tabel I menulis "TPS (ms)", kesalahan satuan.
- CSV v3 hanya mencantumkan Jen-Wei Hu; PDF mencantumkan Jen-Wei Hu dan Zhong-Yi Lin. CSV juga menulis skema sebagai "ECDSA P-256 + PQ hybrid", padahal hybrid-nya Ed448 + Dilithium3.
- Gambar 1 memuat adapter "Agility/Observability/PQC migration" dengan antarmuka `metrics()`, tetapi bagian ini tidak dievaluasi.

## QML pada data ledger (RQ2)

### S038 · Ray dkk. 2022 (preprint): Classical ensemble of Quantum-classical ML algorithms for Phishing detection in Ethereum transaction networks

arXiv:2211.00004v1 (tidak melalui peer review) · target terbitan: *IEEE QCE 2023*, "Improving phishing detection in Ethereum transaction network using Quantum Machine Learning", DOI [10.1109/qce57702.2023.00125](https://doi.org/10.1109/qce57702.2023.00125) (belum didapat) · [pdf](yang-blm-terunduh-yang-sudah-terunduh/Improving_phishing_detection_in_Ethereum_transaction_network_using_Quantum_Machine_Learning_PREPRINT-arXiv-2211.00004.pdf)

**Ringkasan.** Preprint dari IBM Research India ini membandingkan QSVM (quantum kernel dan versi QUBO di D-Wave), VQC dengan 19 ansatz, dan ensemble stacking/bagging dengan model klasik untuk deteksi akun phishing di graf transaksi Ethereum. Pada split yang sama (latih 160 phishing + 160 non-phishing, uji 1.000 + 10.000), GCN klasik paling baik (macro F1 0,87); ensemble terbaik yang memuat QSVM hanya menyamai GCN. Penilaian kesetaraan: preprint ini satu kelompok dan satu dataset dengan paper QCE 2023, tetapi isi utama paper QCE menurut abstraknya, yaitu encoding QRAC bertingkat (+13% VQC, +3% QSVM terhadap ZZ), tidak ada di preprint. Konten QRAC muncul di arXiv 2607.12828 (Juli 2026, dengan uji di IBM Heron), yang tampaknya versi lanjutan. Jadi preprint 2022 adalah pendahulu, belum tentu studi yang sama.

| Aspek | Isi |
|---|---|
| Tujuan | Menguji QSVM, VQC, dan ensemble kuantum-klasik untuk phishing di Ethereum, serta hubungan expressibility/entangling capability ansatz dengan performa. |
| Metode | Feature map amplitude, Z, dan ZZ; VQC 19 ansatz × 3 feature map × 1–2 layer (COBYLA, maxiter 100), rata-rata 5 run di statevector simulator; QSVM_dwave = dual SVM kernel RBF dalam bentuk QUBO; stacking dua dan tiga tingkat, bagging lima model. |
| Dataset | Crawl Etherscan: sekitar 3 juta node, 1.165 phishing (0,039%); 7 fitur statistik node (degree masuk/keluar/total, strength masuk/keluar/total, jumlah tetangga). |
| Baseline | SVM (RBF), LightGBM, GCN pada graf penuh (sekitar 8 ribu epoch, 17 jam). Tuning klasik tidak dijelaskan. |
| Metrik | Macro precision, recall, F1; F1 kelas phishing; jumlah false positive. |
| Hasil | Macro F1: GCN 0,87; LGBM 0,76; SVM-RBF 0,73; QSVM_dwave 0,76; QSVM_qiskit 0,66; VQC 0,55. Ensemble GCN + LGBM + QSVM_qiskit (meta LR) 0,87. Hardware: VQC 0,67 (simulator) turun ke 0,61 (ibmq_belem, 5 qubit) dan 0,64 (ibmq_geneva, 27 qubit); VQC + LGBM sekitar 0,85; QSVM_dwave di D-Wave 0,78 sama persis dengan classical annealing. Korelasi F1 dengan entangling capability −0,92 sampai −0,94. |
| Penilaian | **Cukup sebagai latar.** Satu-satunya QML pada fitur graf transaksi Ethereum yang kita pegang teksnya, dengan hardware IBM dan D-Wave. Angkanya menunjukkan klasik lebih baik, dan "keunggulan" QSVM_dwave atas SVM tidak berasal dari kuantum karena classical annealing memberi angka yang sama. |
| Keterbatasan | Preprint, bukan versi peer-reviewed. Definisi false positive terbalik (phishing yang dilabeli non-phishing), dan klaim "false positive paling sedikit" untuk QSVM tidak cocok dengan macro precision-nya yang rendah. QSVM_dwave 0,76 di Gambar 5 tetapi 0,78 di Tabel 2. |
| Relevansi untuk SLR | Rekomendasi: tetap EC4 (versi QCE tidak didapat; preprint terkena EC2 dan tidak memuat kontribusi QRAC). Jika tim menerimanya sebagai pengganti: ledger, RQ2, *Cl.*, partially matched, hardware; jumlah QML pada data ledger menjadi 5 dan studi hardware menjadi 11. |

**Detail penting.**

- Klasik diberi data 80% dari 3 juta node untuk "skyline", tetapi perbandingan yang dikode memakai split kecil yang sama untuk semua model (hlm. 6, 9).
- Pasangan SVM vs QSVM: QSVM kernel kalah (0,66 vs 0,73). Pasangan SVM vs QSVM_dwave menang 0,76 vs 0,73, tetapi annealer hanya menggantikan solver QP dari SVM RBF, jadi sebaiknya tidak dihitung sebagai kemenangan kuantum.
- Hubungan negatif expressibility dan entangling capability dengan F1 adalah data yang menarik untuk diskusi trainability, tetapi tidak sama dengan pengukuran gradient variance atau kernel concentration.

## Siber (RQ3)

### S221 · Kalinin & Krundyshev 2022: Security intrusion detection using quantum machine learning techniques

*Journal of Computer Virology and Hacking Techniques* (Springer) · DOI [10.1007/s11416-022-00435-0](https://doi.org/10.1007/s11416-022-00435-0) · [pdf (teks Europe PMC, tanpa gambar)](yang-blm-terunduh-yang-sudah-terunduh/Security_intrusion_detection_using_quantum_machine_learning_techniques_EuropePMC-teks-tanpa-gambar.pdf)

**Ringkasan.** Paper ini mengubah paket jaringan menjadi dataset "stream" (lebih dari 10 juta record, 58 field), meng-encode setiap field menjadi sudut rotasi, lalu membandingkan QSVM dan QCNN (Cirq + TensorFlow Quantum, diemulasikan di GPU) dengan SVM dan CNN klasik. Klaimnya: akurasi kuantum 98% dan waktu latih sekitar separuh. Semua angka per kelas ada di gambar yang tidak terbawa di teks Europe PMC.

| Aspek | Isi |
|---|---|
| Tujuan | Menguji QSVM dan QCNN untuk deteksi intrusi pada input besar (lebih dari 10⁶ sampel). |
| Metode | Encoding: alamat IP dan setiap field diubah ke sudut 0–π dan diterapkan sebagai rotasi Pauli pada qubit; rangkaian QSVM dari IBM Circuit Composer; QCNN mengikuti Cong dkk. Semua dijalankan sebagai emulasi. |
| Dataset | Dataset stream milik sendiri dari IEEE DataPort IoT Network Intrusion Dataset ditambah trafik nmap/hping; field dirata-rata, minimum, maksimum, dan standar deviasi per stream. |
| Baseline | SVM dan CNN konvensional pada data yang sama; tuning dan split tidak disebutkan. |
| Metrik | Akurasi per kelas (confusion matrix), ROC, waktu latih. |
| Hasil | SVM: hanya HTTP flooding dan port scanning yang terdeteksi baik; kelas lain 0,4–0,8; ACK flooding hampir tidak terdeteksi. QSVM: akurasi 98%. QCNN: akurasi kelas normal 98%, ROC lebih baik dari QSVM. Waktu latih pada 10 juta sampel: QSVM 10,6 jam vs SVM 22,4 jam; QCNN 14,5 jam vs CNN 36,7 jam (Tabel 4). |
| Penilaian | **Lemah.** Split, tuning, jumlah qubit, dan angka kuantum per kelas tidak dilaporkan; perbandingan waktu membandingkan dua program klasik karena rangkaian kuantum diemulasikan. |
| Keterbatasan | Gambar 5–8 tidak tersedia, baik di render PDF maupun di XML. Uraian encoding mengesankan satu qubit per stream dengan 59 rotasi berurutan, yang membuat kernel-nya mudah dihitung secara klasik. |
| Relevansi untuk SLR | RQ3, siber. Dikode *Qu.*, setting S, *partially matched* (famili dan fitur sama, kondisi lain tidak diketahui; *mismatched* juga bisa dibela). Menambah dua pasangan like-for-like (SVM vs QSVM, CNN vs QCNN), keduanya melawan baseline yang tidak di-tune. |

**Detail penting.**

- CSV v3 menulis "akurasi mirip, klaim 2× lebih cepat"; teks justru mengklaim keunggulan akurasi yang jelas.
- Trainability tidak dibahas.

### S072 · Tokgoz & Mosaiyebzadeh 2026: Conventional and Quantum Feature Selection and Federated Learning Applications for Anomaly Detection in IoT Healthcare Networks

*Electronics* (MDPI), vol. 15, no. 19, art. 4469 · DOI [10.3390/electronics15194469](https://doi.org/10.3390/electronics15194469) · [pdf](yang-blm-terunduh-yang-sudah-terunduh/Conventional_and_Quantum_Feature_Selection_and_Federated_Learning_Applications_for_Anomaly_Detection_in_IoT_Healthcare_Networks.pdf)

**Ringkasan.** Paper ini membandingkan pipeline klasik dan "kuantum" untuk deteksi intrusi IoHT pada WUSTL-EHMS-2020, termasuk versi federated dengan tiga klien rumah sakit. Desainnya matched: 666 sampel yang sama (333 per kelas), split 80/20 yang sama, tiga seed, dan anggaran latih yang sama tanpa hyperparameter search di kedua sisi. Yang disebut QPCA adalah PCA klasik diikuti ZZFeatureMap yang diukur per sampel, sedangkan "QNN" dan "QSVM" adalah MLP dan SVM RBF klasik yang dilatih pada fitur hasil encoding itu. Model klasik lebih baik di setiap dimensi dan setiap pasangan.

| Aspek | Isi |
|---|---|
| Tujuan | Mengevaluasi FL-QPCA (federated QPCA + QNN) dibandingkan baseline klasik dan kuantum terpusat. |
| Metode | ZZFeatureMap reps 2, entanglement linear, AerSimulator 1.000 shot; MLP (64, 32) dan (128, 64, 32), ReLU, 500 iterasi; FedAvg 10 ronde, 3 klien (sekitar 177 sampel per klien). |
| Dataset | WUSTL-EHMS-2020, biner normal vs serangan; subset 666 sampel, fitur teratas n = 2, 5, 10 berdasarkan korelasi. |
| Baseline | PCA+ANN, PCA+DNN, PCA+SVM, dan federated PCA+ANN. |
| Metrik | Akurasi, precision, F1, waktu; rata-rata ± SD tiga seed. |
| Hasil | Dari tabel: n = 2, PCA+ANN 76,6 vs QPCA+QNN 74,4; n = 10, PCA+SVM 70,1 vs QPCA+QSVM 66,9; federated n = 10, PCA+ANN 73,4 vs QPCA+QNN 54,7. SD federated kuantum sampai 15,2 poin pada n = 2. Paired t-test gabungan federated vs terpusat kuantum t = 3,51, p = 0,008; per dimensi hanya n = 10 yang signifikan (p = 0,0496). |
| Penilaian | **Cukup.** Desain matched-nya termasuk yang paling bersih di kelompok siber, dan penulis jujur bahwa "QNN" adalah MLP klasik. Kelemahannya: sampel sangat kecil (134 data uji), tiga seed, dan banyak angka di teks yang berbeda dari tabel. |
| Keterbatasan | Tidak ada tuning di kedua sisi, data seimbang sehingga tidak ada metrik ketidakseimbangan, simulator tanpa noise gate. Kode tidak dibuka. |
| Relevansi untuk SLR | RQ3, siber. *Cl.*, setting S, *matched*. Menambah tiga pasangan like-for-like yang matched dan semuanya klasik lebih baik, sehingga perbandingan matched menjadi 1 kemenangan kuantum dari 7 studi. Juga berbagi dataset dengan krishnakumari2026hybrid (99,77% pada data penuh), sehingga tampak betapa besar pengaruh ukuran sampel terhadap angka yang dilaporkan. |

**Detail penting.**

- Ketidakcocokan teks dan tabel: QPCA+QNN 75,6/68,9/69,2 (teks) vs 74,4/69,2/69,9 (Tabel 4); federated QPCA+QNN 62,9/57,2/55,7 dengan SD 15,8 (teks, abstrak) vs 62,9/58,5/54,7 dengan SD 15,2 (tabel); PCA+ANN 76,6/76,1/74,6 (teks) vs 76,6/73,9/76,1 (Tabel 3); federated PCA+ANN n = 10: 67,4 (teks) vs 73,4 (tabel). Coding memakai tabel.
- Barren plateau disebut, lalu secara eksplisit ditolak sebagai penjelasan karena parameter yang dirata-rata FedAvg milik MLP klasik. Trainability dikode *discussed*.

### S229 · Ngo dkk. 2026: QUPID: A Partitioned Quantum Neural Network for Anomaly Detection in Smart Grid

*IEEE Transactions on Smart Grid* · DOI [10.1109/tsg.2026.3705645](https://doi.org/10.1109/tsg.2026.3705645) · dikode dari arXiv:2601.11500v1 · [pdf](yang-blm-terunduh-yang-sudah-terunduh/QUPID_A_Partitioned_Quantum_Neural_Network_for_Anomaly_Detection_in_Smart_Grid_arXiv-2601.11500.pdf)

**Ringkasan.** QUPID memecah input berdimensi tinggi ke empat circuit 5 qubit (total 20 qubit) dengan amplitude embedding untuk nilai kompleks dari PMU, lalu mengklasifikasikan enam kelas kejadian pada dataset serangan ICS sistem tenaga (Morris/ORNL). Varian R-QUPID menggabungkan noise DP klasik dengan depolarizing noise yang disimulasikan untuk ketahanan adversarial. Pre-screen menandai EC5 karena "smart grid", tetapi kelas datanya memuat serangan siber (remote tripping command injection, perubahan setting relay, data injection), jadi studi ini masuk sebagai deteksi serangan, sama seperti SWaT di v3.

| Aspek | Isi |
|---|---|
| Tujuan | Deteksi anomali dan serangan multi-kelas di smart grid dengan QNN yang skalabel, plus ketahanan adversarial bersertifikat. |
| Metode | Empat circuit 5 qubit, 3 layer RY/RZ + CNOT melingkar; PennyLane simulator; Adam lr 10⁻², batch 128, 200 epoch. Bukti teoretis amplifikasi privasi oleh depolarizing channel (Lemma 4). |
| Dataset | ICS power system dataset: 15 skenario, 37 kejadian dikelompokkan menjadi 6 kelas, 119 dari 128 fitur (PMU, log panel kontrol, Snort), split 70/30. |
| Baseline | MLP (default scikit-learn), InceptionNet, MTL-LSTM, FT-Transformer, masing-masing dengan hyperparameter dari paper asalnya; HQ-DNN sebagai baseline hybrid kuantum. |
| Metrik | Akurasi, precision, recall, F1, ROC-AUC, MCC, G-mean per skenario. |
| Hasil | Rata-rata 15 skenario, FT-Transformer vs QUPID: akurasi 0,916 vs 0,920 (QUPID unggul di 8 dari 15), F1 0,898 vs 0,904 (9 dari 15), ROC-AUC 0,974 vs 0,973 (7 dari 15), MCC 0,880 vs 0,883 (7 dari 15). Di bawah FGSM/PGD, R-QUPID sekitar 70–81%, baseline 3–10 poin lebih rendah (hanya dari gambar). |
| Penilaian | **Lemah sampai cukup.** Paper mengklaim QUPID mengungguli semua baseline, tetapi Tabel I menunjukkan selisih dengan FT-Transformer di bawah 0,01 dan kemenangan per skenario terbagi rata. Dikode *Tie*. Satu run tanpa variansi, baseline tidak di-tune pada dataset ini. |
| Keterbatasan | Simulator saja. Perbandingan robustness tidak setara: R-QUPID memakai noise klasik + kuantum, baseline hanya noise Gaussian. Salinan arXiv mungkin berbeda dari versi TSG. |
| Relevansi untuk SLR | RQ3, siber. *Tie*, setting D, *partially matched*, trainability *discussed*. Tidak menambah pasangan like-for-like karena tidak ada counterpart klasik dari famili yang sama. |

**Detail penting.**

- Partisi membuat kebutuhan qubit O(K log₂(t × m)); klaim efisiensi training tidak diukur.
- Metrik ketidakseimbangan (MCC, G-mean) dilaporkan per skenario, hal yang jarang di kelompok siber.

## Paper yang dikeluarkan

### S234 · Rosales Ventocilla dkk. 2026: Comparative Analysis Between Classical CNNs and Quantum Convolutional Neural Networks for Cacao Pod Disease Classification

*IEEE Access*, vol. 14 · DOI [10.1109/ACCESS.2026.3721134](https://doi.org/10.1109/ACCESS.2026.3721134)

**Ringkasan.** Klasifikasi citra buah kakao sakit dan sehat (1.000 citra 32 × 32). CNN klasik akurasi 0,97 dengan sekitar 75.000 parameter; QCNN amplitude embedding 0,96 pada 7 layer dengan 221 parameter; performa sedikit turun setelah layer ke-6. **Keluar lewat EC5** (kasus citra pertanian). Sebagai latar: penulis sendiri menolak menyebut barren plateau sebagai penyebab penurunan karena tidak ada analisis gradien (hlm. 121487), contoh kehati-hatian yang patut ditiru.

### S017 · Caleb & Pushparaj 2026: Empirical Evidence of Quantum Kernel Concentration in Few-Shot Keyword Spotting

*IEEE Access*, vol. 14, mulai hlm. 89202 · DOI [10.1109/ACCESS.2026.3698241](https://doi.org/10.1109/ACCESS.2026.3698241)

**Ringkasan.** QSVM ZZ/Pauli (2–3 qubit, MFCC + PCA) pada Google Speech Commands: 19,3% pada 30 sampel per kelas (acak 20%), RBF SVM 38,7%, CNN 65,3%; 10 seed, Wilcoxon + Bonferroni, Cliff's δ −0,82 sampai −1,00. Similarity kernel antar-kelas dan dalam-kelas sama-sama sekitar 0,192 (overlap 94,1%). **Keluar lewat EC5** (kasus speech). Berguna sebagai latar untuk bagian trainability dan protokol: desain matched dengan pengukuran similarity kernel langsung. Catatan saat mengutip: pada 2–3 qubit, kernel yang nyaris seragam lebih mungkin disebabkan bandwidth atau skala fitur daripada exponential concentration terhadap jumlah qubit, dan paper hanya memindai n = 2 dan 3 sehingga keduanya tidak bisa dipisahkan.

### S086 · Liu dkk. 2025: Rotation- and Permutation-Equivariant Quantum Graph Neural Network for 3D Graph Data

*IEEE TPAMI*, vol. 47, no. 11, hlm. 10329–10343 · DOI [10.1109/TPAMI.2025.3593371](https://doi.org/10.1109/TPAMI.2025.3593371)

**Ringkasan.** RP-EQGNN dengan modul equivariant untuk informasi geometris, modul convolution dan entanglement, serta strategi edge entanglement untuk edge yang heterogen. MAE lebih rendah dari Q3DGL dan EQC pada QM9 dan OC20, sebanding dengan model klasik (EquiformerV2, HEGNN), unggul atas model kuantum pada ModelNet40. **Keluar lewat EC6** (benchmark molekul dan point cloud, tanpa kasus aplikasi). Latar untuk G6: contoh quantum message passing yang equivariant terhadap permutasi dengan entanglement per jenis edge, desain yang belum ada di data ledger. Tidak ada studi gradient variance, jadi G7 tetap terbuka.

### S152 · Yu dkk. 2026: Enhancing graph learning with quantum structural encoding (kandidat preprint: GQWformer)

*Neurocomputing* · DOI [10.1016/j.neucom.2025.132054](https://doi.org/10.1016/j.neucom.2025.132054) (versi terbitan belum didapat) · kandidat arXiv:2412.02285

**Ringkasan.** GQWformer memakai quantum walk pada graf beratribut untuk membentuk state per node sebagai inductive bias bagi graph transformer, ditambah modul recurrent. Penulis preprint (Lei Yu, Hongyang Chen, Jingsong Lv, Linyao Yang) sama dengan record Neurocomputing, yang menambah Gaoxiang Chen, dan idenya sama (structural encoding berbasis kuantum untuk graph learning). Kemungkinan besar ini versi jurnal dengan judul baru, tetapi belum dipastikan. Evaluasi pada MUTAG, PTC, PROTEINS, IMDB-B, dan IMDB-M dengan kenaikan akurasi sekitar 0,5–2,3 poin. **Keluar lewat EC6** (benchmark graf tanpa kasus aplikasi). Latar untuk G5: quantum walk sebagai encoding struktural yang bisa disimulasikan secara klasik.

## Perubahan hitungan v3 → v4 (skenario rekomendasi, S038 tetap EC4)

| Butir | v3 | v4 |
|---|---|---|
| Paper terpilih | 55 | 60 |
| Domain kripto / ledger / finansial / siber | 19 / 8 / 15 / 13 | 19 / 10 / 15 / 16 |
| RQ1 / RQ2 / RQ3 | 20 / 7 / 28 | 22 / 7 / 31 |
| Jurnal / prosiding | 44 / 11 | 48 / 12 |
| EC4 / EC5 / EC6 | 48 / 33 / 28 | 39 / 35 / 30 |
| Studi fraud/IDS dengan baseline, QML menang | 12 dari 23 | 13 dari 26 |
| Fraud/IDS: Qu / Tie / Mix / Cl / tanpa baseline | 12 / 2 / 3 / 6 / 5 | 13 / 3 / 3 / 7 / 5 |
| Perbandingan matched, QML menang | 1 dari 6 | 1 dari 7 |
| Partial, QML menang | 7 dari 11 | 8 dari 13 |
| Like-for-like | 19 pasangan, 9 matched | 24 pasangan, 12 matched (Cl 7, Qu 12, Tie 2, Mix 3; matched: Qu 2, Tie 2, Mix 1, Cl 7) |
| Tabel within-study | 28 studi | 31 studi (S/S+D 17, D 9, L 5) |
| Trainability diukur | 1 dari 34 | 1 dari 37 (discussed 11 → 13, tidak dibahas 22 → 23) |
| Studi hardware | 10 | 10 |
| QML pada data ledger | 4 | 4 |

Jika S038 diterima sebagai pengganti: ledger 11, RQ2 8, QML pada data ledger 5, studi hardware 11, within-study 32, like-for-like 25 (SVM vs QSVM +1 *Cl.*), EC4 38.
