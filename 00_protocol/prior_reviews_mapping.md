# Pemetaan Tinjauan Terdahulu (F2 — Gerbang Kebaruan)

> Tanggal: **2026-12-04** · sumber data: `../01_pencarian/ekspor/F2_scopus_20261204_R1.csv` (`F2-01`, Scopus, string `F2_review_scopus.txt`, **108 rekaman**, rentang terbit 2015–2027).
> Tujuan: menguji apakah sudah ada Systematic Literature Review (SLR) atau survei yang identik cakupannya dengan protokol kita sebelum string pencarian final dikunci (PLAN.md F2).

---

## 1. Ringkasan hasil penyaringan 108 rekaman F2-01

Dari 108 rekaman yang tertangkap `F2-01` di Scopus:
- **14 tinjauan/survei bersinggungan** dengan analitik citra *street-level* / *street view*, atribut ruang jalan, persepsi perkotaan, teks reklame, kebersihan/sampah kota, atau kabel komunikasi (dipetakan pada Tabel §2).
- **1 studi primer yang salah diklasifikasikan Scopus sebagai `Review`** namun relevan dengan domain kabel–pohon: Oliveira, Buckeridge & Hirata Jr. (2023), *Trees - Structure and Function*, `10.1007/s00468-022-02305-0` ("Detecting tree and wire entanglements with deep learning", 1.001 citra GSV di São Paulo & Porto Alegre, Brasil). Dicatat sebagai kandidat untuk tahap *snowballing* / *other methods* (F7).
- **93 rekaman di luar domain** (terutama *computer vision syndrome* / oftalmologi / gangguan penglihatan klinis, *cross-view geo-localization*, *image stitching*, pelacakan olahraga, vegetasi/pohon semata, kebisingan kota, tinggi bangunan, atau studi primer dengan kata "survey" pada judul).

**Keputusan gerbang F2: LOLOS.** Tidak ditemukan satu pun SLR atau survei yang secara khusus memetakan deteksi/segmentasi/klasifikasi berbasis *computer vision / deep learning* untuk **kesemrawutan visual jalan** (*visual pollution* / *urban physical disorder*: kabel udara semrawut, reklame/spanduk/bendera liar, papan nama toko tak tertata, grafiti, dan skema campuran dengan kerusakan jalan).

---

## 2. Pemetaan tinjauan terdahulu yang bersinggungan

Semua angka dan cakupan diambil langsung dari abstrak dan metadata `F2_scopus_20261204_R1.csv`.

| # | Penulis (Tahun) | Jurnal / Prosiding | DOI | Jumlah studi / Cakupan | Fokus utama | Perbedaan dari SLR kita |
|---|---|---|---|---|---|---|
| 1 | Liu & Sevtsuk (2024) | *Cities* | `10.1016/j.cities.2024.105022` | 146 artikel, 104 atribut jalan | Tinjauan atribut jalan hasil CV bagi peneliti tata kota non-teknis (vegetasi, fasad, perabot jalan, pencahayaan, kendaraan) | **Paling dekat secara domain SVI+CV**, tetapi meninjau atribut ruang jalan secara umum dari sudut pandang tata kota; tidak memetakan taksonomi objek kesemrawutan (*visual pollution* / kabel / reklame liar), arsitektur detektor, protokol evaluasi, maupun kebocoran data (*data leakage*). |
| 2 | Ito et al. (2024) | *Cities* | `10.1016/j.cities.2024.105169` | 393 artikel (semi-otomatis NLP/LLM) | Persepsi visual perkotaan (keamanan, keindahan, dll.) dari data visual | Berfokus pada **persepsi subjektif manusia**, bukan deteksi/lokalisasi objek kesemrawutan fisik. |
| 3 | Dai et al. (2024) | *Int. J. Geogr. Inf. Sci.* | `10.1080/13658816.2024.2336034` | 96 studi (sebelum Okt 2023) | Alat *built environment auditing* (BEA) berbasis SVI (81,3% audit manual, 92,7% GSV) | Mayoritas audit **manual** untuk kesehatan lingkungan/tata kota; bukan tinjauan model DL/CV deteksi objek kesemrawutan. |
| 4 | Peng et al. (2026) | *Eng. Constr. Archit. Manag.* | `10.1108/ECAM-07-2025-1133` | 69 studi (2020–2025) | *Vision-Language Model* (VLM) untuk *street view analytics* secara umum | Terbatas pada **VLM** (multimodal LLM) untuk SVA umum; tidak membahas detektor objek klasik/YOLO/segmentasi maupun taksonomi kesemrawutan visual. |
| 5 | Jameel et al. (2026) | *Spatial Information Research* | `10.1007/s41324-026-00696-7` | 72 studi (2007–2025), STM | Penilaian *townscape* dan morfologi kota dengan AI/ML (juga versi prosiding IEEE 2025, `10.1109/AI-SI66213.2025.11341218`) | Fokus morfologi & estetika *townscape* (bentuk, vegetasi, *skyline*, *enclosure*), bukan deteksi elemen kesemrawutan visual. |
| 6 | Biljecki & Ito (2021) | *Landscape and Urban Planning* | `10.1016/j.landurbplan.2021.104217` | >600 artikel | Tinjauan umum penggunaan SVI dalam analitik perkotaan & GIS | Sengaja mengecualikan makalah algoritma CV murni; cakupan sangat luas lintas bidang tanpa fokus kesemrawutan visual. |
| 7 | Cinnamon & Jahiu (2021) | *ISPRS IJGI* | `10.3390/ijgi10070471` | Tinjauan naratif global | Citra panoramik *street-level* dalam 5 bidang riset perkotaan | Tidak mengulas deteksi objek kesemrawutan, dataset, maupun metrik evaluasi CV. |
| 8 | He & Li (2021) | *Environmental Challenges* | `10.1016/j.envc.2021.100090` | Tren 2010–2020 (hingga 341 publikasi/thn) | Penilaian lingkungan permukiman (*neighborhood*) dari SVI (termal, morfologi, persepsi, sosioekonomi) | Analisis bibliometrik/tren umum; bukan SLR teknis deteksi objek kesemrawutan. |
| 9 | Li et al. (2022) | *Buildings* | `10.3390/buildings12081167` | Tinjauan sistematis adopsi SVI | Kerangka adopsi inovasi SVI di lingkungan binaan | Fokus faktor adopsi SVI, bukan taksonomi/metode deteksi kesemrawutan. |
| 10 | Carvalho & Pires (2026) | *J. Environ. Manage.* | `10.1016/j.jenvman.2026.130751` | Tinjauan terstruktur | Teknologi pintar untuk **kebersihan jalan & pengelolaan sampah** perkotaan (IoT, UAV, SVI, ML) | Terbatas pada **sampah/kebersihan jalan**; tidak mencakup kabel udara, reklame/spanduk liar, papan nama, maupun grafiti. |
| 11 | Liao & Lin (2026/2027) | *J. Transport and Health* | `10.1016/j.jth.2026.102488` | 55 studi (*scoping review*) | Risiko jatuh pejalan kaki di trotoar (kerusakan permukaan, hambatan trotoar) | Fokus keselamatan pejalan kaki & kerusakan trotoar, bukan kesemrawutan visual koridor jalan. |
| 12 | Ye et al. (2025) | *Appl. Spatial Anal. Policy* | `10.1007/s12061-025-09653-7` | Tinjauan sistematis | SVI dalam analisis kecelakaan lalu lintas dan keselamatan jalan | Fokus fitur keselamatan jalan & kecelakaan, bukan kesemrawutan visual. |
| 13 | Rainarli et al. (2021) | *Computer Science Review* | `10.1016/j.cosrev.2021.100434` | Tinjauan 10 tahun | *Scene text detection* pada gambar alami (termasuk papan iklan/rambu) | Fokus deteksi/pembacaan teks (OCR), bukan pendeteksian reklame/spanduk sebagai gangguan visual (EC3). |
| 14 | Chen et al. (2025) | *Laser & Optoelectron. Prog.* | `10.3788/LOP251180` | Tinjauan (berbahasa Mandarin) | Operasi & pemeliharaan kabel optik komunikasi (OTDR, DOFS, UAV) | Fokus pemeliharaan teknis kabel serat optik (patah/rugi tekukan), bukan kesemrawutan visual kabel di ruang jalan. |

---

## 3. Rumusan kebaruan SLR (sempit, didahului apa yang sudah ada)

Tinjauan sistematis mengenai citra *street-level* dan *computer vision* untuk studi perkotaan sudah berkembang pesat — mencakup analitik SVI dan GIS secara umum (Biljecki & Ito, 2021; Cinnamon & Jahiu, 2021; Li et al., 2022), persepsi visual perkotaan (Ito et al., 2024), audit lingkungan binaan (Dai et al., 2024), katalog atribut jalan untuk perencanaan kota (Liu & Sevtsuk, 2024), analitik SVI berbasis VLM (Peng et al., 2026), penilaian *townscape* (Jameel et al., 2026), hingga teknologi pintar pengelolaan sampah jalan (Carvalho & Pires, 2026).

Namun, dari pencarian tinjauan terdahulu di Scopus (2015–2026), **belum ditemukan SLR yang secara khusus mensintesis metode *computer vision / deep learning* untuk mengenali, melokalisasi, atau mensegmentasi elemen kesemrawutan visual jalan** (*visual pollution* dan *urban physical disorder* seperti kabel udara semrawut, reklame/spanduk/papan nama tak tertata, grafiti, serta skema campuran dengan kerusakan perkerasan) dengan menelaah secara bersamaan:
1. **Fragmentasi terminologi dan taksonomi kelas** lintas literatur *visual pollution*, *urban physical disorder*, dan deteksi objek tunggal;
2. **Paradigma tugas & arsitektur** (klasifikasi citra vs deteksi kotak pembatas vs segmentasi) beserta tantangan objek tipis/memanjang dan tumpang tindih;
3. **Karakteristik dataset, cakupan geografis, protokol anotasi, dan risiko kebocoran data (*data leakage*)** akibat pemisahan acak pada citra *street-view* atau bingkai video berurutan;
4. **Keterbandingan metrik dan protokol evaluasi** (termasuk pelaporan subset uji vs validasi dan kinerja per kelas).

Rumusan RQ1–RQ5 pada `protokol_slr.md` dengan demikian **tetap sah dan tidak tumpang tindih** dengan tinjauan yang sudah ada.
