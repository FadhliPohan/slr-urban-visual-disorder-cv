# Kode Keputusan Penyaringan

> Sumber: `../00_protokol/protokol_slr.md` §7. Kode dipakai di `penyaringan_judul_abstrak.csv` dan
> `penyaringan_teks_penuh.csv`. Satu rekaman diberi **satu kode eksklusi utama**, yaitu yang pertama terpenuhi menurut
> urutan tabel. Ini supaya angka per alasan di diagram PRISMA tidak dobel.

## Keputusan

| Kode | Arti |
|---|---|
| `INC` | lolos ke tahap berikutnya |
| `EXC` | dieksklusi; wajib diisi kode EC |
| `RAGU` | hanya di tahap judul/abstrak; otomatis divalidasi pemilik dan **diloloskan** bila tetap ragu |

## Kode eksklusi (urutan prioritas)

| Kode | Alasan | Tahap yang biasanya menangkap |
|---|---|---|
| EC10 | Duplikat atau versi perluasan | dedup / teks penuh |
| EC8 | Bukan artikel jurnal (konferensi, bab buku, tesis, preprint, editorial, **tinjauan**) | judul/abstrak |
| EC9 | Iklan digital/web, *signage* dalam ruangan, domain non-jalan | judul/abstrak |
| EC2 | Rambu, marka, atau lampu lalu lintas | judul/abstrak |
| EC3 | *Scene text* atau pengenalan merek tanpa tujuan kesemrawutan | judul/abstrak |
| EC4 | Inspeksi saluran listrik dari udara atau tanpa konteks ruang jalan | judul/abstrak |
| EC6 | Citra satelit/penginderaan jauh tanpa elemen tingkat jalan | judul/abstrak |
| EC1 | Hanya kerusakan perkerasan | judul/abstrak |
| EC5 | Deteksi sampah murni, tidak dibingkai sebagai *visual pollution/disorder* | judul/abstrak |
| EC7 | Tanpa model CV (persepsi, kuesioner, penilaian manual) | judul/abstrak / teks penuh |
| EC11 | Teks penuh tidak dapat diakses (*not retrieved*) | teks penuh |
| EC12 | Skor mutu < 4,0 | penilaian mutu |

Tinjauan (bagian dari EC8) tidak dibuang dari proyek. Tinjauan dicatat terpisah untuk F2 dan *snowballing* mundur.
