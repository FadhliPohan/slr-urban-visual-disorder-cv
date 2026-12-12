# Kamus Ekstraksi Data dan Rubrik Mutu

> Sumber: `../00_protokol/protokol_slr.md` §4, §8, §10. Berlaku untuk `form_ekstraksi.csv` dan `penilaian_mutu.csv`.
> Aturan dasar: **catat persis seperti dilaporkan artikel**, sertakan lokasinya (`hal.`/`Tabel`/`Gbr.`), dan tulis
> `NR` (*not reported*) bila tidak dilaporkan. Jangan menebak atau menghitung ulang.

## A. Kolom `form_ekstraksi.csv`

| Kolom | RQ | Isi |
|---|---|---|
| `id_studi` | — | `S001`, `S002`, … (urut saat lolos teks penuh) |
| `id_rekaman` | — | id dari `rekaman_gabungan.csv` |
| `penulis`, `tahun`, `judul`, `jurnal`, `doi` | — | metadata dari ekspor resmi |
| `kuartil_sjr`, `tahun_sjr` | — | kuartil terbaik SJR dan tahun yang dirujuk (aturan tahun: protokol, D3) |
| `negara_data` | RQ3 | negara/kota asal citra; `multi` bila lebih dari satu (rinci di catatan) |
| `sumber_citra` | RQ3 | street-view (GSV/Baidu/Mapillary) / dashcam / kamera kendaraan / ponsel / UAV / campuran |
| `n_citra`, `n_anotasi` | RQ3 | jumlah persis; tandai bila **termasuk augmentasi** |
| `dataset_publik` | RQ3 | ya (nama + tautan) / tidak / atas permintaan |
| `metode_anotasi` | RQ3 | manual / semi-otomatis / tidak dijelaskan; jumlah anotator; uji kesepakatan? |
| `strategi_split` | RQ3 | rasio dan cara (acak per citra / per lokasi / per video / tidak dijelaskan) |
| `penanganan_leakage` | RQ3 | ya (cara) / dibahas / tidak |
| `kelas_asli` | RQ1 | nama kelas persis seperti di artikel, dipisah `;` |
| `kode_taksonomi` | RQ1 | kode protokol §3 untuk setiap kelas (VD-CAB, VD-ADV, …) |
| `definisi_kelas_ada` | RQ1 | ya / sebagian / tidak |
| `skema_campuran` | RQ1 | ya bila ada kelas RD-* bersama VD-* |
| `jenis_tugas` | RQ2 | klasifikasi citra / deteksi objek / segmentasi semantik / segmentasi instans / campuran |
| `keluarga_model` | RQ2 | mis. YOLOv5, Faster R-CNN, Swin, ResNet; semua yang diuji |
| `model_terbaik` | RQ2 | menurut penulis |
| `metrik` | RQ4 | daftar metrik yang dilaporkan |
| `subset_evaluasi` | RQ4 | test / validation / tidak dinyatakan |
| `nilai_dilaporkan` | RQ4 | nilai utama model terbaik + metrik + subset + lokasi (mis. `mAP@0.5=0.64 (test, Tabel 5)`) |
| `kinerja_per_kelas` | RQ4 | ya / tidak; bila ya, kelas terbaik dan terburuk |
| `kelas_tersulit` | RQ4 | kelas dengan kinerja terendah dan alasan menurut penulis |
| `fps`, `parameter`, `perangkat` | RQ4 | efisiensi, persis seperti dilaporkan |
| `uji_lintas_domain` | RQ5 | ya (lintas kota/negara/dataset) / tidak |
| `keterbatasan_dinyatakan` | RQ5 | ringkas, dari bagian keterbatasan artikel |
| `saran_lanjutan` | RQ5 | ringkas |
| `catatan` | — | hal penting lain; kutipan pendek beserta halaman |
| `pengekstrak`, `diverifikasi` | — | inisial; `diverifikasi` diisi pemilik untuk sampel 20% |

## B. Rubrik mutu (`penilaian_mutu.csv`)

Skor tiap butir: **1** = Ya, **0,5** = Sebagian, **0** = Tidak.

| Kode | Pertanyaan | 1 | 0,5 | 0 |
|---|---|---|---|---|
| QA1 | Tujuan dan masalah jelas? | tujuan dan pertanyaan eksplisit | tersirat | tidak jelas |
| QA2 | Kelas didefinisikan? | definisi atau pedoman anotasi per kelas | hanya nama kelas + contoh gambar | hanya nama kelas |
| QA3 | Dataset dideskripsikan? | sumber, lokasi, ukuran, dan distribusi kelas | sebagian | hampir tidak ada |
| QA4 | Split dan kebocoran? | split dijelaskan **dan** kebocoran ditangani/dibahas | split dijelaskan saja | tidak dijelaskan |
| QA5 | Metrik tepat dan subsetnya jelas? | metrik sesuai tugas, subset dinyatakan, ada per kelas | metrik sesuai tetapi subset/per kelas tidak ada | metrik tidak sesuai atau tidak jelas |
| QA6 | Ada pembanding? | ≥1 pembanding dengan protokol sama | pembanding dari literatur (protokol beda) | tidak ada |
| QA7 | Data/kode tersedia? | data **dan** kode | salah satu, atau atas permintaan | tidak |
| QA8 | Keterbatasan dibahas? | bagian/paragraf keterbatasan khusus | disinggung sekilas | tidak |

- **Ambang inklusi:** total ≥ 4,0 (EC12 bila di bawahnya).
- **Kelompok sensitivitas:** total ≥ 6,0.
- Setiap skor < 1 diberi bukti singkat di `catatan_bukti` (bagian/halaman).
