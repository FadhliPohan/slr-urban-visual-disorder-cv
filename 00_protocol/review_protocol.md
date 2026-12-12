# Protokol SLR — v1.0 (TERKUNCI & DIRATIFIKASI 2026-12-06)

> Versi **1.0 (Ratified)** · 2026-12-06 · diperbarui dari DRAF v0.1 setelah lulus gerbang **F2** (`tinjauan_terdahulu.md`), stabilisasi string **F3** (`../01_pencarian/uji_string.md`), dan **ratifikasi penuh seluruh keputusan F1 (`D1–D8`) oleh pemilik pada 2026-12-06**.
> Status keputusan F1 (`D1–D8`): **100% TERKUNCI ✅** — `D1` (`jurnal_slr/CHANGELOG.md`), `D2` (8 kategori `VD-*` + `RD-*` khusus skema campuran), `D3` (**Opsi B+**: khusus jurnal aktif Scopus + rubrik `QA1–QA8` & sensitivitas Q1–Q2), `D4` (`2015–2026`, Inggris), `D5` (**Scopus** & **IEEE Xplore** aktif; WoS tidak tersedia pada langganan perpustakaan), `D6` (murni PRISMA 2020 + PRISMA-S + skrip Python; Watase UAKE tidak digunakan), `D7` (jurnal sasaran utama: ***Computers, Environment and Urban Systems [CEUS]***, Elsevier Q1; alternatif: ***Cities***, Elsevier Q1), dan `D8` (validasi *blind* `n = 32` untuk Cohen's κ — **selesai**: `κ = 0,569` stratifikasi / `0,733` non-RAGU). Setiap perubahan sesudahnya dicatat sebagai **deviasi protokol** di `../CHANGELOG.md`.

**Judul kerja (Inggris):** *Computer Vision for Detecting Urban Visual Disorder in Street-Level Imagery: A Systematic Literature Review*

---

## 1. Latar dan alasan

Kesemrawutan visual jalan meliputi kabel udara tidak tertata, reklame/spanduk/bendera liar, papan nama toko tidak tertata, grafiti, dan elemen pelapukan ruang jalan sejenis. Literatur deteksinya tersebar di bawah istilah berbeda: *visual pollution* (Ahmed dkk., 2019; AlElaiwi dkk., 2023; Almalki & Algethami, 2025), *urban/neighborhood physical disorder* (Hu dkk., 2023; Li, Ma & Long, 2024), dan studi objek tunggal seperti *illegal overhead cables* (Wu dkk., 2025) atau *graffiti* / *billboards*.

Pemetaan gerbang kebaruan **F2** (`tinjauan_terdahulu.md`, 108 rekaman Scopus `F2-01`) mengonfirmasi bahwa tinjauan terdahulu yang ada berfokus pada analitik SVI/GIS secara umum (Biljecki & Ito, 2021; Cinnamon & Jahiu, 2021; Li dkk., 2022), persepsi subjektif perkotaan (Ito dkk., 2024), audit lingkungan binaan (Dai dkk., 2024), katalog atribut jalan untuk perencanaan kota non-teknis (Liu & Sevtsuk, 2024), analitik SVI berbasis VLM (Peng dkk., 2026), penilaian *townscape* (Jameel dkk., 2026), atau pengelolaan sampah jalan (Carvalho & Pires, 2026). Belum ditemukan SLR yang secara khusus memetakan taksonomi objek, arsitektur CV/DL, karakteristik dataset & pencegahan *data leakage*, serta keterbandingan protokol evaluasi untuk deteksi kesemrawutan visual jalan.

---

## 2. PICOC

| Unsur | Definisi |
|---|---|
| **Population** | Citra ruang jalan publik perkotaan dari sudut pandang jalan: *street-view* (GSV, Baidu, Mapillary), *dashcam*, kamera kendaraan 360°, ponsel, CCTV jalan, atau UAV ketinggian rendah yang memperlihatkan fasad/papan reklame/kabel/tiang |
| **Intervention** | Metode *computer vision* berbasis ML/DL untuk **deteksi objek, segmentasi semantik/instans, atau klasifikasi citra** elemen kesemrawutan visual |
| **Comparison** | Antar-arsitektur atau antar-pendekatan, bila dilaporkan (tidak wajib ada) |
| **Outcome** | Kelas yang dimodelkan, karakteristik dataset dan anotasi, protokol dan metrik evaluasi, kinerja, efisiensi, kesenjangan |
| **Context** | Jalan dan ruang publik perkotaan, data dunia nyata, negara mana pun |

---

## 3. Cakupan objek (taksonomi kerja) — diratifikasi D2 (2026-12-06)

| Kode | Elemen | Masuk? |
|---|---|---|
| VD-CAB | kabel/kawat udara tidak tertata, kabel ilegal, kabel menjuntai/kusut | Ya |
| VD-ADV | reklame, *billboard*, panel/papan iklan luar ruang liar, rusak, atau tidak sehat | Ya |
| VD-BAN | spanduk, *banner*, bendera, poster jalanan liar | Ya |
| VD-SGN | papan nama toko tidak tertata (*poor/cluttered signboards*) | Ya |
| VD-GRF | grafiti, vandalisme | Ya |
| VD-GBG | sampah, puing, material konstruksi di ruang jalan | Ya, **hanya** bila dimodelkan dalam skema *visual pollution/disorder*; studi deteksi sampah murni dieksklusi (EC5) |
| VD-INF | infrastruktur rusak/terbengkalai/miring (tiang utilitas, fasad rusak, pagar, penghalang) | Ya |
| RD-* | kerusakan perkerasan (lubang, retak) | **Hanya** bila muncul bersama minimal satu kelas VD-* dalam satu skema |
| VD-OTH | elemen *visual clutter / disorder* lainnya | dicatat apa adanya, dinilai kasus per kasus |

---

## 4. Research Questions

| RQ | Pertanyaan | Kolom ekstraksi utama |
|---|---|---|
| RQ1 | Elemen kesemrawutan visual apa yang sudah dimodelkan, dengan istilah dan definisi kelas seperti apa, termasuk skema yang mencampurnya dengan kerusakan jalan? | `kelas_asli`, `kode_taksonomi`, `definisi_kelas_ada`, `skema_campuran` |
| RQ2 | Paradigma tugas (klasifikasi/deteksi/segmentasi) dan keluarga arsitektur apa yang dipakai, dan bagaimana trennya 2015–2026? | `jenis_tugas`, `keluarga_model`, `model_terbaik`, `tahun` |
| RQ3 | Dataset apa yang dipakai: sumber citra, negara/kota, ukuran, ketersediaan publik, protokol anotasi, dan cara split (termasuk pencegahan kebocoran)? | `sumber_citra`, `negara_data`, `n_citra`, `n_anotasi`, `dataset_publik`, `metode_anotasi`, `strategi_split`, `penanganan_leakage` |
| RQ4 | Bagaimana kinerja dievaluasi dan dilaporkan: metrik, subset evaluasi, kinerja per kelas, kelas tersulit (objek tipis/kecil), dan efisiensi? | `metrik`, `subset_evaluasi`, `nilai_dilaporkan`, `kinerja_per_kelas`, `kelas_tersulit`, `fps`, `parameter`, `perangkat` |
| RQ5 | Tantangan dan kesenjangan apa yang dinyatakan penulis atau tampak dari pemetaan (generalisasi lintas kota/negara, cakupan geografis, kelas yang belum dimodelkan, penerapan)? | `keterbatasan_dinyatakan`, `saran_lanjutan`, `uji_lintas_domain` |

---

## 5. Sumber data — terverifikasi D5 (2026-12-04)

| Sumber | Peran | Status langganan perpustakaan universitas & catatan |
|---|---|---|
| **Scopus** | Utama | **Aktif** (proxy perpustakaan universitas + akun Elsevier). Indeks lintas penerbit terluas untuk jurnal teknik/CV. |
| **IEEE Xplore** | Pelengkap | **Aktif** (ekspor metadata RIS resmi melalui `ieeexplore.ieee.org`; proxy perpustakaan universitas mengembalikan WAF *Request Rejected*). Filter: *Journals* (2015–2026). |
| Web of Science Core Collection | Tidak digunakan | **Tidak tercantum** pada menu langganan `university library subscription` (2026-12-04); dicatat sebagai keterbatasan cakupan database. |
| ScienceDirect | Tidak digunakan terpisah | Isinya terindeks Scopus dan dibatasi 8 operator Boolean tanpa wildcard. |
| *Snowballing* (F7) | Metode lain | Penelusuran mundur (daftar pustaka studi inklusi) dan maju (*Cited by* Scopus) + 1 kandidat salah-indeks dari F2 (`Oliveira et al., 2022`). |

---

## 6. Search string final (S2 — dikunci setelah F3)

String awal S1/S1b menghasilkan 657 rekaman dengan presisi hanya 6–9% (rincian diagnosis di `../01_pencarian/uji_string.md`). Revisi terarah **S2** mempertahankan **6/6 (100%)** *seed set* dan **13/13 (100%)** studi relevan dari S1b, sekaligus memangkas *noise* menjadi 96 rekaman di Scopus.

- **Scopus (`../01_pencarian/string/S2_scopus.txt`):**
```text
TITLE-ABS-KEY( ( ( "visual pollution" OR "street clutter" OR "urban clutter" OR "urban visual disorder" OR "urban physical disorder" OR "neighborhood physical disorder" OR "neighbourhood physical disorder" OR "neighborhood disorder" OR "neighbourhood disorder" OR "urban disorder" OR "visual blight" OR "illegal advertis*" OR "illegal billboard*" OR "unauthori?ed advertis*" OR "illegal poster" OR "illegal posters" OR "illegal banner*" OR "illegal cable*" OR "illegal overhead cable*" OR "disorderly overhead cable*" OR "tangled cable*" OR "tangled wire*" OR "messy cable*" OR "cable clutter" ) OR ( ( "visual disorder" OR "physical disorder" OR "visual clutter" OR billboard* OR signboard* OR "outdoor advertis*" OR "street banner*" OR "advertising banner*" OR "roadside banner*" OR poster OR posters OR "overhead cable*" OR "overhead wire*" OR "aerial cable*" OR "utility pole*" OR graffiti ) AND ( street* OR road* OR roadside OR streetscape* OR "street view" OR "street-level" OR sidewalk* OR "urban environment" OR "built environment" ) ) ) AND ( "deep learning" OR "computer vision" OR "object detection" OR "image classification" OR "image recognition" OR "semantic segmentation" OR "instance segmentation" OR "convolutional neural network*" OR YOLO* OR "vision transformer*" OR "swin transformer*" OR "Faster R-CNN" OR "Mask R-CNN" OR "EfficientDet" OR "RetinaNet" ) ) AND PUBYEAR > 2014 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) ) AND ( LIMIT-TO ( SRCTYPE , "j" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

- **IEEE Xplore (`../01_pencarian/string/S2_ieee_A1.txt` dan `S2_ieee_A2.txt`, filter *Journals*, 2015–2026):**
  - `A1`: `("visual pollution" OR "urban physical disorder" OR "neighborhood physical disorder" OR "street clutter" OR "urban clutter" OR "illegal billboard" OR "illegal overhead cable" OR "tangled cable" OR "cable clutter") AND ("deep learning" OR "computer vision" OR "object detection" OR "semantic segmentation" OR "YOLO")`
  - `A2`: `("billboard" OR "signboard" OR "overhead cable" OR "overhead wire" OR "utility pole" OR "graffiti") AND ("street view" OR "street-level" OR "streetscape" OR "roadside") AND ("deep learning" OR "computer vision" OR "object detection" OR "semantic segmentation" OR "YOLO")`

Pengecualian eksplisit `"power line*"` (inspeksi transmisi UAV, EC4) dicatat sebagai keterbatasan pencarian.

---

## 7. Kriteria inklusi dan eksklusi — Opsi B+ diratifikasi D3 (2026-12-06)

**Inklusi (semua harus terpenuhi):**
- **IC1:** Studi primer yang mengusulkan, menerapkan, atau mengevaluasi metode CV berbasis ML/DL untuk mendeteksi, mensegmentasi, atau mengklasifikasi minimal satu elemen kesemrawutan visual (§3).
- **IC2:** Data berupa citra ruang jalan publik dari sudut pandang jalan (§2 Population).
- **IC3:** Melaporkan evaluasi empiris kuantitatif atas kinerja model CV pada elemen kesemrawutan tersebut.
- **IC4:** Artikel jurnal ber-*peer review*, terindeks Scopus dan **tidak berstatus *discontinued***, berbahasa Inggris, terbit 2015–2026.
- **IC5:** Teks penuh dapat diakses (secara *Open Access* resmi, arsip lokal terverifikasi, atau unduhan institusi).

**Eksklusi (urutan prioritas tunggal — `../02_penyaringan/kode_eksklusi.md`):** `EC10` (duplikat) → `EC8` (bukan artikel jurnal aktif / jurnal *discontinued* Scopus) → `EC9` (domain non-jalan / bukan kesemrawutan) → `EC2` (rambu/marka/lampu lalu lintas resmi) → `EC3` (*scene text*/OCR/logo merek) → `EC4` (inspeksi saluran transmisi listrik udara tanpa konteks kesemrawutan jalan) → `EC6` (satelit/penginderaan jauh tanpa elemen tingkat jalan) → `EC1` (kerusakan perkerasan murni) → `EC5` (sampah murni non-*visual pollution*) → `EC7` (tanpa evaluasi model CV) → `EC11` (teks penuh tidak dapat diakses / *not retrieved*) → `EC12` (skor mutu QA < 4,0).

---

## 8. Penilaian mutu (QA1–QA8)

Delapan pertanyaan (skor Ya = 1, Sebagian = 0,5, Tidak = 0; rubrik rinci di `../03_ekstraksi/kamus_ekstraksi.md` §B): QA1 kejelasan tujuan, QA2 definisi kelas/pedoman anotasi, QA3 deskripsi dataset, QA4 strategi split & penanganan *leakage*, QA5 ketepatan metrik & kejelasan subset/per kelas, QA6 adanya pembanding dengan protokol setara, QA7 ketersediaan data/kode, QA8 pembahasan keterbatasan.

- **Ambang inklusi:** total ≥ 4,0 dari 8 (EC12 bila < 4,0).
- **Analisis sensitivitas:** sintesis diulang pada (a) studi dengan skor mutu ≥ 6,0 dan (b) subset jurnal SJR **Q1–Q2**.

---

## 9. Prosedur seleksi, ekstraksi, sintesis, dan pelaporan

- Penggabungan & deduplikasi otomatis (`../skrip/gabung_dedup.py`): DOI, lalu judul ternormalisasi.
- Saring judul/abstrak (`../02_penyaringan/penyaringan_judul_abstrak.csv`): prinsip *ragu = loloskan ke teks penuh*; sampel validasi acak 20% + semua RAGU disiapkan untuk verifikasi pemilik dan perhitungan Cohen's κ (`../skrip/hitung_kappa.py`).
- Ekstraksi (`../03_ekstraksi/form_ekstraksi.csv`): setiap angka dicatat persis seperti dilaporkan lengkap dengan subset dan rujukan halaman/tabel; nilai tidak dilaporkan ditulis `NR`.
- Sintesis naratif-tematik per RQ + tabel & grafik dari skrip Python (`../04_sintesis/`). **Tanpa meta-analisis kuantitatif** metrik deteksi karena heterogenitas taksonomi, dataset, dan protokol evaluasi.
- Pelaporan mengikuti **PRISMA 2020** (diagram alir + checklist 27 butir) dan semangat **PRISMA-S** (log string lengkap & tanggal pencarian). Watase UAKE diperlakukan sebagai alat opsional, bukan metodologi (`referensi_watase_uake.md`).
