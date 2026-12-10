# Skor QA v7 untuk disetujui

Tanggal: 29 November 2026. Berkas data: `qa-v7.csv` (dibuat oleh `apply_audit_v7.py` dari `qa-v6.csv`).

Skor QA1–QA5 untuk 24 studi empiris yang punya *baseline* klasik pertama kali diisi pada sesi penyuntingan sebelumnya (v6). Audit kedua (29 November) membaca ulang PDF dan mengusulkan tujuh koreksi. Naskah v7 memakai skor terkoreksi, tetapi kalimat di Acknowledgment ("final selection and coding decisions … are the authors'") baru akurat setelah Hendri memeriksa dan menyetujui tabel ini. Beri tanda di kolom terakhir, atau tulis skor pengganti.

Rubrik singkat (sama dengan naskah): QA1 keluarga model, fitur, dan split sama; QA2 *baseline* klasik di-*tune* dengan pencarian yang dinyatakan; QA3 metrik yang memperhitungkan ketidakseimbangan kelas (PR-AUC, MCC, recall pada presisi tetap = 1; F1, balanced accuracy, P/R = 0,5; accuracy atau ROC-AUC saja = 0); QA4 *gate noise* dimodelkan atau *hardware* nyata (sampling *shot* saja = 0,5); QA5 uji statistik atau CI (sebaran multi-*seed* tanpa uji = 0,5). Skala 1 / 0,5 / 0.

Kolom: **Hasil** = kode hasil terhadap *baseline* (Qu, Cl, Tie, Mix); **†** = studi yang angka laporannya tidak bisa direproduksi dari desain atau bahan yang dinyatakan (salah satu dari 14 studi bertanda); skor ditulis QA1/QA2/QA3/QA4/QA5.

| ID v7 | Studi | Hasil | † | Skor v6 | Skor v7 | Total v6 → v7 | Alasan perubahan | Setuju? |
|---|---|---|---|---|---|---|---|---|
| R002 | Dinuț 2026 | Cl |  | 1/1/1/1/1 | 1/1/1/1/1 | 5 | tidak berubah |  |
| R004 | Bellante 2025 | Tie |  | 1/1/0,5/0,5/0 | 1/1/0,5/0,5/0 | 3 | tidak berubah |  |
| R005 | Innan 2024 | Qu | † | 1/0/1/0/0 | 0,5/0/1/0/0 | 2 → 1,5 | QA1 1,0→0,5: kedua *arm* tampaknya mengerjakan tugas dan set uji yang berbeda |  |
| R006 | Wang 2024 | Tie |  | 0/0/0,5/1/0 | 0/0/0,5/1/0 | 1,5 | tidak berubah |  |
| R010 | Grossi 2022 | Mix |  | 0,5/1/0,5/1/0 | 0,5/1/0,5/1/0,5 | 3 → 3,5 | QA5 0,0→0,5: sebaran hasil 10 *trial* dilaporkan (Tabel 8–9) |  |
| R012 | Herr 2021 | Tie |  | 1/1/0,5/0,5/1 | 1/1/0,5/0,5/1 | 4 | tidak berubah |  |
| R020 | Huot 2024 | Qu |  | 0/0/1/1/0 | 0/0/1/1/0 | 2 | tidak berubah |  |
| R021 | Kukliansky 2024 | Mix |  | 0/0/0,5/1/0 | 0/0/0,5/1/0 | 1,5 | tidak berubah |  |
| R025 | Durgut 2025 | Qu |  | 1/0/0,5/0/1 | 1/0/0,5/0/1 | 2,5 | tidak berubah |  |
| R026 | Sridhar 2025 | Qu | † | 0/0/0,5/1/1 | 0/0/0,5/1/1 | 2,5 | tidak berubah |  |
| R027 | Das 2025 | Cl | † | 0,5/0/0,5/1/1 | 0,5/0/0,5/1/0,5 | 3 → 2,5 | QA5 1,0→0,5: uji statistik tidak terdefinisi (t = −∞) |  |
| R028 | Li 2025 | Qu |  | 1/0/0,5/0/0 | 1/0/0,5/0/0 | 1,5 | tidak berubah |  |
| R030 | Sawaika 2025 | Qu |  | 1/0/0/0/0 | 1/0/0/0/0 | 1 | tidak berubah |  |
| R034 | Satpathy 2026 | Qu | † | 0,5/1/0,5/0/1 | 0,5/1/0,5/0/1 | 3 | tidak berubah |  |
| R035 | Nagarjun 2025 | Qu | † | 0/0/0,5/0/0 | 0/0/0,5/0/0 | 0,5 | tidak berubah |  |
| R037 | Stein 2024 | Mix |  | 1/1/0,5/1/0,5 | 1/1/0,5/1/0,5 | 4 | tidak berubah |  |
| R038 | Kim 2024 | Qu | † | 0/0/0/0/0 | 0/0/0/0/0 | 0 | tidak berubah |  |
| R043 | Nayak 2026 | Qu | † | 1/0/0,5/0,5/0 | 1/0/0,5/0,5/0 | 2 | tidak berubah |  |
| R044 | Tudisco 2024 | Qu | † | 0,5/0/1/1/0 | 0,5/0/1/1/0 | 2,5 | tidak berubah |  |
| R045 | Wang 2022 | Cl | † | 0,5/0/0/1/0 | 0,5/0/0/0,5/0 | 1,5 → 1 | QA4 1,0→0,5: pemakaian *quantum annealer* tidak didokumentasikan |  |
| R046 | Kerkatou 2026 | Qu | † | 1/0,5/0,5/0/0 | 0,5/0,5/0,5/0/0 | 2 → 1,5 | QA1 1,0→0,5: QSVM diuji pada subset ±1.000 sampel, model klasik pada split penuh |  |
| R047 | Danasabe 2026 | Cl |  | 1/0,5/0,5/1/1 | 1/0,5/0,5/0,5/1 | 4 → 3,5 | QA4 1,0→0,5: QATNet sendiri tidak dijalankan dengan *gate noise* |  |
| R048 | Kavitha S. S. 2025 | Qu | † | 0,5/0/0,5/0/0 | 0/0/0,5/0/0 | 1 → 0,5 | QA1 0,5→0,0: kedua *arm* diuji pada set uji berbeda (n = 300 vs 200) |  |
| R052 | Kalinin 2022 | Qu | † | 0,5/0/0/0/0 | 0,5/0/0/0/0 | 0,5 | tidak berubah |  |

## Perubahan yang dipertimbangkan tetapi tidak diterapkan

| ID v7 | Studi | Usulan | Alasan ditahan |
|---|---|---|---|
| R028 | Li 2025 | QA4 0 → 0,5 | Diusulkan auditor supaya konsisten dengan R027 (kanal Kraus tersimulasi di Tabel 6 paper), tetapi definisi "quantum noise" di paper adalah *noise* Gaussian pada input. Ditahan sampai Hendri memutuskan. Bila disetujui, rerata QA4 menjadi 0,50, rerata total 2,15, dan strata QA tidak berubah (total R028 naik dari 1,5 ke 2,0). |

## Ringkasan setelah koreksi

| Butir | Rerata v6 | Rerata v7 |
|---|---:|---:|
| QA1 | 0,60 | 0,54 |
| QA2 | 0,29 | 0,29 |
| QA3 | 0,50 | 0,50 |
| QA4 | 0,52 | 0,48 |
| QA5 | 0,31 | 0,31 |
| Total (maks. 5) | 2,23 | 2,13 |

Rerata total v7 tepatnya 2,125 (51,0 / 24) dan ditulis 2,13 di naskah.

Sensitivitas (ambang 3,0 ditetapkan setelah penilaian, jadi ini pemeriksaan sensitivitas, bukan pembobotan):

- QA ≥ 3,0: 7 studi, 1 kemenangan kuantum (R034 Satpathy 2026, bertanda †); v6: 8 studi, 1 kemenangan.
- QA < 3,0: 17 studi, 13 kemenangan kuantum; v6: 16 studi, 14 kemenangan.
- Tanpa 14 studi bertanda †: QA ≥ 3,0 tinggal 6 studi dengan 0 kemenangan kuantum; QA < 3,0 tinggal 6 studi dengan 4 kemenangan kuantum (R020, R025, R028, R030).
- Studi yang berpindah strata: R027 turun dari 3,0 ke 2,5. R010 dan R047 naik atau turun tetapi tetap di strata atas.

Catatan: QA1 dan QA2 tumpang tindih dengan tingkat *matching* dan *tuning* yang sudah memprediksi hasil, sehingga kedua strata bukan bukti yang independen.
