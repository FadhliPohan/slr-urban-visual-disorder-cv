# Appendix A — PRISMA-S Complete Search Strategy and Log

> Companion appendix to `manuscript_slr_en.md` (v1), `manuscript_slr_en_v2.md` and `manuscript_slr_en_v3.md` (2026-12-06); the strings and counts are identical for both versions. All query strings, dates, filters, and hit counts are verbatim from `../01_pencarian/log_pencarian.csv` and `../01_pencarian/string/*.txt`.

---

## 1. Information Sources and Access Interfaces

| Database / Source | Role | Access Interface | Date Searched | Institutional Subscription Status |
|---|---|---|---|---|
| **Scopus** | Primary database | university library proxy (`scopus.com` Advanced Search + authenticated Elsevier account) | 2026-12-04 | Active |
| **IEEE Xplore** | Complementary database | Public IEEE Xplore Advanced Command Search (`ieeexplore.ieee.org/search/advanced/command`; RIS Citation + Abstract export; institutional proxy returned WAF *Request Rejected*) | 2026-12-04 | Public metadata/RIS accessible |
| **Web of Science Core Collection** | Not searched | — | Checked 2026-12-04 | Not listed in university library subscription menu (documented as database-coverage limitation) |
| **OpenAlex API** | Snowballing (F7, 2 rounds) | Public REST API (`api.openalex.org/works`, `referenced_works` & `cites` filters with full cursor pagination) | 2026-12-04 (R1) & 2026-12-06 (R2) | Open metadata |

---

## 2. Exact Search Strings (Final Locked Version S2 & Calibration History)

### 2.1 Novelty Gate — Prior Reviews (`F2-01`, Scopus)
- **File:** `../01_pencarian/string/F2_review_scopus.txt`
- **Results:** `108` records exported (`F2_scopus_20261204_R1.csv`) — 14 adjacent reviews mapped in `00_protokol/tinjauan_terdahulu.md`, 0 identical SLRs, 1 mis-indexed primary study (`Oliveira et al., 2022`) routed to F7.

### 2.2 Scopus Final Query (`F4-01`, `S2_scopus.txt`)
- **Limits:** Publication year `2015–2026` (`PUBYEAR > 2014 AND PUBYEAR < 2027`), Document type `Article` (`DOCTYPE, "ar"`), Source type `Journal` (`SRCTYPE, "j"`), Language `English`.
- **Seed validation (`F3-04`):** `6/6` (100%) seed DOIs captured (`F3_scopus_20261204_S2_seed.csv`).
- **Final hits / exported:** `96` / `96` (`F4_scopus_20261204_S2.csv`).

```text
TITLE-ABS-KEY(
  (
    (
      "visual pollution" OR "street clutter" OR "urban clutter"
      OR "urban visual disorder" OR "urban physical disorder"
      OR "neighborhood physical disorder" OR "neighbourhood physical disorder"
      OR "neighborhood disorder" OR "neighbourhood disorder"
      OR "urban disorder" OR "visual blight"
      OR "illegal advertis*" OR "illegal billboard*" OR "unauthori?ed advertis*"
      OR "illegal poster" OR "illegal posters" OR "illegal banner*"
      OR "illegal cable*" OR "illegal overhead cable*" OR "disorderly overhead cable*"
      OR "tangled cable*" OR "tangled wire*" OR "messy cable*" OR "cable clutter"
    )
    OR
    (
      (
        "visual disorder" OR "physical disorder" OR "visual clutter"
        OR billboard* OR signboard* OR "outdoor advertis*"
        OR "street banner*" OR "advertising banner*" OR "roadside banner*"
        OR poster OR posters
        OR "overhead cable*" OR "overhead wire*" OR "aerial cable*"
        OR "utility pole*" OR graffiti
      )
      AND
      (
        street* OR road* OR roadside OR streetscape*
        OR "street view" OR "street-level" OR sidewalk*
        OR "urban environment" OR "built environment"
      )
    )
  )
  AND
  (
    "deep learning" OR "computer vision" OR "object detection"
    OR "image classification" OR "image recognition"
    OR "semantic segmentation" OR "instance segmentation"
    OR "convolutional neural network*" OR YOLO*
    OR "vision transformer*" OR "swin transformer*"
    OR "Faster R-CNN" OR "Mask R-CNN" OR "EfficientDet" OR "RetinaNet"
  )
)
AND PUBYEAR > 2014 AND PUBYEAR < 2027
AND ( LIMIT-TO ( DOCTYPE , "ar" ) )
AND ( LIMIT-TO ( SRCTYPE , "j" ) )
AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### 2.3 IEEE Xplore Final Queries (`F4-02a` & `F4-02b`)
- **Limits applied in UI:** Content Type = `Journals`, Year = `2015–2026`.
- **`S2_ieee_A1.txt` (`F4-02a`):** `101` raw hits before filter (71 Conference, 29 Journal, 1 Magazine) → **`18`** journal records exported (`F4_ieee_20261204_S2_A1.ris`).
```text
("visual pollution" OR "urban physical disorder" OR "neighborhood physical disorder" OR "street clutter" OR "urban clutter" OR "illegal billboard" OR "illegal overhead cable" OR "tangled cable" OR "cable clutter") AND ("deep learning" OR "computer vision" OR "object detection" OR "semantic segmentation" OR "YOLO")
```
- **`S2_ieee_A2.txt` (`F4-02b`):** `25` raw hits before filter (22 Conference, 3 Journal) → **`3`** journal records exported (`F4_ieee_20261204_S2_A2.ris`).
```text
("billboard" OR "signboard" OR "overhead cable" OR "overhead wire" OR "utility pole" OR "graffiti") AND ("street view" OR "street-level" OR "streetscape" OR "roadside") AND ("deep learning" OR "computer vision" OR "object detection" OR "semantic segmentation" OR "YOLO")
```

---

## 3. Complete Search Execution Log (`F2–F4`)

| Run ID | Phase | Date | Database | String File | Hits | Exported | Export File | Notes |
|---|---|---|---|---|---:|---:|---|---|
| `F2-01` | F2 | 2026-12-04 | Scopus | `F2_review_scopus.txt` | 108 | 108 | `F2_scopus_20261204_R1.csv` | Novelty gate passed (0 identical SLRs) |
| `F3-01` | F3 | 2026-12-04 | Scopus | `F3_seed_kontrol_scopus.txt` | 6 | 6 | `F3_scopus_20261204_kontrol.csv` | 6/6 seed DOIs verified in Scopus |
| `F3-02` | F3 | 2026-12-04 | Scopus | `F3_seed_scopus_v1b.txt` | 6 | 6 | `F3_scopus_20261204_seed.csv` | Fixed double-wildcard syntax error (`neighbo*rhood*`) |
| `F3-03` | F3 | 2026-12-04 | Scopus | `S1b_scopus.txt` | 657 | 100 | `F3_scopus_20261204_S1_top100.csv` | Top-100 relevance audit: 6–9% precision → refined to S2 |
| `F3-04` | F3 | 2026-12-04 | Scopus | `F3_seed_S2_scopus.txt` | 6 | 6 | `F3_scopus_20261204_S2_seed.csv` | 6/6 seed capture confirmed on S2 |
| `F4-01` | F4 | 2026-12-04 | Scopus | `S2_scopus.txt` | 96 | 96 | `F4_scopus_20261204_S2.csv` | Final Scopus export (retains 6/6 seeds & 13/13 relevant S1b items) |
| `F4-02a` | F4 | 2026-12-04 | IEEE Xplore | `S2_ieee_A1.txt` | 18 | 18 | `F4_ieee_20261204_S2_A1.ris` | Journals 2015–2026 (101 pre-filter) |
| `F4-02b` | F4 | 2026-12-04 | IEEE Xplore | `S2_ieee_A2.txt` | 3 | 3 | `F4_ieee_20261204_S2_A2.ris` | Journals 2015–2026 (25 pre-filter) |

---

## 4. Deduplication and Snowballing Summary

- **Database merge (`skrip/gabung_dedup.py`):** `96` (Scopus) + `21` (IEEE Xplore) = `117` raw records → `4` DOI duplicates removed (`0` title-only duplicates) → **`113`** unique records screened (`17` unique to IEEE Xplore) → `73` excluded at title/abstract → `40` reports sought → `9` not retrieved (`EC11`) → `31` assessed for eligibility → `10` excluded → **`21`** database studies included (`S001–S021`).
- **Two-round citation searching (`F7`, OpenAlex API, `skrip/run_f7_snowball_all23.py` & `skrip/bangun_f7_dan_ekstraksi.py`, 2026-12-04 & 2026-12-06):** Across all 21 database inclusions (`S001–S021`) plus the two first-round additions (`S022–S023`), backward searching yielded `818` unique raw references (`427` English journal articles 2015–2026) and forward searching yielded `380` citing journal articles (2015–2026), plus `1` F2 mis-indexed primary study (`Oliveira et al., 2022`). After deduplication against the 113 database records, **`743`** unique new English journal candidates remained (`703` removed by the automated keyword pre-filter in Section 5 + `31` candidates excluded at title/abstract/venue screening). **`9`** reports were sought for full-text retrieval: `1` could not be retrieved (`EC11`, `Oliveira et al., 2022`), `8` were assessed in full text, `4` were excluded after full-text review (`EC9 = 3`, `EC7 = 1`), and **`4`** were included (`S022` Li et al. 2023, `S023` Zou & Wang 2021, `S024` Zou & Wang 2022, `S025` Laranjeira et al. 2024), yielding **`25` total included studies**.

## 5. Automated Keyword Pre-filter in Citation Searching

In both citation-searching rounds, each candidate retrieved from OpenAlex (English-language journal article, 2015–2026, not already among the 113 database records) was kept for manual title/abstract screening only if its lower-cased title plus OpenAlex abstract contained at least one taxonomy term **and** at least one computer vision term from the lists below (substring match). Records failing the filter (`703` of `743`) were removed without manual review and were not logged individually; records without an OpenAlex abstract were filtered on the title alone. The lists are copied verbatim from `KW_DOMAIN` and `KW_CV` in the citation-searching script.

- **Taxonomy terms (34):** `visual pollution`; `physical disorder`; `street clutter`; `urban clutter`; `visual disorder`; `visual blight`; `urban decay`; `billboard`; `signboard`; `overhead cable`; `overhead wire`; `utility wire`; `tangled wire`; `tangled cable`; `graffiti`; `illegal advertis`; `unlawful`; `tree and wire`; `wire entanglement`; `streetscape disorder`; `blight`; `dilapidated`; `abandoned building`; `abandoned house`; `street litter`; `banner`; `façade`; `facade`; `storefront`; `shop sign`; `outdoor advertis`; `street poster`; `illegal posting`; `utility pole`
- **Computer vision terms (26):** `deep learning`; `computer vision`; `object detection`; `convolutional`; `cnn`; `yolo`; `faster r-cnn`; `mask r-cnn`; `semantic segmentation`; `instance segmentation`; `transformer`; `swin`; `resnet`; `vgg`; `mobilenet`; `densenet`; `efficientdet`; `retinanet`; `image classification`; `street view`; `street-level`; `streetscape`; `mask2former`; `segformer`; `detr`; `dino`
