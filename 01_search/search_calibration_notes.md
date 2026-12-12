# Uji Coba Search String (F3)

> Tanggal: **2026-12-04** · Database uji: **Scopus** (portal langganan perpustakaan universitas, Advanced document search).
> Acuan *seed set*: 6 artikel jurnal di `../00_protokol/seed_set.csv` (J031, J032, J034, J061, N001, N002).

---

## 1. Ringkasan putaran uji string

| Putaran | ID Log | Berkas string | Jumlah hasil | Tangkapan *seed* | Presisi sampel | Temuan & keputusan |
|---|---|---|---:|---:|---:|---|
| Kontrol | `F3-01` | `string/F3_seed_kontrol_scopus.txt` | 6 | 6/6 (100%) | — | Seluruh 6 DOI acuan terindeks aktif di Scopus (`F3_scopus_20261204_kontrol.csv`). |
| Putaran 1a | — | `string/F3_seed_scopus.txt` | Galat sintaks | — | — | Ditolak Scopus: *double wildcard* pada `'neighbo*rhood*'` (`Use only one wildcard per query term.`). |
| Putaran 1b | `F3-02` | `string/F3_seed_scopus_v1b.txt` | 6 | 6/6 (100%) | — | Perbaikan sintaks minimal `neighbo*rhood*` → `neighborhood* OR neighbourhood*` lolos tanpa galat (`F3_scopus_20261204_seed.csv`). |
| Putaran 1b (S1b) | `F3-03` | `string/S1b_scopus.txt` | 657 | 6/6 (100%) | **6–9%** (6 jelas + 3 batas dari 100 teratas *Relevance*) | **Presisi terlalu rendah.** >90% *noise* berasal dari empat sumber yang terukur pada `F3_scopus_20261204_S1_top100.csv`. |
| Putaran 2 (S2) | `F3-04` | `string/F3_seed_S2_scopus.txt` | 6 | 6/6 (100%) | — | Seluruh 6 DOI acuan tetap tertangkap (`F3_scopus_20261204_S2_seed.csv`). |
| Putaran 2 (S2) | `F4-01` | `string/S2_scopus.txt` | **96** | **6/6 (100%)** (+ **13/13** studi relevan yang teridentifikasi di S1b) | **36,5%** (35/96 kandidat relevan sebelum saring teks penuh) | **STABIL DAN DIKUNCI.** Mengeliminasi 561 rekaman *noise* tanpa kehilangan satu pun studi relevan maupun *seed set*. |

---

## 2. Diagnosis *noise* pada Putaran 1 (`S1b`, 657 hasil → sampel 100 teratas)

Pemeriksaan manual terhadap seluruh 100 rekaman di `ekspor/F3_scopus_20261204_S1_top100.csv` mengungkap empat penyebab utama *false positive*:

1. **`poster*` menangkap kata `posterior`** (±35–40% sampel): menarik artikel statistik Bayesian (*posterior distribution*, *maximum a posteriori*), oftalmologi (*posterior vitreous cavity*), dan pencitraan otak/medis (*posterior cingulate cortex*, *posterior acetabular*).
2. **`"visual disorder"`, `"physical disorder"`, dan `"visual clutter"` tanpa konteks kota (di blok A1)** (±45% sampel): menarik artikel klinis/oftalmologi (glaukoma, miopia, retinopati diabetik, OCT, prostesis retina), pertanian (*citrus fruit physical disorder*), termodinamika, dan visualisasi grafik (IEEE TVCG).
3. **`banner*` dan `neighborhood*` yang terlalu umum**: `banner*` menangkap nama wilayah administratif Tiongkok (*Xin Barag Left Banner*, *Ertok Banner*) serta frasa *"under the banner of..."*; `neighborhood*` di blok C menangkap *graph neighborhood* dan *Hellinger neighborhood*.
4. **`"telecommunication cable*"` / `"utility cable*"` dan istilah ML umum (`"neural network*"`, `"machine learning"`, `transformer*`)**: menarik artikel sensor akustik serat optik bawah tanah (DAS) untuk gempa/lalu lintas serta model tabular/EEG tanpa *computer vision*.

---

## 3. Perubahan terarah `S1b` → `S2`

| Komponen | Perubahan `S1b` → `S2` | Alasan |
|---|---|---|
| Blok A1 | Memindahkan `"visual disorder"`, `"physical disorder"`, `"visual clutter"` ke blok A2 (wajib berpasangan dengan konteks ruang jalan C); mempertahankan frasa spesifik `"urban visual disorder"`, `"urban physical disorder"`, `"neighborhood/neighbourhood physical disorder"`, `"visual pollution"`, `"street/urban clutter"`, `"disorderly overhead cable*"`, `"tangled wire*"`. | Menghentikan seluruh artikel oftalmologi/medis/pertanian tanpa kehilangan studi *urban physical disorder*. |
| Blok A2 | Mengganti `poster*` → `poster OR posters`; mengganti `banner*` → `"street banner*" OR "advertising banner*" OR "roadside banner*"`; menghapus `"telecommunication cable*"` dan `"utility cable*"` yang menarik kabel optik bawah tanah. | Menghilangkan seluruh *noise* `posterior`, wilayah *Banner*, dan sensor serat optik bawah tanah. |
| Blok C | Menghapus `neighborhood*`/`neighbourhood*` umum dan `urban`/`city`/`cities` tunggal; fokus ke `street* OR road* OR roadside OR streetscape* OR "street view" OR "street-level" OR sidewalk* OR "urban environment" OR "built environment"`. | Mencegah pasangan acak dengan *graph neighborhood* / statistik kota non-citra. |
| Blok B | Mengganti `"neural network*"`, `"machine learning"`, dan `transformer*` umum dengan istilah CV spesifik (`"deep learning"`, `"computer vision"`, `"object detection"`, `"image classification"`, `"image recognition"`, `"semantic segmentation"`, `"instance segmentation"`, `"convolutional neural network*"`, `YOLO*`, `"vision transformer*"`, `"swin transformer*"`, `"Faster R-CNN"`, `"Mask R-CNN"`, `"EfficientDet"`, `"RetinaNet"`). | Menjaga fokus pada metode CV/DL dan menekan *noise* tabular/EEG/akustik. |

**Validasi retensi `S2`:** seluruh 6 artikel *seed set* (6/6) **dan** seluruh 7 artikel relevan tambahan yang terdeteksi pada sampel 100 `S1b` (total **13/13 = 100%**) tertangkap utuh dalam 96 rekaman `F4_scopus_20261204_S2.csv`.

---

## 4. Adaptasi string untuk database pelengkap (IEEE Xplore)

Hasil pemeriksaan menu langganan perpustakaan universitas (`university library subscription`, 2026-12-04) memastikan bahwa **Web of Science tidak tersedia pada langganan perpustakaan**, sedangkan **IEEE Xplore aktif dilanggan**. Sesuai `protokol_slr.md` §5–§6, pencarian pelengkap dilakukan di **IEEE Xplore** (filter: *Journals*, 2015–2026) dengan dua sub-pencarian ringkas agar memenuhi batas jumlah istilah IEEE:

- `string/S2_ieee_A1.txt` (istilah kesemrawutan spesifik A1 + CV)
- `string/S2_ieee_A2.txt` (objek spesifik A2 + konteks jalan + CV)
