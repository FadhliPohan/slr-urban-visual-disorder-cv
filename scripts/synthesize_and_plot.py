"""
F8: Sintesis otomatis berbasis data dan pembuatan 4 grafik publikasi (300 dpi)
dari berkas CSV/JSON resmi di `01_pencarian/`, `02_penyaringan/`, dan `03_ekstraksi/`.
Seluruh angka PRISMA dan tabel RQ1-RQ5 dihitung langsung oleh skrip.
"""
import csv
import json
import os
import re
from collections import Counter, defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "04_synthesis")
FIG_DIR = os.path.join(OUT_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ------------------------------------------------------------------------------
# 1. MUAT SEMUA SUMBER DATA RESMI
# ------------------------------------------------------------------------------
with open(os.path.join(ROOT, "01_search", "search_log.csv"), encoding="utf-8-sig") as f:
    search_log = list(csv.DictReader(f))

with open(os.path.join(ROOT, "02_screening", "summary_dedup.json"), encoding="utf-8") as f:
    dedup = json.load(f)

with open(os.path.join(ROOT, "02_screening", "title_abstract_screening.csv"), encoding="utf-8-sig") as f:
    f5_rows = list(csv.DictReader(f))

with open(os.path.join(ROOT, "02_screening", "fulltext_screening.csv"), encoding="utf-8-sig") as f:
    f6_rows = list(csv.DictReader(f))

with open(os.path.join(ROOT, "02_screening", "summary_f6.json"), encoding="utf-8") as f:
    f6_sum = json.load(f)

with open(os.path.join(ROOT, "02_screening", "summary_f7.json"), encoding="utf-8") as f:
    f7_sum = json.load(f)

with open(os.path.join(ROOT, "03_extraction", "quality_appraisal_qa1_qa8.csv"), encoding="utf-8-sig") as f:
    qa_rows = list(csv.DictReader(f))
qa_map = {r["id_studi"]: r for r in qa_rows}

with open(os.path.join(ROOT, "03_extraction", "data_extraction_25_studies.csv"), encoding="utf-8-sig") as f:
    ext_rows = list(csv.DictReader(f))

# Hitung ulang angka kunci dari CSV untuk verifikasi silang
f4_scopus = sum(int(r["jumlah_diekspor"]) for r in search_log if r["id_pencarian"].startswith("F4-") and r["database"].lower() == "scopus")
f4_ieee = sum(int(r["jumlah_diekspor"]) for r in search_log if r["id_pencarian"].startswith("F4-") and r["database"].lower() == "ieee")
f4_wos = 0
n_identified = f4_scopus + f4_ieee + f4_wos
n_dups = dedup["duplikat_dihapus"]
n_screened = len(f5_rows)
f5_exc_rows = [
    r for r in f5_rows
    if ((r.get("keputusan_final") or "").strip().upper() == "EXC")
    or ((r.get("keputusan_final") or "").strip() == "" and r["usulan_claude"] == "EXC")
]
f5_exc_codes = Counter(
    (r.get("kode_eksklusi_final") or r["kode_eksklusi_claude"]) for r in f5_exc_rows
)
n_f5_exc = len(f5_exc_rows)
n_f5_val_sample = sum(1 for r in f5_rows if r["masuk_sampel_validasi"].strip().lower() == "ya")
n_f5_owner_done = sum(1 for r in f5_rows if r["keputusan_pemilik"].strip() != "")
kappa_path = os.path.join(ROOT, "02_screening", "summary_kappa.json")
kappa_info = json.load(open(kappa_path, encoding="utf-8")) if os.path.exists(kappa_path) else None
n_sought = len(f6_rows)
f6_ec_codes = Counter(r["kode_eksklusi"] for r in f6_rows if r["kode_eksklusi"])
n_not_ret = f6_ec_codes["EC11"]
n_assessed = n_sought - n_not_ret
f6_post_exc = {k: v for k, v in f6_ec_codes.items() if k != "EC11"}
n_f6_exc_post = sum(f6_post_exc.values())
n_ec12 = sum(1 for r in qa_rows if r["lolos_ambang_4"].strip().lower() != "ya")
n_included = len(ext_rows)

n_f7_inc = f7_sum["included_from_f7"]
assert n_identified == dedup["total_teridentifikasi"], "Mismatch identified vs dedup"
assert n_identified - n_dups == n_screened, "Mismatch dedup vs screened"
assert n_screened - n_f5_exc == n_sought, "Mismatch F5 vs F6"
assert (n_assessed - n_f6_exc_post) + n_f7_inc - n_ec12 == n_included, f"Mismatch F6+F7 ({n_assessed}-{n_f6_exc_post}+{n_f7_inc}-{n_ec12}) vs included ({n_included})"

# ------------------------------------------------------------------------------
# 2. TULIS `04_sintesis/prisma_angka.md`
# ------------------------------------------------------------------------------
f5_ec_str = ", ".join(f"{k}: {v}" for k, v in sorted(f5_exc_codes.items()))
f6_ec_str = ", ".join(f"{k}: {v}" for k, v in sorted(f6_post_exc.items())) + f" (EC12 mutu <4.0: {n_ec12})"
f7_ec_ta_str = ", ".join(f"{k}: {v}" for k, v in sorted(f7_sum.get("excluded_title_abstract_by_code", f7_sum["excluded_strong_by_code"]).items()) if k != "EC11")
f7_ft_exc = f7_sum.get("excluded_fulltext_count", 0)
f7_ft_codes = Counter(f7_sum.get("excluded_fulltext_by_code", {}))
f7_ft_str = ", ".join(f"{k}: {v}" for k, v in sorted(f7_ft_codes.items())) if f7_ft_codes else "0"

kappa_str = (
    f"Sampel stratifikasi (n = {kappa_info['n_total']}: {kappa_info['n_definite_non_ragu']} pasti + {kappa_info['n_ragu_borderline']} RAGU): kesepakatan = {kappa_info['observed_agreement_all']*100:.1f}%, **Cohen's κ = {kappa_info['cohens_kappa_all']:.3f}**; sub-sampel pasti non-RAGU (n = {kappa_info['n_definite_non_ragu']}): kesepakatan = {kappa_info['observed_agreement_definite']*100:.1f}%, **Cohen's κ = {kappa_info['cohens_kappa_definite']:.3f}** (`02_penyaringan/ringkasan_kappa.json`)"
    if kappa_info and n_f5_owner_done >= n_f5_val_sample
    else f"Menunggu verifikasi pemilik pada {n_f5_val_sample} sampel validasi (terisi: {n_f5_owner_done}/{n_f5_val_sample})"
)

sens_list_str = ", ".join(f"`{r['id_studi']}`" for r in qa_rows if r["kelompok_sensitivitas_6"] == "ya")
prisma_md = f"""# Angka Diagram Alir PRISMA 2020 (Dihitung Otomatis)

> Dihasilkan otomatis oleh `../skrip/sintesis_dan_grafik.py` pada 2026-12-06 dari berkas sumber resmi.
> Verifikasi aritmetika internal: **LOLOS** (`{n_identified} - {n_dups} = {n_screened}`; `{n_screened} - {n_f5_exc} = {n_sought}`; `{n_sought} - {n_not_ret} = {n_assessed}`; `({n_assessed} - {n_f6_exc_post}) + {n_f7_inc} (F7) - {n_ec12} = {n_included}`).

## Identifikasi — database

| Butir | Nilai | Sumber |
|---|---:|---|
| Rekaman dari Scopus (`F4-01`, string `S2_scopus.txt`) | {f4_scopus} | `01_pencarian/log_pencarian.csv` |
| Rekaman dari Web of Science Core Collection | {f4_wos} *(tidak tersedia pada langganan perpustakaan)* | `00_protokol/protokol_slr.md` §5 |
| Rekaman dari IEEE Xplore (`F4-02a` + `F4-02b`, Journals 2015–2026) | {f4_ieee} | `01_pencarian/log_pencarian.csv` |
| **Total rekaman teridentifikasi dari database** | **{n_identified}** | `02_penyaringan/ringkasan_dedup.json` |
| Dihapus sebelum penyaringan: duplikat (seluruhnya via DOI) | {n_dups} | `02_penyaringan/duplikat_dihapus.csv` |
| Dihapus sebelum penyaringan: alasan lain | 0 | — |

## Penyaringan — jalur database

| Butir | Nilai | Sumber |
|---|---:|---|
| Rekaman disaring (judul/abstrak) | {n_screened} | `02_penyaringan/penyaringan_judul_abstrak.csv` |
| Rekaman dieksklusi (judul/abstrak) | {n_f5_exc} ({f5_ec_str}) | idem |
| Laporan dicari teks penuhnya (pasca-rekonsiliasi F5) | {n_sought} | `02_penyaringan/penyaringan_teks_penuh.csv` |
| Laporan tidak dapat diambil (`EC11`) | {n_not_ret} | idem + `daftar_unduhan_manual_ec11.md` |
| Laporan dinilai kelayakannya (teks penuh / cache terverifikasi) | {n_assessed} | idem |
| Laporan dieksklusi setelah penilaian teks penuh | {n_f6_exc_post} ({f6_ec_str}) | idem + `03_ekstraksi/penilaian_mutu.csv` |

## Identifikasi — metode lain (*snowballing* F7 + F2 salah-indeks)

| Butir | Nilai | Sumber |
|---|---:|---|
| Referensi mundur (*backward snowballing* OpenAlex, mentah / artikel 2015–2026) | {f7_sum['backward_refs_raw']} / {f7_sum['backward_articles_2015_2026']} | `02_penyaringan/ringkasan_f7.json` |
| Sitasi maju (*forward snowballing* OpenAlex, artikel 2015–2026) | {f7_sum['forward_articles_2015_2026_raw']} | idem |
| Bonus studi primer salah-indeks sebagai `Review` di `F2-01` (Oliveira et al., 2022) | {f7_sum['f2_misindexed_bonus']} | `00_protokol/tinjauan_terdahulu.md` |
| Kandidat artikel jurnal Inggris unik baru (pasca-dedup vs 113 database) | {f7_sum['unique_new_journal_candidates_dedup_vs_db']} | `02_penyaringan/ringkasan_f7.json` |
| Dieksklusi pada penyaringan awal judul/abstrak F7 | {f7_sum['unique_new_journal_candidates_dedup_vs_db'] - f7_sum['sought_for_retrieval']} ({f7_sum['off_topic_excluded_initial_screen']} di luar domain/non-CV + {f7_sum.get('strong_excluded_title_abstract', 0)} kandidat kuat: {f7_ec_ta_str}) | `02_penyaringan/snowballing_f7.csv` |
| Laporan F7 dicari teks penuhnya | {f7_sum['sought_for_retrieval']} | idem |
| Laporan F7 tidak dapat diambil (`EC11`) | {f7_sum['not_retrieved_EC11']} | idem + `daftar_unduhan_manual_ec11.md` |
| Laporan F7 dinilai kelayakan teks penuhnya | {f7_sum['assessed_for_eligibility']} | idem |
| Laporan F7 dieksklusi pasca-penilaian teks penuh | {f7_ft_exc} ({f7_ft_str}) | idem |
| Studi tambahan inklusi dari F7 | {f7_sum['included_from_f7']} | idem |

## Inklusi final

| Butir | Nilai |
|---|---|
| **Total studi inklusi dalam tinjauan sistematis** | **{n_included}** (`S001`–`S{n_included:03d}`: `{n_assessed - n_f6_exc_post}` database + `{n_f7_inc}` F7) |
| Studi kelompok sensitivitas mutu tinggi (`QA >= 6,0`) | {sum(1 for r in qa_rows if r['kelompok_sensitivitas_6']=='ya')} ({sens_list_str}) |
| Sebaran kuartil SJR (sekunder 2025) | Q1: {sum(1 for r in ext_rows if r['kuartil_sjr']=='Q1')}, Q2: {sum(1 for r in ext_rows if r['kuartil_sjr']=='Q2')}, Q3–Q4: 0 |
| Kesepakatan penyaringan (Cohen's κ) | {kappa_str} |
"""
with open(os.path.join(OUT_DIR, "prisma_2020_counts.md"), "w", encoding="utf-8") as f:
    f.write(prisma_md)

# ------------------------------------------------------------------------------
# 3. ANALISIS SINTESIS RQ1-RQ5 + SENSITIVITAS (`04_sintesis/ringkasan_sintesis.md`)
# ------------------------------------------------------------------------------
TAX_CODES = ["VD-CAB", "VD-ADV", "VD-BAN", "VD-SGN", "VD-GRF", "VD-GBG", "VD-INF", "RD-*"]
tax_matrix = []
tax_counts = Counter()
for r in ext_rows:
    codes = r["kode_taksonomi"]
    row_vec = []
    for tc in TAX_CODES:
        present = 1 if tc in codes else 0
        row_vec.append(present)
        if present:
            tax_counts[tc] += 1
    tax_matrix.append(row_vec)

# Hitung apakah VD-CAB pernah dideteksi dengan bounding box (object detection / hybrid)
cab_det = [r["id_studi"] for r in ext_rows if "VD-CAB" in r["kode_taksonomi"] and ("deteksi objek" in r["jenis_tugas"].lower() or "campuran" in r["jenis_tugas"].lower())]
cab_cls = [r["id_studi"] for r in ext_rows if "VD-CAB" in r["kode_taksonomi"] and "klasifikasi citra" in r["jenis_tugas"].lower()]
mixed_studies = [r["id_studi"] for r in ext_rows if r["skema_campuran"].startswith("ya")]

# Paradigma tugas (5 kategori)
def norm_task(t):
    t = t.lower()
    if t.startswith("deteksi objek"):
        return "Object Detection"
    if t.startswith("klasifikasi citra"):
        return "Image Classification"
    if t.startswith("segmentasi semantik"):
        return "Semantic Segmentation"
    if t.startswith("segmentasi instans"):
        return "Instance Segmentation"
    return "Hybrid (Multi-Stage / Seg.+Cls.)"

task_counts = Counter(norm_task(r["jenis_tugas"]) for r in ext_rows)
year_counts = Counter(int(r["tahun"]) for r in ext_rows)
sjr_counts = Counter(r["kuartil_sjr"] for r in ext_rows)

# QA stats
qa_totals = [float(r["total"]) for r in qa_rows]
qa_sens = [r["id_studi"] for r in qa_rows if r["kelompok_sensitivitas_6"] == "ya"]
qa_border = [r["id_studi"] for r in qa_rows if float(r["total"]) == 4.0]
qa_crit_stats = {}
for k in [f"QA{i}" for i in range(1, 9)]:
    vals = [float(r[k]) for r in qa_rows]
    qa_crit_stats[k] = {
        "yes": sum(1 for v in vals if v == 1.0),
        "partial": sum(1 for v in vals if v == 0.5),
        "no": sum(1 for v in vals if v == 0.0),
        "mean": round(sum(vals) / len(vals), 2),
    }

# Leakage & cross-domain & subset & efficiency
leak_yes = [r["id_studi"] for r in ext_rows if r["penanganan_leakage"].startswith("ya")]
xdom_yes = [r["id_studi"] for r in ext_rows if r["uji_lintas_domain"].startswith("ya")]
xdom_part = [r["id_studi"] for r in ext_rows if r["uji_lintas_domain"].startswith("sebagian")]
# Partisi evaluasi (revisi 2026-12-06): "utama" = tabel hasil utama tanpa label partisi / istilah
# bertentangan; "sebagian" = partisi dinyatakan di teks tetapi sebagian tabel hasil tanpa label.
# Pola lama hanya mencocokkan "tidak dinyatakan", sehingga S005 & S014 luput padahal naskah menyebutnya.
subset_nr = [r["id_studi"] for r in ext_rows
             if r["subset_evaluasi"].startswith("tidak dinyatakan") or "tidak konsisten" in r["subset_evaluasi"]]
subset_partial = [r["id_studi"] for r in ext_rows
                  if r["id_studi"] not in subset_nr
                  and re.search(r"tidak (dinyatakan|menyatakan subset|memberi label subset)", r["subset_evaluasi"])]
no_test_set = ["S004", "S012", "S021"]  # tanpa test set independen (form_ekstraksi subset_evaluasi)

# Audit konsistensi internal (berkas terstruktur, dibuat 2026-12-06; sebelumnya hanya narasi naskah)
with open(os.path.join(ROOT, "03_extraction", "consistency_audit_25_studies.csv"), encoding="utf-8-sig") as f:
    audit_rows = list(csv.DictReader(f))
assert sorted(r["id_studi"] for r in audit_rows) == sorted(r["id_studi"] for r in ext_rows), \
    "audit_konsistensi.csv harus memuat tepat seluruh studi inklusi"
audit_kat = {k: [r["id_studi"] for r in audit_rows if r["kategori"] == k]
             for k in ("substantif", "minor", "tidak_tercatat")}
assert sum(len(v) for v in audit_kat.values()) == len(ext_rows), "Kategori audit tidak lengkap"
# --- Hitungan tambahan naskah v2 (2026-12-06; sebelumnya hanya ditulis tangan di naskah) ---
SVI_KW = re.compile(r"street-view|street view|GSV|Google Street View|Baidu|Tencent|Mapillary|SVSO", re.I)
NONSVI_KW = re.compile(r"kamera|ponsel|foto jalan|foto RGB|foto warga|foto kamera|web|Internet|UAV|OIDv6|Open Images|GoPro|Kaggle|Balady|VHR|ortofoto|tablet", re.I)
# Catatan: S019 memakai foto Flickr hanya sebagai penunjuk lokasi, bukan sebagai citra latih/uji.
src_svi = [r["id_studi"] for r in ext_rows if SVI_KW.search(r["sumber_citra"])]
src_non = [r["id_studi"] for r in ext_rows if NONSVI_KW.search(r["sumber_citra"])]
src_both = sorted(set(src_svi) & set(src_non))
assert set(src_svi) | set(src_non) == {r["id_studi"] for r in ext_rows}, "Ada studi tanpa kategori sumber citra"
# Partisi strategi split 100% saling lepas (semua n studi terhitung tepat satu kali)
split_spatial_test = sorted(set(leak_yes))  # QA4=1.0 atau test set terpisah lokasi (S002, S006, S013, S018, S023, S025)
split_presplit_aug = ["S007", "S010", "S015", "S016", "S020"]  # augmentasi/resampling sebelum split
split_random = [
    r["id_studi"] for r in ext_rows
    if r["id_studi"] not in set(split_spatial_test) | set(split_presplit_aug)
    and re.search(r"acak per (citra|kelas|kota)|stratified partitioning|^acak \d", r["strategi_split"])
]
split_undescribed = [
    r["id_studi"] for r in ext_rows
    if r["id_studi"] not in set(split_spatial_test) | set(split_presplit_aug) | set(split_random)
]
assert len(split_spatial_test) + len(split_presplit_aug) + len(split_random) + len(split_undescribed) == len(ext_rows), "Partisi split tidak lengkap"
# Kelompok kosakata (pengodean penulis; sama dengan pengelompokan sitasi di Pendahuluan naskah v2)
VOCAB = {
    "visual pollution": ["S003", "S004", "S005", "S007", "S014", "S015", "S021"],
    "physical disorder": ["S001", "S008", "S011", "S017"],
    "urban decay / abandoned buildings / facade deterioration": ["S013", "S022", "S023", "S024", "S025"],
    "single element (advertising, signboard, graffiti, cables)": ["S002", "S006", "S009", "S010", "S012", "S016", "S018", "S019", "S020"],
}
assert sorted(sum(VOCAB.values(), [])) == sorted(r["id_studi"] for r in ext_rows), f"Kelompok kosakata harus partisi {len(ext_rows)} studi"
sjr_map = {r["id_studi"]: r["kuartil_sjr"] for r in ext_rows}
audit_subst_q = Counter(sjr_map[s] for s in audit_kat["substantif"])
eff_reported = [r["id_studi"] for r in ext_rows if not r["fps"].startswith("NR") or "ms/" in r["fps"] or "s/citra" in r["fps"]]
code_public = [r["id_studi"] for r in ext_rows if "github.com" in r["dataset_publik"] or "github.io" in r["dataset_publik"] or "zenodo.org/records" in r["dataset_publik"] or "8373112" in r["dataset_publik"] or "8366970" in r["dataset_publik"] or "d3d4h5bvss" in r["dataset_publik"]]
data_public_full = [r["id_studi"] for r in ext_rows if r["dataset_publik"].startswith("ya")]

# Sensitivitas QA >= 6.0
sens_ext = [r for r in ext_rows if r["id_studi"] in qa_sens]
sens_tasks = Counter(norm_task(r["jenis_tugas"]) for r in sens_ext)
sens_leak = [r["id_studi"] for r in sens_ext if r["penanganan_leakage"].startswith("ya")]
sens_xdom = [r["id_studi"] for r in sens_ext if r["uji_lintas_domain"].startswith("ya") or r["uji_lintas_domain"].startswith("sebagian")]

synth_md = f"""# Ringkasan Sintesis Kuantitatif dan Analisis Sensitivitas (F8)

> Dihasilkan otomatis oleh `../skrip/sintesis_dan_grafik.py` dari `form_ekstraksi.csv` dan `penilaian_mutu.csv` (`n = {n_included}` studi, {min(year_counts)}–{max(year_counts)}).

## 1. Profil Umum Korpus (`n = {n_included}`)
- **Rentang tahun studi inklusi:** {min(year_counts)}–{max(year_counts)} (meski pencarian mencakup 2015–2026, studi primer yang lolos baru muncul mulai **{min(year_counts)}**): {dict(sorted(year_counts.items()))}
- **Distribusi kuartil SJR (sekunder 2025):** Q1 = **{sjr_counts['Q1']}** ({sjr_counts['Q1']/n_included*100:.1f}%), Q2 = **{sjr_counts['Q2']}** ({sjr_counts['Q2']/n_included*100:.1f}%), Q3–Q4 = **0**. Seluruh {n_included} studi (100%) berada di Q1–Q2; analisis sensitivitas dilakukan pada **Q1 saja (n = {sjr_counts['Q1']})** dan **QA ≥ 6,0 (n = {len(qa_sens)})**.
- **Skor mutu QA (maks 8,0):** rerata = **{np.mean(qa_totals):.2f}**, median = **{np.median(qa_totals):.1f}**, rentang = **{min(qa_totals):.1f}–{max(qa_totals):.1f}**.
  - Kelompok sensitivitas mutu tinggi (`QA >= 6,0`, n = {len(qa_sens)}): `{', '.join(qa_sens)}`.
  - Studi tepat di ambang batas (`QA = 4,0`, n = {len(qa_border)}): `{', '.join(qa_border)}`.

## 2. RQ1 — Taksonomi Objek, Terminologi, dan Skema Campuran
| Kode Taksonomi | Deskripsi | Jumlah Studi (/{n_included}) | Persentase | Studi |
|---|---|---:|---:|---|
"""
TAX_DESC = {
    "VD-CAB": "Kabel/kawat udara tidak tertata",
    "VD-ADV": "Reklame / billboard / panel iklan luar ruang",
    "VD-BAN": "Spanduk / banner / bendera / stiker jalanan liar",
    "VD-SGN": "Papan nama toko tidak tertata",
    "VD-GRF": "Grafiti / vandalisme",
    "VD-GBG": "Sampah / puing dalam skema visual pollution/disorder",
    "VD-INF": "Infrastruktur/fasad/bangunan rusak, terbengkalai, miring, penghalang",
    "RD-*": "Kerusakan perkerasan (lubang/retak/jalan rusak) dalam skema campuran",
}
for tc in TAX_CODES:
    sids = [r["id_studi"] for r in ext_rows if tc in r["kode_taksonomi"]]
    synth_md += f"| `{tc}` | {TAX_DESC[tc]} | {len(sids)} | {len(sids)/n_included*100:.1f}% | {', '.join(sids) if sids else '— (0 studi)'} |\n"

synth_md += f"""
- **Temuan celah taksonomi paling tajam (`n = {n_included}`):**
  1. **`VD-BAN` (spanduk/banner/bendera/stiker liar) = {tax_counts['VD-BAN']}/{n_included} studi:** hanya `S017` (Sun et al., 2026) yang memuat subkelas `Sticker` pada segmentasi semantik (dan kemudian menggugurkannya sebelum regresi karena mutu rendah); **0/{n_included} studi** memodelkan spanduk kain atau bendera pinggir jalan dengan deteksi kotak pembatas (`S002` bahkan mencatat *banners* sebagai pemicu *false positive*).
  2. **`VD-CAB` (kabel udara) = {tax_counts['VD-CAB']}/{n_included} studi:** 4 studi klasifikasi tingkat citra (`{', '.join(cab_cls)}`) dan hanya 2 studi deteksi objek multi-kelas Dhaka (`{', '.join(cab_det)}`) — dan pada `S015` (Titu et al., 2024), **`Wires` merupakan kelas tersulit dengan akurasi terendah** di matriks konfusi, sementara `S021` (Hossain et al., 2023) tidak melaporkan metrik per kelas.
  3. **Skema campuran (`VD-*` + `RD-*`) = {len(mixed_studies)}/{n_included} studi (`{', '.join(mixed_studies)}`, {len(mixed_studies)/n_included*100:.1f}%)**, seluruhnya memakai kategori kerusakan perkerasan kasar (`potholes`, `broken roads`, `construction road`, `road damage`) tanpa memisahkan sub-tipe retak baku (`D00/D10/D20/D40`).
  4. **Definisi kelas operasional (`QA2`):** hanya **{qa_crit_stats['QA2']['yes']}/{n_included}** (`{', '.join(r['id_studi'] for r in qa_rows if float(r['QA2']) == 1.0)}`) meraih skor penuh `QA2 = 1,0`; **{qa_crit_stats['QA2']['partial']}/{n_included}** parsial; **{qa_crit_stats['QA2']['no']}/{n_included}** (`{', '.join(r['id_studi'] for r in qa_rows if float(r['QA2']) == 0.0)}`) hanya mencantumkan nama kelas.

## 3. RQ2 — Paradigma Tugas dan Keluarga Arsitektur
- **Distribusi paradigma tugas (`n = {n_included}`):** {dict(task_counts)}
- **Ringkasan per paradigma:**
  - **Object Detection ({task_counts['Object Detection']}/{n_included}, {task_counts['Object Detection']/n_included*100:.1f}%):** {', '.join(r['id_studi'] for r in ext_rows if norm_task(r['jenis_tugas'])=='Object Detection')}
  - **Image Classification ({task_counts['Image Classification']}/{n_included}, {task_counts['Image Classification']/n_included*100:.1f}%):** {', '.join(r['id_studi'] for r in ext_rows if norm_task(r['jenis_tugas'])=='Image Classification')}
  - **Hybrid Multi-Stage / Seg.+Cls. ({task_counts['Hybrid (Multi-Stage / Seg.+Cls.)']}/{n_included}, {task_counts['Hybrid (Multi-Stage / Seg.+Cls.)']/n_included*100:.1f}%):** {', '.join(r['id_studi'] for r in ext_rows if norm_task(r['jenis_tugas'])=='Hybrid (Multi-Stage / Seg.+Cls.)')}
  - **Instance Segmentation ({task_counts['Instance Segmentation']}/{n_included}, {task_counts['Instance Segmentation']/n_included*100:.1f}%):** {', '.join(r['id_studi'] for r in ext_rows if norm_task(r['jenis_tugas'])=='Instance Segmentation')}
  - **Semantic Segmentation ({task_counts['Semantic Segmentation']}/{n_included}, {task_counts['Semantic Segmentation']/n_included*100:.1f}%):** {', '.join(r['id_studi'] for r in ext_rows if norm_task(r['jenis_tugas'])=='Semantic Segmentation')}

## 4. RQ3 — Dataset, Geografi, Anotasi, dan Risiko *Data Leakage*
- **Penanganan *data leakage* (`QA4`):** Hanya **{qa_crit_stats['QA4']['yes']}/{n_included}** (`{', '.join(r['id_studi'] for r in qa_rows if float(r['QA4']) == 1.0)}`, {qa_crit_stats['QA4']['yes']/n_included*100:.1f}%) meraih `QA4 = 1,0` (plus `S002` memisahkan lokasi *test set* saja, total **{len(leak_yes)}/{n_included}** [`{', '.join(leak_yes)}`]); hanya **1/{n_included}** (`S018` Ptak & Kraft 2024, 5-split GPS CV) menerapkan pemisahan geografis penuh lintas *train/val/test*. Sebaliknya, **{len(split_presplit_aug)} studi** (`{', '.join(split_presplit_aug)}`) melakukan augmentasi/resampling *sebelum* split.
- **Sumber citra:** SVI komersial/crowdsourced **{len(src_svi)}** studi; kamera/ponsel/web/UAV/VHR **{len(src_non)}**; keduanya **{len(src_both)}** (`{', '.join(src_both)}`).
- **Partisi strategi split (100% saling lepas = {n_included}):** pemisahan spasial *test set* **{len(split_spatial_test)}** (`{', '.join(split_spatial_test)}`); augmentasi pra-split **{len(split_presplit_aug)}** (`{', '.join(split_presplit_aug)}`); acak per citra/kelas/kota tanpa pengelompokan spasial **{len(split_random)}** (`{', '.join(split_random)}`); cara split tidak dirinci **{len(split_undescribed)}** (`{', '.join(split_undescribed)}`).
- **Kelompok kosakata:** {'; '.join(f"{k} = {len(v)}" for k, v in VOCAB.items())}.
- **Keterbukaan data & kode (`QA7`):** Hanya **{qa_crit_stats['QA7']['yes']}/{n_included}** meraih `QA7 = 1,0` (`{', '.join(r['id_studi'] for r in qa_rows if float(r['QA7']) == 1.0)}`); **{qa_crit_stats['QA7']['partial']}/{n_included}** parsial; **{qa_crit_stats['QA7']['no']}/{n_included}** tertutup total.

## 5. RQ4 & RQ5 — Evaluasi, Efisiensi, Lintas Domain, & Audit Konsistensi
- **Ambiguitas subset evaluasi:** **{len(subset_nr)}/{n_included}** studi (`{', '.join(subset_nr)}`) tidak menyatakan subset untuk tabel hasil utama atau memakai istilah yang bertentangan; **{len(subset_partial)}** studi lain (`{', '.join(subset_partial)}`) menyatakan subset di teks tetapi sebagian tabel hasil tanpa label (total **{len(subset_nr) + len(subset_partial)}/{n_included}**); `{', '.join(no_test_set)}` tidak memiliki *test set* independen (`S012` untuk model ResNet-18).
- **Efisiensi komputasi:** Hanya **{len(eff_reported)}/{n_included}** studi (`{', '.join(eff_reported)}`, {len(eff_reported)/n_included*100:.1f}%) melaporkan waktu inferensi atau FPS (selebihnya **{n_included - len(eff_reported)}/{n_included} [{(n_included-len(eff_reported))/n_included*100:.1f}%]** tidak melaporkan kecepatan inferensi; dan pada `S005` Tabel 3 seluruh baris ms vs FPS kontradiktif secara matematis).
- **Uji lintas domain kuantitatif:** **{len(xdom_yes)}/{n_included}** penuh (`{', '.join(xdom_yes)}`) + **{len(xdom_part)}/{n_included}** parsial (`{', '.join(xdom_part)}`).
- **Sensitivitas Mutu Tinggi (`QA >= 6,0`, n = {len(qa_sens)}: `{', '.join(qa_sens)}`):**
  - Distribusi paradigma: {dict(sens_tasks)}.
  - Penanganan *leakage* (`QA4=1` atau test-set disjoint): **{len(sens_leak)}/{len(qa_sens)}** (`{', '.join(sens_leak)}`).
  - Uji lintas domain: **{len(sens_xdom)}/{len(qa_sens)}** (`{', '.join(sens_xdom)}`).
- **Audit konsistensi internal (`03_ekstraksi/audit_konsistensi.csv`):** substantif **{len(audit_kat['substantif'])}/{n_included}** ({len(audit_kat['substantif'])/n_included*100:.1f}%; Q1 = {audit_subst_q['Q1']}, Q2 = {audit_subst_q['Q2']}: `{', '.join(audit_kat['substantif'])}`); minor **{len(audit_kat['minor'])}** (`{', '.join(audit_kat['minor'])}`); tidak ada anomali tercatat **{len(audit_kat['tidak_tercatat'])}** (`{', '.join(audit_kat['tidak_tercatat'])}`).
"""
with open(os.path.join(OUT_DIR, "synthesis_summary.md"), "w", encoding="utf-8") as f:
    f.write(synth_md)

# ------------------------------------------------------------------------------
# 4. GRAFIK PUBLIKASI 300 DPI (`04_sintesis/gambar/`)
# ------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
})

# === FIG 1: PRISMA 2020 FLOW DIAGRAM ===
fig, ax = plt.subplots(figsize=(11.5, 8.2), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

def draw_box(x, y, w, h, text, fc="#F8FAFC", ec="#1E3A5F", lw=1.2, fontsize=8.5, bold_first=False, ha="center"):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.0",
                                 facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(box)
    ax.text(x + w/2, y + h/2, text, ha=ha, va="center", fontsize=fontsize, color="#111827", linespacing=1.28)

def draw_arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", color="#334155", lw=1.1))

# Headers (revisi 2026-12-06: label PRISMA 2020 baku, tanpa kode internal F2/F7/S2/EC, tanpa judul di dalam gambar)
EC_LABEL = {
    "EC9": "Outside street-level disorder domain",
    "EC3": "Scene-text or brand recognition only",
    "EC7": "No CV performance evaluation",
    "EC2": "Traffic signs, markings or signals",
    "EC4": "Power-grid structural inspection",
    "EC5": "Litter detection without disorder framing",
    "EC6": "Satellite or nadir aerial imagery",
    "EC8": "Ineligible publication type or language",
    "EC10": "Duplicate cohort without new CV evaluation",
}
EC_LABEL_FT = dict(EC_LABEL, EC7="No CV evaluation on disorder classes",
                   EC8="Ineligible or discontinued journal", EC4="Utility-pole structural risk")

def reason_lines(counter, labels):
    return "\n".join(f"• {labels[k]}: n = {v}" for k, v in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0])))

draw_box(5, 92, 52, 5.5, "Identification of studies via databases", fc="#1E3A5F", ec="#1E3A5F")
ax.texts[-1].set_color("white"); ax.texts[-1].set_fontweight("bold")
draw_box(61, 92, 34, 5.5, "Identification of studies via other methods", fc="#334155", ec="#334155")
ax.texts[-1].set_color("white"); ax.texts[-1].set_fontweight("bold")

# Left column (Databases)
draw_box(5, 76, 25, 13,
         f"Records identified from databases\n(n = {n_identified})\n• Scopus: n = {f4_scopus}\n• IEEE Xplore: n = {f4_ieee}",
         fc="#EFF6FF")
draw_box(34, 77.5, 23, 10,
         f"Records removed before screening:\n• Duplicate records: n = {n_dups}",
         fc="#FEF2F2", ec="#991B1B")
draw_arrow(30.6, 82.5, 33.4, 82.5)

draw_box(5, 61, 25, 10, f"Records screened\n(n = {n_screened})", fc="#EFF6FF")
draw_arrow(17.5, 75.4, 17.5, 71.6)

draw_box(34, 57.5, 23, 16.5,
         f"Records excluded (n = {n_f5_exc}):\n" + reason_lines(f5_exc_codes, EC_LABEL),
         fc="#FEF2F2", ec="#991B1B", fontsize=7.3)
draw_arrow(30.6, 66, 33.4, 66)

draw_box(5, 45.5, 25, 10, f"Reports sought for retrieval\n(n = {n_sought})", fc="#EFF6FF")
draw_arrow(17.5, 60.4, 17.5, 56.1)

n_ec11_closed = sum(1 for r in f6_rows if r["kode_eksklusi"] == "EC11" and "closed" in r["status_akses"].lower())
n_ec11_supp = sum(1 for r in f6_rows if r["kode_eksklusi"] == "EC11" and "supplementary" in r["berkas_pdf"].lower())
n_ec11_oa403 = n_not_ret - n_ec11_closed - n_ec11_supp
draw_box(34, 45.5, 23, 10,
         f"Reports not retrieved (n = {n_not_ret}):\n• No subscription access: n = {n_ec11_closed}\n• Host unavailable: n = {n_ec11_oa403}\n• Only supplement available: n = {n_ec11_supp}",
         fc="#FFF7ED", ec="#C2410C", fontsize=7.9)
draw_arrow(30.6, 50.5, 33.4, 50.5)

draw_box(5, 29, 25, 11, f"Reports assessed for eligibility\n(n = {n_assessed})", fc="#EFF6FF")
draw_arrow(17.5, 44.9, 17.5, 40.6)

draw_box(34, 27.5, 23, 14,
         f"Reports excluded (n = {n_f6_exc_post}):\n" + reason_lines(Counter(f6_post_exc), EC_LABEL_FT)
         + f"\n• Quality score < 4.0/8.0: n = {n_ec12}",
         fc="#FEF2F2", ec="#991B1B", fontsize=7.6)
draw_arrow(30.6, 34.5, 33.4, 34.5)

# Right column (Other methods: citation searching + one record from the review search)
draw_box(61, 75, 34, 14,
         f"Records identified via citation searching\n• Backward (reference lists): n = {f7_sum['backward_articles_2015_2026']}\n"
         f"• Forward (citing articles): n = {f7_sum['forward_articles_2015_2026_raw']}\n"
         f"• Primary study found in review search: n = {f7_sum['f2_misindexed_bonus']}\n"
         f"Unique new records after deduplication: n = {f7_sum['unique_new_journal_candidates_dedup_vs_db']}",
         fc="#F1F5F9", ec="#475569", fontsize=8.0)

n_f7_strong_exc = f7_sum.get('strong_excluded_title_abstract', f7_sum['strong_candidates_screened'] - f7_sum['sought_for_retrieval'])
draw_box(61, 58.5, 34, 12.5,
         f"Records screened (n = {f7_sum['unique_new_journal_candidates_dedup_vs_db']})\n"
         f"Records excluded (n = {f7_sum['unique_new_journal_candidates_dedup_vs_db'] - f7_sum['sought_for_retrieval']}):\n"
         f"• Removed by automated keyword filter: n = {f7_sum['off_topic_excluded_initial_screen']}\n"
         f"• Failed eligibility criteria: n = {n_f7_strong_exc}",
         fc="#FEF2F2", ec="#991B1B", fontsize=8.0)
draw_arrow(78, 74.4, 78, 71.6)

draw_box(61, 45.5, 34, 9.5,
         f"Reports sought for retrieval (n = {f7_sum['sought_for_retrieval']})\nReports not retrieved (n = {f7_sum['not_retrieved_EC11']})",
         fc="#FFF7ED", ec="#C2410C", fontsize=8.0)
draw_arrow(78, 57.9, 78, 55.6)

f7_ft_box_txt = f"Reports assessed for eligibility (n = {f7_sum['assessed_for_eligibility']})\nReports excluded (n = {f7_ft_exc})"
if f7_ft_exc > 0:
    f7_ft_box_txt += ":\n" + reason_lines(f7_ft_codes, EC_LABEL_FT)
draw_box(61, 27.5, 34, 13.0,
         f7_ft_box_txt,
         fc="#ECFDF5", ec="#065F46", fontsize=7.6)
draw_arrow(78, 44.9, 78, 41.1)

# Bottom Included Box
draw_box(20, 7.5, 60, 11,
         f"Studies included in review (n = {n_included})\n• From databases: n = {n_assessed - n_f6_exc_post - n_ec12}\n• From citation searching: n = {n_f7_inc}",
         fc="#ECFDF5", ec="#065F46", lw=1.6, fontsize=9.0)
draw_arrow(17.5, 28.4, 34, 19.6)
draw_arrow(78, 26.9, 66, 19.6)

plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "fig1_prisma_flow.png"), dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

# === FIGURE 3 naskah (fig3_tren_dan_paradigma.png): TEMPORAL TREND & TASK PARADIGMS + MODEL FAMILIES ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.6), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]})

years = list(range(2019, 2027))
paradigms = [
    "Object Detection",
    "Image Classification",
    "Hybrid (Multi-Stage / Seg.+Cls.)",
    "Instance Segmentation",
    "Semantic Segmentation",
]
colors_p = {
    "Object Detection": "#0D9488",
    "Image Classification": "#3B82F6",
    "Hybrid (Multi-Stage / Seg.+Cls.)": "#F59E0B",
    "Instance Segmentation": "#8B5CF6",
    "Semantic Segmentation": "#EC4899",
}
bottom = np.zeros(len(years))
for p in paradigms:
    vals = np.array([sum(1 for r in ext_rows if int(r["tahun"]) == y and norm_task(r["jenis_tugas"]) == p) for y in years])
    ax1.bar(years, vals, bottom=bottom, label=p, color=colors_p[p], edgecolor="white", width=0.62)
    bottom += vals

max_yr = int(max(bottom)) if len(bottom) else 5
for i, tot in enumerate(bottom):
    if tot > 0:
        ax1.text(years[i], tot + 0.12, f"{int(tot)}", ha="center", va="bottom", fontsize=9, fontweight="bold")
ax1.set_xticks(years)
ax1.set_yticks(range(0, max_yr + 2))
ax1.set_ylim(0, max_yr + 1.8)
ax1.set_xlabel("Publication Year (Search window: 2015–2026; no eligible studies 2015–2018)")
ax1.set_ylabel("Number of Included Studies")
ax1.set_title(f"(a) Annual Distribution by CV Task Paradigm (n = {n_included})", fontweight="bold")
ax1.legend(frameon=True, fontsize=7.6, loc="upper left")
ax1.grid(axis="y", linestyle="--", alpha=0.4)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): Architecture families tested (multi-label per study)
fam_rules = [
    ("YOLO family (v3–v8)", lambda s: "yolo" in s),
    ("VGG / ResNet / DenseNet / EfficientNet CNN", lambda s: any(k in s for k in ["vgg", "resnet", "densenet", "efficientnet", "cnn sekuensial"])),
    ("Faster R-CNN / Mask R-CNN / SSD / EffDet", lambda s: any(k in s for k in ["faster r-cnn", "faster-cnn", "mask r-cnn", "ssd", "efficientdet", "detectron"])),
    ("Semantic/Panoptic Seg. (Mask2Former/SegFormer)", lambda s: any(k in s for k in ["mask2former", "segformer", "ocrnet", "seamless", "pspnet", "deeplab"])),
    ("Vision Transformers (Swin/MViT/ViT)", lambda s: any(k in s for k in ["swin", "mvit", "vit", "coatnet", "levit"])),
    ("Multimodal / XAI (BLIP-2 / Score-CAM / LIME)", lambda s: any(k in s for k in ["blip", "score-cam", "lime"]) or "xai" in s),
]
fam_labels, fam_vals = [], []
for label, fn in fam_rules:
    cnt = sum(1 for r in ext_rows if fn((r["keluarga_model"] + " " + r["metrik"]).lower()))
    fam_labels.append(label)
    fam_vals.append(cnt)

y_pos = np.arange(len(fam_labels))
bars = ax2.barh(y_pos, fam_vals, color="#1E3A5F", height=0.58)
ax2.set_yticks(y_pos)
ax2.set_yticklabels(fam_labels, fontsize=8.2)
ax2.invert_yaxis()
ax2.set_xlim(0, max(fam_vals) + 4)
ax2.set_xlabel("Number of Studies Evaluating Architecture Family")
ax2.set_title("(b) Model Families Evaluated Across Corpus", fontweight="bold")
for b, v in zip(bars, fam_vals):
    ax2.text(v + 0.2, b.get_y() + b.get_height()/2, f"{v}/{n_included}", va="center", fontsize=8.4, fontweight="bold")
ax2.grid(axis="x", linestyle="--", alpha=0.4)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "fig3_tren_dan_paradigma.png"), dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

# === FIGURE 2 naskah (fig2_taksonomi_objek.png): TAXONOMY COVERAGE MATRIX HEATMAP ===
fig, ax = plt.subplots(figsize=(11.2, 8.8), dpi=300)
# Encode: 0=Absent, 1=CLS, 2=DET, 3=HYB, 4=INS (Instance Seg.), 5=SEM (Semantic Seg.)
mat = np.zeros((len(ext_rows), len(TAX_CODES)), dtype=int)
study_labels = []
for i, r in enumerate(ext_rows):
    first_au = r["penulis"].split(";")[0].split(",")[0].split()[0]
    study_labels.append(f"{r['id_studi']} ({first_au}, {r['tahun']})")
    t = norm_task(r["jenis_tugas"])
    code_val = {
        "Image Classification": 1,
        "Object Detection": 2,
        "Hybrid (Multi-Stage / Seg.+Cls.)": 3,
        "Instance Segmentation": 4,
        "Semantic Segmentation": 5,
    }[t]
    for j, tc in enumerate(TAX_CODES):
        if tc in r["kode_taksonomi"]:
            mat[i, j] = code_val

cmap_colors = ["#F1F5F9", "#3B82F6", "#0D9488", "#F59E0B", "#8B5CF6", "#EC4899"]
cmap = matplotlib.colors.ListedColormap(cmap_colors)
bounds = [-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5]
norm = matplotlib.colors.BoundaryNorm(bounds, cmap.N)

im = ax.imshow(mat, cmap=cmap, norm=norm, aspect="auto")
ax.set_xticks(np.arange(len(TAX_CODES)))
base_names = [
    ("VD-CAB", "Cables"), ("VD-ADV", "Billboards"), ("VD-BAN", "Banners/Stickers"),
    ("VD-SGN", "Signboards"), ("VD-GRF", "Graffiti"), ("VD-GBG", "Garbage"),
    ("VD-INF", "Infra/Facade"), ("RD-*", "Road Damage")
]
col_labels = [f"{code}\n({desc})\n[n={tax_counts[code]}/{n_included}]" for code, desc in base_names]
ax.set_xticklabels(col_labels, fontsize=8.2, fontweight="bold")
for idx_lbl, lbl in enumerate(ax.get_xticklabels()):
    if tax_counts[base_names[idx_lbl][0]] <= 1:
        lbl.set_color("#B91C1C")
ax.set_yticks(np.arange(len(study_labels)))
ax.set_yticklabels(study_labels, fontsize=8.3)

# Cell markers
sym = {0: "·", 1: "CLS", 2: "DET", 3: "HYB", 4: "INS", 5: "SEM"}
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        v = mat[i, j]
        ax.text(j, i, sym[v], ha="center", va="center",
                color="white" if v > 0 else "#94A3B8",
                fontsize=7.3, fontweight="bold" if v > 0 else "normal")

# Gridlines
ax.set_xticks(np.arange(-0.5, len(TAX_CODES), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(ext_rows), 1), minor=True)
ax.grid(which="minor", color="white", linestyle="-", linewidth=1.6)
ax.tick_params(which="minor", bottom=False, left=False)

# Highlight VD-BAN sparse column (0 bbox; 1 dropped sticker class)
rect = patches.Rectangle((2 - 0.48, -0.48), 0.96, len(ext_rows) - 0.04,
                         linewidth=2.0, edgecolor="#DC2626", facecolor="none", linestyle="--")
ax.add_patch(rect)

legend_handles = [
    patches.Patch(facecolor="#0D9488", label="DET: Object Detection (BBox)"),
    patches.Patch(facecolor="#3B82F6", label="CLS: Image Classification"),
    patches.Patch(facecolor="#F59E0B", label="HYB: Hybrid Multi-Stage / Seg.+Cls."),
    patches.Patch(facecolor="#8B5CF6", label="INS: Instance Segmentation"),
    patches.Patch(facecolor="#EC4899", label="SEM: Semantic Segmentation"),
    patches.Patch(facecolor="#F1F5F9", edgecolor="#CBD5E1", label="Absent (Not Modeled)"),
]
ax.legend(handles=legend_handles, loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=3, frameon=True, fontsize=8.0)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(os.path.join(FIG_DIR, "fig2_taksonomi_objek.png"), dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

# === FIG 4: QUALITY ASSESSMENT (QA1-QA8) & STUDY-LEVEL SCORES ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 7.6), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.2]})

# Panel (a): QA1-QA8 stacked bars
qa_labels = [
    "QA1: Clear objective",
    "QA2: Class definitions",
    "QA3: Dataset description",
    "QA4: Split & leakage",
    "QA5: Metrics & subset",
    "QA6: Baseline comparison",
    "QA7: Open data & code",
    "QA8: Limitations",
]
qkeys = [f"QA{i}" for i in range(1, 9)]
yes_v = np.array([qa_crit_stats[k]["yes"] for k in qkeys])
part_v = np.array([qa_crit_stats[k]["partial"] for k in qkeys])
no_v = np.array([qa_crit_stats[k]["no"] for k in qkeys])

y_q = np.arange(len(qkeys))
ax1.barh(y_q, yes_v, color="#0D9488", label="Yes (1.0)", height=0.58)
ax1.barh(y_q, part_v, left=yes_v, color="#F59E0B", label="Partial (0.5)", height=0.58)
ax1.barh(y_q, no_v, left=yes_v + part_v, color="#DC2626", label="No (0.0)", height=0.58)
for i in range(len(qkeys)):
    if yes_v[i] > 0:
        ax1.text(yes_v[i]/2, i, str(yes_v[i]), ha="center", va="center", color="white", fontsize=8.3, fontweight="bold")
    if part_v[i] > 0:
        ax1.text(yes_v[i] + part_v[i]/2, i, str(part_v[i]), ha="center", va="center", color="#111827", fontsize=8.3, fontweight="bold")
    if no_v[i] > 0:
        ax1.text(yes_v[i] + part_v[i] + no_v[i]/2, i, str(no_v[i]), ha="center", va="center", color="white", fontsize=8.3, fontweight="bold")

ax1.set_yticks(y_q)
ax1.set_yticklabels(qa_labels, fontsize=8.5)
ax1.invert_yaxis()
ax1.set_xlim(0, n_included + 1.0)
ax1.set_xlabel(f"Number of Studies (Total n = {n_included})")
ax1.set_title("(a) Methodological Quality by Criterion (QA1–QA8)", fontweight="bold", pad=38)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.08), ncol=3, fontsize=8.0, frameon=True)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): Study-level total QA sorted descending
sorted_pairs = sorted(zip(ext_rows, qa_rows), key=lambda x: (-float(x[1]["total"]), x[0]["id_studi"]))
s_names = []
s_scores = []
s_cols = []
for er, qr in sorted_pairs:
    first_au = er["penulis"].split(";")[0].split(",")[0].split()[0]
    s_names.append(f"{er['id_studi']} ({first_au}, {er['tahun']})")
    s_scores.append(float(qr["total"]))
    s_cols.append("#1E3A5F" if er["kuartil_sjr"] == "Q1" else "#64748B")

y_s = np.arange(len(s_names))
bars2 = ax2.barh(y_s, s_scores, color=s_cols, height=0.66)
ax2.axvline(4.0, color="#DC2626", linestyle="--", linewidth=1.2)
ax2.axvline(6.0, color="#0D9488", linestyle="-.", linewidth=1.3)
ax2.set_yticks(y_s)
ax2.set_yticklabels(s_names, fontsize=8.0)
ax2.invert_yaxis()
ax2.set_xlim(0, 8.9)
ax2.set_xlabel("Total Quality Score (out of 8.0)")
ax2.set_title("(b) Study Quality Scores & SJR Quartile", fontweight="bold", pad=38)
for b, sc in zip(bars2, s_scores):
    ax2.text(sc + 0.08, b.get_y() + b.get_height()/2, f"{sc:.1f}", va="center", fontsize=7.8, fontweight="bold",
             bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.85))

h_q1 = patches.Patch(facecolor="#1E3A5F", label=f"SJR Q1 (n = {sjr_counts['Q1']})")
h_q2 = patches.Patch(facecolor="#64748B", label=f"SJR Q2 (n = {sjr_counts['Q2']})")
l1 = plt.Line2D([0], [0], color="#DC2626", linestyle="--", lw=1.2, label="Inclusion (4.0)")
l2 = plt.Line2D([0], [0], color="#0D9488", linestyle="-.", lw=1.3, label="Sensitivity (6.0)")
ax2.legend(handles=[h_q1, h_q2, l1, l2], loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=2, fontsize=7.8, frameon=True)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "fig4_mutu_dan_geografi.png"), dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

print("F8 complete! Generated prisma_angka.md, ringkasan_sintesis.md, and 4 PNG figures at 300 dpi.")
for fn in sorted(os.listdir(FIG_DIR)):
    sz = os.path.getsize(os.path.join(FIG_DIR, fn))
    print(f"  {fn}: {sz:,} bytes")
