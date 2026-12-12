"""Compute Cohen's kappa between AI screening proposals and independent owner validation.

Reads 02_screening/title_abstract_screening.csv and evaluates all rows where
`keputusan_pemilik` is filled (maps RAGU -> INC for binary screen-in/screen-out kappa),
also reporting the non-RAGU definite subsample and saving `summary_kappa.json`.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "02_screening" / "title_abstract_screening.csv"
OUT_JSON = ROOT / "02_screening" / "summary_kappa.json"


def cohens_kappa(y_true: list[str], y_pred: list[str]) -> tuple[float, float, int]:
    """Compute binary Cohen's kappa and raw observed agreement."""
    n = len(y_true)
    if n == 0:
        return 0.0, 0.0, 0
    labels = sorted(set(y_true) | set(y_pred))
    po = sum(1 for a, b in zip(y_true, y_pred) if a == b) / n
    pe = sum(
        (sum(1 for a in y_true if a == lbl) / n)
        * (sum(1 for b in y_pred if b == lbl) / n)
        for lbl in labels
    )
    kappa = 1.0 if pe == 1.0 else (po - pe) / (1.0 - pe)
    return kappa, po, n


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    ai_bin: list[str] = []
    owner_bin: list[str] = []
    def_ai: list[str] = []
    def_own: list[str] = []
    ragu_inc = 0
    ragu_exc = 0
    disagreements: list[tuple[str, str, str, str, str]] = []

    for r in rows:
        own = (r.get("keputusan_pemilik") or "").strip().upper()
        if not own:
            continue
        raw_ai = r["usulan_claude"].strip().upper()
        ai = "INC" if raw_ai in ("INC", "RAGU") else "EXC"
        own_norm = "INC" if own in ("INC", "RAGU") else "EXC"
        ai_bin.append(ai)
        owner_bin.append(own_norm)
        if raw_ai == "RAGU":
            if own_norm == "INC":
                ragu_inc += 1
            else:
                ragu_exc += 1
        else:
            def_ai.append(ai)
            def_own.append(own_norm)
        if ai != own_norm:
            disagreements.append((r["id_rekaman"], raw_ai, own_norm, r.get("keputusan_final", ""), r["judul"]))

    if not owner_bin:
        print("Belum ada kolom `keputusan_pemilik` yang diisi pada penyaringan_judul_abstrak.csv.")
        return

    k_all, po_all, n_all = cohens_kappa(owner_bin, ai_bin)
    k_def, po_def, n_def = cohens_kappa(def_own, def_ai)

    summary = {
        "n_total": n_all,
        "observed_agreement_all": round(po_all, 4),
        "cohens_kappa_all": round(k_all, 4),
        "n_definite_non_ragu": n_def,
        "observed_agreement_definite": round(po_def, 4),
        "cohens_kappa_definite": round(k_def, 4),
        "n_ragu_borderline": ragu_inc + ragu_exc,
        "ragu_owner_inc": ragu_inc,
        "ragu_owner_exc": ragu_exc,
        "n_disagreements": len(disagreements),
        "disagreement_ids": [d[0] for d in disagreements],
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Stratified sample (n={n_all}): observed_agreement={po_all:.4f} ({sum(a==b for a,b in zip(ai_bin,owner_bin))}/{n_all}) | Cohens_kappa={k_all:.4f}")
    print(f"Definite non-RAGU (n={n_def}): observed_agreement={po_def:.4f} ({sum(a==b for a,b in zip(def_ai,def_own))}/{n_def}) | Cohens_kappa={k_def:.4f}")
    print(f"Borderline RAGU   (n={ragu_inc+ragu_exc}): owner INC={ragu_inc}, owner EXC={ragu_exc}")
    if disagreements:
        print(f"Disagreements pre-reconciliation ({len(disagreements)}):")
        for rid, a, o, fin, title in disagreements:
            print(f"  {rid}: AI={a} vs Pemilik={o} -> Final={fin} | {title[:70]}")


if __name__ == "__main__":
    main()
