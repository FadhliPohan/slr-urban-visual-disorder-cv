# Replication Package: Computer Vision for Detecting Urban Visual Disorder in Street-Level Imagery (SLR)

This repository provides the complete, reproducible data and analysis package accompanying the systematic literature review:

> **Computer Vision for Detecting Urban Visual Disorder in Street-Level Imagery: A Systematic Literature Review**  
> **Authors:** Muhammad Fadhli Dzil Ikram Pohan ([ORCID: 0009-0008-1748-8715](https://orcid.org/0009-0008-1748-8715)) and Samsuryadi  
> **Affiliation:** Faculty of Computer Science, Universitas Sriwijaya, Palembang, Indonesia  
> **Correspondence:** `09012682529009@student.unsri.ac.id`

---

## Key Review Summary (Verified Automatically by Script)

| Stage / Metric | Verified Value | Primary File |
|---|---|---|
| Database exports (2015–2026, English journal articles) | **117** records (Scopus: 96; IEEE Xplore: 21) | `01_search/search_log.csv` |
| Deduplication (DOI exact match) | **4** removed → **113** unique records | `02_screening/merged_records.csv` |
| Title/abstract screening & blinded human validation | **73** excluded; **40** sought (`n = 32` blinded sample: 78.1% agreement, **Cohen's κ = 0.569**; definite `n = 20`: 90.0%, **κ = 0.733**) | `02_screening/title_abstract_screening.csv` |
| Database full-text assessment | **9** unretrieved (`EC11`); **31** assessed → **21** included, **10** excluded | `02_screening/fulltext_screening.csv` |
| Two-round OpenAlex citation searching (`S001–S023`) | **743** unique new English journal candidates → **9** sought (`1 EC11`, `8` assessed) → **4** included (`S022–S025`) | `02_screening/citation_searching_f7.csv` |
| **Final Included Corpus** | **`n = 25` Q1–Q2 journal studies** (`20 Q1 + 5 Q2`, 100% full-text verified; `39/39` references verified active through 2026 on SJR 2025) | `03_extraction/data_extraction_25_studies.csv` |
| Quality Appraisal (`QA1–QA8`, max 8.0) | Mean **5.40 / 8.0**; `QA ≥ 6.0` sensitivity subset **`n = 8`**; `EC12 (<4.0) = 0` | `03_extraction/quality_appraisal_qa1_qa8.csv` |
| Internal Consistency Audit (25 studies) | **14** substantive (`12 Q1`, `2 Q2`, **14/14 verified against source full texts by first author**), **7** minor, **4** none | `03_extraction/consistency_audit_25_studies.csv` |

---

## Repository Structure

```text
slr-urban-visual-disorder-cv/
├── 00_protocol/
│   ├── review_protocol.md                 # Review protocol (PICOC, RQ1–RQ5, taxonomy, IC/EC, QA1–QA8)
│   ├── seed_set.csv                       # 6 validation seed studies for search calibration
│   └── prior_reviews_mapping.md           # Novelty-gate mapping of 14 adjacent reviews
├── 01_search/
│   ├── search_log.csv                     # Immutable 8-run execution log (F2–F4)
│   ├── search_appendix_prisma_s.md        # Complete PRISMA-S search-reporting appendix
│   ├── search_calibration_notes.md        # Search-string calibration iterations (S1 -> S2)
│   ├── queries/                           # Exact database query text files (Scopus & IEEE Xplore)
│   └── (raw_exports/ not distributed)     # see 'Third-party data' below
├── 02_screening/
│   ├── exclusion_codes.md                 # Single-priority exclusion codebook (EC1–EC12)
│   ├── merged_records.csv                 # 113 deduplicated database records
│   ├── duplicates_removed.csv             # 4 exact DOI duplicates removed
│   ├── title_abstract_screening.csv       # 113 records: initial proposals, blinded human check (n=32), & consensus
│   ├── fulltext_screening.csv             # 40 database reports sought (9 EC11 + 31 assessed)
│   ├── fulltext_retrieval_log.json        # Open-access & institutional retrieval log
│   ├── citation_searching_f7.csv          # 40 strong candidates from 2-round OpenAlex snowballing
│   ├── openalex_snowball_round2.json      # Cached OpenAlex backward/forward results (S001–S023)
│   ├── unretrieved_ec11_list.md           # Audit of the 10 unretrieved EC11 reports
│   └── summary_*.json                     # Machine-readable stage summaries
├── 03_extraction/
│   ├── extraction_dictionary.md           # 38-column data extraction codebook & QA1–QA8 rubric
│   ├── data_extraction_25_studies.csv     # Complete 38-column extraction table (S001–S025)
│   ├── quality_appraisal_qa1_qa8.csv      # QA1–QA8 scores with section/table evidence pointers
│   ├── consistency_audit_25_studies.csv   # Structured consistency audit for all 25 studies (Table 3)
│   └── sjr_2025_verification_39_refs.md   # Primary scimagojr.com SJR 2025 verification (39/39 refs)
├── 04_synthesis/
│   ├── prisma_2020_checklist.md           # Complete 27-item PRISMA 2020 checklist
│   ├── prisma_2020_counts.md              # Script-verified PRISMA 2020 flow counts
│   ├── synthesis_summary.md               # Script-verified RQ1–RQ5 tables & 3 sensitivity analyses
│   └── figures/                           # 300-dpi publication figures (Fig. 1 – Fig. 4)
└── scripts/
    ├── merge_and_deduplicate.py           # Reproduces merging & DOI deduplication (117 - 4 = 113)
    ├── compute_cohens_kappa.py            # Reproduces blinded inter-rater Cohen's kappa (n = 32 & n = 20)
    ├── synthesize_and_plot.py             # Verifies all PRISMA/synthesis assertions & regenerates Figs. 1–4
    └── run_openalex_snowball.py           # Optional live OpenAlex 2-round backward/forward citation query
```

---

## Quick Start: Reproducing All Numbers and Figures

Requires **Python 3.11+** with `matplotlib` and `numpy`:

```bash
pip install -r requirements.txt

# 1. (Optional) Re-run the queries in 01_search/queries/, save the exports in 01_search/raw_exports/
#    with the file names listed in 01_search/search_log.csv, then verify merging (96 + 21 - 4 = 113)
python scripts/merge_and_deduplicate.py

# 2. Verify blinded inter-rater agreement (Cohen's kappa = 0.569 overall; 0.733 definite)
python scripts/compute_cohens_kappa.py

# 3. Verify PRISMA arithmetic, sensitivity analyses, consistency audit, & regenerate 300-dpi figures
python scripts/synthesize_and_plot.py
```

*(Note: `scripts/run_openalex_snowball.py` queries the live OpenAlex API; forward citation counts may increase over time relative to the cached snapshot in `02_screening/openalex_snowball_round2.json` taken on 6 December 2026.)*

---

## Third-party data

Raw Scopus and IEEE Xplore exports are not redistributed: they contain abstracts, author keywords and correspondence addresses owned by publishers and authors, and database terms restrict bulk redistribution. `02_screening/merged_records.csv` therefore keeps only bibliographic identifiers (EID, DOI, title, authors, year, source) together with every screening decision, which is enough to locate each record. The exact queries, dates, filters and hit counts in `01_search/` allow the exports to be regenerated by anyone with database access. Personal e-mail addresses of third parties have been removed. The cached OpenAlex snapshot (`02_screening/openalex_snowball_round2.json`) is derived from OpenAlex, whose data are released under CC0.

## Notes for Peer Reviewers

1. **Column Naming & Provenance:** Several CSV files retain concise Indonesian column headers from the working protocol (fully defined in `03_extraction/extraction_dictionary.md`). In `02_screening/title_abstract_screening.csv`, `usulan_claude` records the LLM-proposed screening decision, `keputusan_pemilik` records the blinded first-author validation decision (`n = 32`), and `keputusan_final` records the reconciled consensus decision. In `03_extraction/consistency_audit_25_studies.csv`, the `diverifikasi` column marks all 14 substantive entries reported in Table 3 as verified against the source full texts by the first author (`Ya (2026-12-06; penulis)`).
2. **Copyrighted Full Texts Excluded:** Publisher PDFs are intentionally excluded from this repository (`.gitignore`) to respect publisher copyright. Every included study and consistency-audit entry is linked via its DOI and exact page/section/table pointers for direct independent verification.
3. **Zero Fabricated Metrics:** All summary counts, PRISMA totals, mutually exclusive split-strategy partitions (`6 + 5 + 8 + 6 = 25`), and plots are computed programmatically with assertions in `scripts/synthesize_and_plot.py`.
