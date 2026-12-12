# Ringkasan Sintesis Kuantitatif dan Analisis Sensitivitas (F8)

> Dihasilkan otomatis oleh `../skrip/sintesis_dan_grafik.py` dari `form_ekstraksi.csv` dan `penilaian_mutu.csv` (`n = 25` studi, 2019–2026).

## 1. Profil Umum Korpus (`n = 25`)
- **Rentang tahun studi inklusi:** 2019–2026 (meski pencarian mencakup 2015–2026, studi primer yang lolos baru muncul mulai **2019**): {2019: 1, 2020: 3, 2021: 2, 2022: 4, 2023: 6, 2024: 6, 2025: 1, 2026: 2}
- **Distribusi kuartil SJR (sekunder 2025):** Q1 = **20** (80.0%), Q2 = **5** (20.0%), Q3–Q4 = **0**. Seluruh 25 studi (100%) berada di Q1–Q2; analisis sensitivitas dilakukan pada **Q1 saja (n = 20)** dan **QA ≥ 6,0 (n = 8)**.
- **Skor mutu QA (maks 8,0):** rerata = **5.40**, median = **5.5**, rentang = **4.0–8.0**.
  - Kelompok sensitivitas mutu tinggi (`QA >= 6,0`, n = 8): `S002, S006, S011, S013, S018, S019, S023, S025`.
  - Studi tepat di ambang batas (`QA = 4,0`, n = 4): `S004, S008, S012, S017`.

## 2. RQ1 — Taksonomi Objek, Terminologi, dan Skema Campuran
| Kode Taksonomi | Deskripsi | Jumlah Studi (/25) | Persentase | Studi |
|---|---|---:|---:|---|
| `VD-CAB` | Kabel/kawat udara tidak tertata | 6 | 24.0% | S004, S008, S009, S012, S015, S021 |
| `VD-ADV` | Reklame / billboard / panel iklan luar ruang | 11 | 44.0% | S001, S002, S003, S004, S006, S007, S008, S010, S015, S018, S021 |
| `VD-BAN` | Spanduk / banner / bendera / stiker jalanan liar | 1 | 4.0% | S017 |
| `VD-SGN` | Papan nama toko tidak tertata | 7 | 28.0% | S001, S002, S004, S006, S008, S014, S016 |
| `VD-GRF` | Grafiti / vandalisme | 8 | 32.0% | S001, S003, S007, S013, S014, S017, S019, S020 |
| `VD-GBG` | Sampah / puing dalam skema visual pollution/disorder | 9 | 36.0% | S001, S003, S004, S007, S013, S014, S015, S017, S021 |
| `VD-INF` | Infrastruktur/fasad/bangunan rusak, terbengkalai, miring, penghalang | 18 | 72.0% | S001, S003, S004, S005, S007, S008, S009, S011, S012, S013, S014, S015, S017, S021, S022, S023, S024, S025 |
| `RD-*` | Kerusakan perkerasan (lubang/retak/jalan rusak) dalam skema campuran | 7 | 28.0% | S001, S003, S005, S007, S013, S014, S017 |

- **Temuan celah taksonomi paling tajam (`n = 25`):**
  1. **`VD-BAN` (spanduk/banner/bendera/stiker liar) = 1/25 studi:** hanya `S017` (Sun et al., 2026) yang memuat subkelas `Sticker` pada segmentasi semantik (dan kemudian menggugurkannya sebelum regresi karena mutu rendah); **0/25 studi** memodelkan spanduk kain atau bendera pinggir jalan dengan deteksi kotak pembatas (`S002` bahkan mencatat *banners* sebagai pemicu *false positive*).
  2. **`VD-CAB` (kabel udara) = 6/25 studi:** 4 studi klasifikasi tingkat citra (`S004, S008, S009, S012`) dan hanya 2 studi deteksi objek multi-kelas Dhaka (`S015, S021`) — dan pada `S015` (Titu et al., 2024), **`Wires` merupakan kelas tersulit dengan akurasi terendah** di matriks konfusi, sementara `S021` (Hossain et al., 2023) tidak melaporkan metrik per kelas.
  3. **Skema campuran (`VD-*` + `RD-*`) = 7/25 studi (`S001, S003, S005, S007, S013, S014, S017`, 28.0%)**, seluruhnya memakai kategori kerusakan perkerasan kasar (`potholes`, `broken roads`, `construction road`, `road damage`) tanpa memisahkan sub-tipe retak baku (`D00/D10/D20/D40`).
  4. **Definisi kelas operasional (`QA2`):** hanya **4/25** (`S008, S018, S022, S025`) meraih skor penuh `QA2 = 1,0`; **20/25** parsial; **1/25** (`S003`) hanya mencantumkan nama kelas.

## 3. RQ2 — Paradigma Tugas dan Keluarga Arsitektur
- **Distribusi paradigma tugas (`n = 25`):** {'Object Detection': 8, 'Image Classification': 9, 'Hybrid (Multi-Stage / Seg.+Cls.)': 5, 'Semantic Segmentation': 1, 'Instance Segmentation': 2}
- **Ringkasan per paradigma:**
  - **Object Detection (8/25, 32.0%):** S001, S002, S005, S007, S010, S013, S016, S021
  - **Image Classification (9/25, 36.0%):** S003, S004, S008, S009, S012, S019, S023, S024, S025
  - **Hybrid Multi-Stage / Seg.+Cls. (5/25, 20.0%):** S006, S011, S014, S015, S020
  - **Instance Segmentation (2/25, 8.0%):** S018, S022
  - **Semantic Segmentation (1/25, 4.0%):** S017

## 4. RQ3 — Dataset, Geografi, Anotasi, dan Risiko *Data Leakage*
- **Penanganan *data leakage* (`QA4`):** Hanya **5/25** (`S006, S013, S018, S023, S025`, 20.0%) meraih `QA4 = 1,0` (plus `S002` memisahkan lokasi *test set* saja, total **6/25** [`S002, S006, S013, S018, S023, S025`]); hanya **1/25** (`S018` Ptak & Kraft 2024, 5-split GPS CV) menerapkan pemisahan geografis penuh lintas *train/val/test*. Sebaliknya, **5 studi** (`S007, S010, S015, S016, S020`) melakukan augmentasi/resampling *sebelum* split.
- **Sumber citra:** SVI komersial/crowdsourced **17** studi; kamera/ponsel/web/UAV/VHR **17**; keduanya **9** (`S001, S002, S006, S013, S015, S021, S022, S024, S025`).
- **Partisi strategi split (100% saling lepas = 25):** pemisahan spasial *test set* **6** (`S002, S006, S013, S018, S023, S025`); augmentasi pra-split **5** (`S007, S010, S015, S016, S020`); acak per citra/kelas/kota tanpa pengelompokan spasial **8** (`S001, S003, S005, S009, S012, S021, S022, S024`); cara split tidak dirinci **6** (`S004, S008, S011, S014, S017, S019`).
- **Kelompok kosakata:** visual pollution = 7; physical disorder = 4; urban decay / abandoned buildings / facade deterioration = 5; single element (advertising, signboard, graffiti, cables) = 9.
- **Keterbukaan data & kode (`QA7`):** Hanya **5/25** meraih `QA7 = 1,0` (`S001, S002, S006, S018, S019`); **13/25** parsial; **7/25** tertutup total.

## 5. RQ4 & RQ5 — Evaluasi, Efisiensi, Lintas Domain, & Audit Konsistensi
- **Ambiguitas subset evaluasi:** **6/25** studi (`S001, S003, S007, S008, S011, S017`) tidak menyatakan subset untuk tabel hasil utama atau memakai istilah yang bertentangan; **5** studi lain (`S005, S014, S015, S020, S024`) menyatakan subset di teks tetapi sebagian tabel hasil tanpa label (total **11/25**); `S004, S012, S021` tidak memiliki *test set* independen (`S012` untuk model ResNet-18).
- **Efisiensi komputasi:** Hanya **7/25** studi (`S001, S003, S005, S010, S016, S018, S022`, 28.0%) melaporkan waktu inferensi atau FPS (selebihnya **18/25 [72.0%]** tidak melaporkan kecepatan inferensi; dan pada `S005` Tabel 3 seluruh baris ms vs FPS kontradiktif secara matematis).
- **Uji lintas domain kuantitatif:** **6/25** penuh (`S002, S006, S013, S016, S023, S025`) + **3/25** parsial (`S005, S011, S024`).
- **Sensitivitas Mutu Tinggi (`QA >= 6,0`, n = 8: `S002, S006, S011, S013, S018, S019, S023, S025`):**
  - Distribusi paradigma: {'Object Detection': 2, 'Hybrid (Multi-Stage / Seg.+Cls.)': 2, 'Instance Segmentation': 1, 'Image Classification': 3}.
  - Penanganan *leakage* (`QA4=1` atau test-set disjoint): **6/8** (`S002, S006, S013, S018, S023, S025`).
  - Uji lintas domain: **6/8** (`S002, S006, S011, S013, S023, S025`).
- **Audit konsistensi internal (`03_ekstraksi/audit_konsistensi.csv`):** substantif **14/25** (56.0%; Q1 = 12, Q2 = 2: `S003, S004, S005, S007, S008, S009, S010, S014, S015, S016, S020, S021, S022, S024`); minor **7** (`S001, S011, S012, S018, S019, S023, S025`); tidak ada anomali tercatat **4** (`S002, S006, S013, S017`).
