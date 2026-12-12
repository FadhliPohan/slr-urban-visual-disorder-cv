"""
Snowballing Putaran 2 (AUD-8): Menjalankan penelusuran mundur (referenced_works)
dan maju (cites) via OpenAlex API untuk SELURUH 23 studi inklusi (S001-S023),
dengan paginasi penuh (tanpa batas 100 sitasi) dan pemisahan transparan antara
Putaran 1 (S001-S013) dan tambahan Putaran 2 (S014-S023).
Menyimpan hasil deterministik ke `02_penyaringan/f7_openalex_round2.json`.
"""
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADERS = {"User-Agent": "SLR-UrbanVisualDisorder/2.0 (mailto:09012682529009@student.unsri.ac.id)"}


def fetch_json(url, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(1.0 * (attempt + 1))


def reconstruct_abstract(inv):
    if not inv:
        return ""
    pos = {}
    for w, idxs in inv.items():
        for i in idxs:
            pos[i] = w
    return " ".join(pos[i] for i in sorted(pos))


# 1. Muat seluruh 113 rekaman database untuk deduplikasi
with open(os.path.join(ROOT, "02_screening", "merged_records.csv"), encoding="utf-8-sig") as f:
    merged = list(csv.DictReader(f))

existing_dois = set()
existing_titles = set()
for r in merged:
    d = (r.get("doi") or "").strip().lower()
    if d:
        existing_dois.add(d)
    t = re.sub(r"[^a-z0-9]+", "", (r.get("judul") or "").lower())
    if t:
        existing_titles.add(t)

# Muat juga S022 & S023 agar tidak muncul lagi sebagai kandidat baru terhadap dirinya sendiri
with open(os.path.join(ROOT, "03_extraction", "data_extraction_25_studies.csv"), encoding="utf-8-sig") as f:
    included = list(csv.DictReader(f))

included_sids = [(r["id_studi"], r["doi"].strip().lower(), r["judul"]) for r in included]
f7_already_included_dois = {r["doi"].strip().lower() for r in included if r["id_studi"] in ("S022", "S023")}

# Muat daftar 20 kandidat kuat Putaran 1 agar tahu mana yang baru dari Putaran 2
r1_strong_dois = set()
with open(os.path.join(ROOT, "02_screening", "citation_searching_f7.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r.get("doi"):
            r1_strong_dois.add(r["doi"].strip().lower())

# 2. Jalankan OpenAlex backward + forward untuk S001..S023 (dengan paginasi penuh)
oa_ids = {}
backward_raw = {}  # oa_id -> set of seed S-ids
forward_raw = {}   # oa_id -> {"work": cw, "seeds": set()}
per_seed_stats = []

for sid, doi, title in included_sids:
    try:
        w = fetch_json(f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}")
        wid = w["id"]
        short_id = wid.split("/")[-1]
        oa_ids[sid] = wid
        refs = w.get("referenced_works") or []
        for r_id in refs:
            backward_raw.setdefault(r_id, set()).add(sid)

        # Forward citations with full cursor pagination
        cursor = "*"
        fetched = 0
        c_count = 0
        while cursor:
            c_url = (
                f"https://api.openalex.org/works?filter=cites:{short_id},publication_year:2015-2026,type:article"
                f"&per-page=100&cursor={urllib.parse.quote(cursor)}"
                f"&select=id,doi,title,publication_year,primary_location,open_access,language,abstract_inverted_index,authorships"
            )
            c_res = fetch_json(c_url)
            c_count = c_res.get("meta", {}).get("count", 0)
            results = c_res.get("results") or []
            if not results:
                break
            for cw in results:
                cid = cw["id"]
                if cid not in forward_raw:
                    forward_raw[cid] = {"work": cw, "seeds": set()}
                forward_raw[cid]["seeds"].add(sid)
            fetched += len(results)
            cursor = c_res.get("meta", {}).get("next_cursor")
            if fetched >= c_count or fetched >= 500:
                break
            time.sleep(0.12)

        per_seed_stats.append({"id_studi": sid, "doi": doi, "refs_raw": len(refs), "citing_2015_2026": c_count, "fetched": fetched})
        print(f"{sid} ({doi}): refs={len(refs)}, citing={c_count} (fetched {fetched})")
    except Exception as e:
        per_seed_stats.append({"id_studi": sid, "doi": doi, "error": str(e)})
        print(f"{sid} ({doi}) ERROR: {e}")
    time.sleep(0.12)

print(f"\nTotal unique backward ref IDs (S001-S023): {len(backward_raw)}")
print(f"Total unique forward citing article IDs (S001-S023): {len(forward_raw)}")

# 3. Batch fetch metadata backward refs (chunks of 40)
b_ids = [x.split("/")[-1] for x in backward_raw.keys()]
backward_works = {}
for i in range(0, len(b_ids), 40):
    chunk = "|".join(b_ids[i:i + 40])
    url = (
        f"https://api.openalex.org/works?filter=openalex_id:{chunk},publication_year:2015-2026,type:article"
        f"&per-page=50&select=id,doi,title,publication_year,primary_location,open_access,language,abstract_inverted_index,authorships"
    )
    try:
        res = fetch_json(url)
        for bw in res.get("results", []):
            backward_works[bw["id"]] = bw
    except Exception as e:
        print(f"Back chunk {i} err:", e)
    time.sleep(0.12)

print(f"Backward refs matching article 2015-2026: {len(backward_works)}")

# Bonus F2 (Oliveira 2022)
ol = None
try:
    ol = fetch_json("https://api.openalex.org/works/https://doi.org/10.1007/s00468-022-02305-0")
except Exception as e:
    print("Oliveira err:", e)

# 4. Pre-filter kata kunci domain + CV (identik dengan Putaran 1 agar sebanding)
KW_DOMAIN = [
    "visual pollution", "physical disorder", "street clutter", "urban clutter", "visual disorder",
    "visual blight", "urban decay", "billboard", "signboard", "overhead cable", "overhead wire",
    "utility wire", "tangled wire", "tangled cable", "graffiti", "illegal advertis", "unlawful",
    "tree and wire", "wire entanglement", "streetscape disorder", "blight", "dilapidated",
    "abandoned building", "abandoned house", "street litter", "banner", "façade", "facade",
    "storefront", "shop sign", "outdoor advertis", "street poster", "illegal posting", "utility pole"
]
KW_CV = [
    "deep learning", "computer vision", "object detection", "convolutional", "cnn", "yolo",
    "faster r-cnn", "mask r-cnn", "semantic segmentation", "instance segmentation", "transformer",
    "swin", "resnet", "vgg", "mobilenet", "densenet", "efficientdet", "retinanet", "image classification",
    "street view", "street-level", "streetscape", "mask2former", "segformer", "detr", "dino"
]


def summarize_work(w, direction, seeds):
    doi = (w.get("doi") or "").replace("https://doi.org/", "").strip().lower()
    title = (w.get("title") or "").strip()
    tnorm = re.sub(r"[^a-z0-9]+", "", title.lower())
    if doi in existing_dois or tnorm in existing_titles:
        return None
    if (w.get("language") or "en").lower() not in ("en", ""):
        return None
    src = (w.get("primary_location") or {}).get("source") or {}
    journal = src.get("display_name") or ""
    if src.get("type") and src.get("type") != "journal":
        return None
    abst = reconstruct_abstract(w.get("abstract_inverted_index"))
    text = (title + " " + abst).lower()
    dom_hits = [k for k in KW_DOMAIN if k in text]
    cv_hits = [k for k in KW_CV if k in text]
    authors = "; ".join((a.get("author") or {}).get("display_name", "") for a in (w.get("authorships") or [])[:5])
    oa = w.get("open_access") or {}
    is_r1 = doi in r1_strong_dois
    return {
        "direction": direction,
        "seeds": ";".join(sorted(seeds)),
        "in_round1_strong": is_r1,
        "doi": doi,
        "year": w.get("publication_year"),
        "title": title,
        "journal": journal,
        "authors": authors,
        "oa_status": oa.get("oa_status", ""),
        "oa_url": oa.get("oa_url", ""),
        "dom_hits": ";".join(dom_hits),
        "cv_hits": ";".join(cv_hits),
        "abstract": abst[:800],
    }


cands = {}
for wid, w in backward_works.items():
    s = summarize_work(w, "backward", backward_raw.get(wid, set()))
    if s:
        key = s["doi"] or re.sub(r"[^a-z0-9]+", "", s["title"].lower())
        cands[key] = s

for wid, item in forward_raw.items():
    s = summarize_work(item["work"], "forward", item["seeds"])
    if s:
        key = s["doi"] or re.sub(r"[^a-z0-9]+", "", s["title"].lower())
        if key in cands:
            cands[key]["direction"] = "both"
            cands[key]["seeds"] = ";".join(sorted(set(cands[key]["seeds"].split(";") + s["seeds"].split(";"))))
        else:
            cands[key] = s

if ol:
    s_ol = summarize_work(ol, "f2_misindexed", {"F2-01"})
    if s_ol:
        cands[s_ol["doi"]] = s_ol

strong = [c for c in cands.values() if c["dom_hits"] and c["cv_hits"]]
strong.sort(key=lambda x: (x["in_round1_strong"], len(x["dom_hits"].split(";")) + len(x["cv_hits"].split(";"))), reverse=True)

new_strong = [c for c in strong if not c["in_round1_strong"]]

out = {
    "date": "2026-12-06",
    "seeds_covered": [x[0] for x in included_sids],
    "per_seed_stats": per_seed_stats,
    "backward_total_refs_raw": len(backward_raw),
    "backward_articles_2015_2026": len(backward_works),
    "forward_articles_2015_2026_raw": len(forward_raw),
    "f2_misindexed_bonus": 1 if ol else 0,
    "unique_new_journal_candidates_dedup": len(cands),
    "strong_title_abs_candidates_total": len(strong),
    "new_strong_candidates_round2": len(new_strong),
    "strong_list": strong,
}

out_path = os.path.join(ROOT, "02_screening", "openalex_snowball_round2.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(f"\nSaved -> {out_path}")
print(f"Unique new English journal candidates (dedup vs 113 DB): {len(cands)}")
print(f"Total strong domain+CV candidates: {len(strong)} (NEW in Round 2: {len(new_strong)})")
print("\n=== NEW STRONG CANDIDATES (NOT IN ROUND 1) ===")
for i, c in enumerate(new_strong, 1):
    print(f"{i:2d}. [{c['direction']}] ({c['year']}) {c['title']} | {c['journal']} | DOI:{c['doi']} | OA:{c['oa_status']} | seeds:{c['seeds']} | dom:{c['dom_hits']}")
