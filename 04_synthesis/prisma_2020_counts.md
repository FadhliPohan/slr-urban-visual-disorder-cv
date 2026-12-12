# Angka Diagram Alir PRISMA 2020 (Dihitung Otomatis)

> Dihasilkan otomatis oleh `../skrip/sintesis_dan_grafik.py` pada 2026-12-06 dari berkas sumber resmi.
> Verifikasi aritmetika internal: **LOLOS** (`117 - 4 = 113`; `113 - 73 = 40`; `40 - 9 = 31`; `(31 - 10) + 4 (F7) - 0 = 25`).

## Identifikasi — database

| Butir | Nilai | Sumber |
|---|---:|---|
| Rekaman dari Scopus (`F4-01`, string `S2_scopus.txt`) | 96 | `01_pencarian/log_pencarian.csv` |
| Rekaman dari Web of Science Core Collection | 0 *(tidak tersedia pada langganan perpustakaan)* | `00_protokol/protokol_slr.md` §5 |
| Rekaman dari IEEE Xplore (`F4-02a` + `F4-02b`, Journals 2015–2026) | 21 | `01_pencarian/log_pencarian.csv` |
| **Total rekaman teridentifikasi dari database** | **117** | `02_penyaringan/ringkasan_dedup.json` |
| Dihapus sebelum penyaringan: duplikat (seluruhnya via DOI) | 4 | `02_penyaringan/duplikat_dihapus.csv` |
| Dihapus sebelum penyaringan: alasan lain | 0 | — |

## Penyaringan — jalur database

| Butir | Nilai | Sumber |
|---|---:|---|
| Rekaman disaring (judul/abstrak) | 113 | `02_penyaringan/penyaringan_judul_abstrak.csv` |
| Rekaman dieksklusi (judul/abstrak) | 73 (EC2: 4, EC3: 7, EC4: 3, EC5: 1, EC6: 1, EC7: 7, EC8: 1, EC9: 49) | idem |
| Laporan dicari teks penuhnya (pasca-rekonsiliasi F5) | 40 | `02_penyaringan/penyaringan_teks_penuh.csv` |
| Laporan tidak dapat diambil (`EC11`) | 9 | idem + `daftar_unduhan_manual_ec11.md` |
| Laporan dinilai kelayakannya (teks penuh / cache terverifikasi) | 31 | idem |
| Laporan dieksklusi setelah penilaian teks penuh | 10 (EC4: 1, EC7: 3, EC8: 2, EC9: 4 (EC12 mutu <4.0: 0)) | idem + `03_ekstraksi/penilaian_mutu.csv` |

## Identifikasi — metode lain (*snowballing* F7 + F2 salah-indeks)

| Butir | Nilai | Sumber |
|---|---:|---|
| Referensi mundur (*backward snowballing* OpenAlex, mentah / artikel 2015–2026) | 818 / 427 | `02_penyaringan/ringkasan_f7.json` |
| Sitasi maju (*forward snowballing* OpenAlex, artikel 2015–2026) | 380 | idem |
| Bonus studi primer salah-indeks sebagai `Review` di `F2-01` (Oliveira et al., 2022) | 1 | `00_protokol/tinjauan_terdahulu.md` |
| Kandidat artikel jurnal Inggris unik baru (pasca-dedup vs 113 database) | 743 | `02_penyaringan/ringkasan_f7.json` |
| Dieksklusi pada penyaringan awal judul/abstrak F7 | 734 (703 di luar domain/non-CV + 31 kandidat kuat: EC10: 3, EC3: 2, EC5: 1, EC7: 5, EC8: 9, EC9: 11) | `02_penyaringan/snowballing_f7.csv` |
| Laporan F7 dicari teks penuhnya | 9 | idem |
| Laporan F7 tidak dapat diambil (`EC11`) | 1 | idem + `daftar_unduhan_manual_ec11.md` |
| Laporan F7 dinilai kelayakan teks penuhnya | 8 | idem |
| Laporan F7 dieksklusi pasca-penilaian teks penuh | 4 (EC7: 1, EC9: 3) | idem |
| Studi tambahan inklusi dari F7 | 4 | idem |

## Inklusi final

| Butir | Nilai |
|---|---|
| **Total studi inklusi dalam tinjauan sistematis** | **25** (`S001`–`S025`: `21` database + `4` F7) |
| Studi kelompok sensitivitas mutu tinggi (`QA >= 6,0`) | 8 (`S002`, `S006`, `S011`, `S013`, `S018`, `S019`, `S023`, `S025`) |
| Sebaran kuartil SJR (sekunder 2025) | Q1: 20, Q2: 5, Q3–Q4: 0 |
| Kesepakatan penyaringan (Cohen's κ) | Sampel stratifikasi (n = 32: 20 pasti + 12 RAGU): kesepakatan = 78.1%, **Cohen's κ = 0.569**; sub-sampel pasti non-RAGU (n = 20): kesepakatan = 90.0%, **Cohen's κ = 0.733** (`02_penyaringan/ringkasan_kappa.json`) |
