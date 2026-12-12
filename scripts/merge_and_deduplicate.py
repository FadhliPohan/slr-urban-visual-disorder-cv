"""Merge and deduplicate F4 database exports (Scopus CSV + IEEE Xplore RIS).

Outputs:
    - 02_screening/merged_records.csv
    - 02_screening/duplicates_removed.csv
    - 02_screening/summary_dedup.json
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
EKSPOR_DIR = ROOT / "01_search" / "raw_exports"
SARING_DIR = ROOT / "02_screening"

SCOPUS_FILE = EKSPOR_DIR / "F4_scopus_20261204_S2.csv"
IEEE_FILES = [
    EKSPOR_DIR / "F4_ieee_20261204_S2_A1.ris",
    EKSPOR_DIR / "F4_ieee_20261204_S2_A2.ris",
]


def norm_doi(doi: str) -> str:
    """Normalize DOI string for exact matching."""
    d = (doi or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d


def norm_title(title: str) -> str:
    """Normalize title to lowercase alphanumeric string."""
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def read_scopus_csv(path: Path) -> list[dict[str, str]]:
    """Read raw Scopus CSV export into unified schema."""
    records: list[dict[str, str]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            records.append(
                {
                    "sumber_db": "scopus",
                    "berkas_sumber": path.name,
                    "penulis": (row.get("Authors") or "").strip(),
                    "tahun": (row.get("Year") or "").strip(),
                    "judul": (row.get("Title") or "").strip(),
                    "jurnal": (row.get("Source title") or "").strip(),
                    "doi": norm_doi(row.get("DOI") or ""),
                    "issn": (row.get("ISSN") or "").strip(),
                    "jenis_dokumen": (row.get("Document Type") or "").strip(),
                    "bahasa": (row.get("Language of Original Document") or "").strip(),
                    "open_access": (row.get("Open Access") or "").strip(),
                    "cited_by": (row.get("Cited by") or "").strip(),
                    "kata_kunci": (row.get("Author Keywords") or "").strip(),
                    "abstrak": (row.get("Abstract") or "").strip(),
                    "eid": (row.get("EID") or "").strip(),
                }
            )
    return records


def read_ieee_ris(path: Path) -> list[dict[str, str]]:
    """Parse IEEE Xplore RIS export (Citation + Abstract) into unified schema."""
    records: list[dict[str, str]] = []
    current: dict[str, list[str]] = {}
    last_tag: str | None = None

    with path.open("r", encoding="utf-8-sig") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            match = re.match(r"^([A-Z0-9]{2})\s{2}-\s?(.*)$", line)
            if match:
                tag, val = match.group(1), match.group(2).strip()
                last_tag = tag
                if tag == "ER":
                    if current:
                        records.append(_ris_to_record(current, path.name))
                    current = {}
                    last_tag = None
                else:
                    current.setdefault(tag, []).append(val)
            elif last_tag and line.strip():
                current[last_tag][-1] = f"{current[last_tag][-1]} {line.strip()}".strip()

    if current:
        records.append(_ris_to_record(current, path.name))
    return records


def _ris_to_record(entry: dict[str, list[str]], filename: str) -> dict[str, str]:
    authors = "; ".join(entry.get("AU", []))
    year = (entry.get("PY") or [""])[0][:4]
    title = (entry.get("TI") or entry.get("T1") or [""])[0]
    journal = (entry.get("JO") or entry.get("T2") or entry.get("JF") or [""])[0]
    doi = norm_doi((entry.get("DO") or [""])[0])
    issn = (entry.get("SN") or [""])[0]
    doc_type = (entry.get("TY") or [""])[0]
    keywords = "; ".join(entry.get("KW", []))
    abstract = " ".join(entry.get("AB", []))
    return {
        "sumber_db": "ieee",
        "berkas_sumber": filename,
        "penulis": authors,
        "tahun": year,
        "judul": title,
        "jurnal": journal,
        "doi": doi,
        "issn": issn,
        "jenis_dokumen": "Article" if doc_type == "JOUR" else doc_type,
        "bahasa": "English",
        "open_access": "",
        "cited_by": "",
        "kata_kunci": keywords,
        "abstrak": abstract,
        "eid": "",
    }


def merge_and_deduplicate() -> dict[str, Any]:
    """Merge Scopus and IEEE exports, deduplicate by DOI then normalized title."""
    scopus_recs = read_scopus_csv(SCOPUS_FILE)
    ieee_recs: list[dict[str, str]] = []
    ieee_per_file: dict[str, int] = {}
    for p in IEEE_FILES:
        recs = read_ieee_ris(p)
        ieee_per_file[p.name] = len(recs)
        ieee_recs.extend(recs)

    all_recs = scopus_recs + ieee_recs
    seen_doi: dict[str, dict[str, str]] = {}
    seen_title: dict[str, dict[str, str]] = {}
    unique: list[dict[str, str]] = []
    duplicates: list[dict[str, str]] = []

    for rec in all_recs:
        d = rec["doi"]
        t = norm_title(rec["judul"])
        matched: dict[str, str] | None = None
        reason = ""
        if d and d in seen_doi:
            matched = seen_doi[d]
            reason = "DOI"
        elif t and t in seen_title:
            matched = seen_title[t]
            reason = "judul_ternormalisasi"

        if matched is not None:
            if rec["sumber_db"] not in matched["sumber_db"].split(";"):
                matched["sumber_db"] = f"{matched['sumber_db']};{rec['sumber_db']}"
            duplicates.append(
                {
                    "duplikat_dari_id": matched["id_rekaman"],
                    "alasan_dedup": reason,
                    "sumber_db_duplikat": rec["sumber_db"],
                    "berkas_sumber": rec["berkas_sumber"],
                    "tahun": rec["tahun"],
                    "doi": rec["doi"],
                    "judul": rec["judul"],
                }
            )
            continue

        rec["id_rekaman"] = f"R{len(unique) + 1:03d}"
        unique.append(rec)
        if d:
            seen_doi[d] = rec
        if t:
            seen_title[t] = rec

    SARING_DIR.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "id_rekaman",
        "sumber_db",
        "berkas_sumber",
        "penulis",
        "tahun",
        "judul",
        "jurnal",
        "doi",
        "issn",
        "jenis_dokumen",
        "bahasa",
        "open_access",
        "cited_by",
        "kata_kunci",
        "abstrak",
        "eid",
    ]
    out_csv = SARING_DIR / "merged_records.csv"
    with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(unique)

    dup_csv = SARING_DIR / "duplicates_removed.csv"
    dup_fields = [
        "duplikat_dari_id",
        "alasan_dedup",
        "sumber_db_duplikat",
        "berkas_sumber",
        "tahun",
        "doi",
        "judul",
    ]
    with dup_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=dup_fields)
        writer.writeheader()
        writer.writerows(duplicates)

    summary = {
        "scopus_total": len(scopus_recs),
        "ieee_per_file": ieee_per_file,
        "ieee_total": len(ieee_recs),
        "total_teridentifikasi": len(all_recs),
        "duplikat_dihapus": len(duplicates),
        "duplikat_via_doi": sum(1 for x in duplicates if x["alasan_dedup"] == "DOI"),
        "duplikat_via_judul": sum(
            1 for x in duplicates if x["alasan_dedup"] == "judul_ternormalisasi"
        ),
        "rekaman_unik_disaring": len(unique),
        "unik_dari_ieee_saja": sum(1 for x in unique if x["sumber_db"] == "ieee"),
        "tumpang_tindih_scopus_ieee": sum(
            1 for x in unique if x["sumber_db"] == "scopus;ieee"
        ),
    }
    (SARING_DIR / "summary_dedup.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return summary


if __name__ == "__main__":
    stats = merge_and_deduplicate()
    print(json.dumps(stats, indent=2, ensure_ascii=False))
