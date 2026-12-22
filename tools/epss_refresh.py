#!/usr/bin/env python3
"""Weekly EPSS refresh: targeted update, no full catalog regeneration.

Why: EPSS scores drift daily and the catalog copy went stale within a
day of the 2026-12-20 backfill (2026-12-21 audit). A full gen_catalog
regen needs the curator's local five-piece toolset (repro status, KEV
and timeline caches), so this script is self-contained instead: it
fetches FIRST EPSS scores for every CVE entry and rewrites only the
`epss` field wherever it is published -- entry meta.yaml blocks,
catalog.json, dataset/cofflab.jsonl + .csv, and the docs/data slices
(via tools/build_slices.py). It never touches repro, kev, in_the_wild,
mitigation, or any other field.

Safety: before writing, the script proves the update is epss-only --
same ID list in the same order, same repro/kev/wild/malware/category
distributions, and every non-epss field byte-identical after a JSON
round-trip. If FIRST returns scores for fewer than 90% of the CVEs
that currently carry one, the run aborts without writing (a partial
API outage must not blank the catalog). Entries FIRST has not scored
(non-CVE ids, unscored CVEs) keep whatever they had; no score is
invented and none is deleted.

Run by .github/workflows/epss-refresh.yml weekly; also runnable by
hand: python3 tools/epss_refresh.py --repo . [--dry-run]
"""

import argparse
import copy
import csv
import io
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_slices  # noqa: E402

API = "https://api.first.org/data/v1/epss"
BATCH = 100
CVE_RE = re.compile(r"^CVE-\d{4}-\d+$")
ID_RE = re.compile(r"^id:\s*(\S+)\s*$", re.M)
EPSS_BLOCK_RE = re.compile(r"^epss:\n(?:[ ]{2}.*\n)+", re.M)


def trim(num_str):
    """'0.004540000' -> '0.00454'; keeps precision, drops trailing zeros."""
    s = str(num_str).strip()
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s or "0"


def fetch(cves):
    """Return {cve: {score, percentile, date}} for CVEs FIRST scored."""
    out = {}
    for i in range(0, len(cves), BATCH):
        chunk = cves[i:i + BATCH]
        url = f"{API}?cve={','.join(chunk)}&limit={BATCH}"
        req = urllib.request.Request(
            url, headers={"User-Agent": "cofflab-epss-refresh"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            payload = json.load(resp)
        for row in payload.get("data", []):
            out[row["cve"]] = {
                "score": float(trim(row["epss"])),
                "percentile": float(trim(row["percentile"])),
                "date": row["date"],
            }
        print(f"  batch {i // BATCH + 1}: {len(chunk)} queried, "
              f"{len(payload.get('data', []))} scored")
        if i + BATCH < len(cves):
            time.sleep(1)
    return out


def write_meta_block(text, rec):
    block = (f"epss:\n  score: {trim(rec['score'])}\n"
             f"  percentile: {trim(rec['percentile'])}\n"
             f"  date: {rec['date']}\n")
    if EPSS_BLOCK_RE.search(text):
        return EPSS_BLOCK_RE.sub(block, text, count=1)
    for anchor in ("^notes:", "^collected:"):
        m = re.search(anchor, text, re.M)
        if m:
            return text[:m.start()] + block + text[m.start():]
    return text.rstrip("\n") + "\n" + block


def distribution(items):
    return {
        "entries": len(items),
        "ids": [i["id"] for i in items],
        "repro": Counter(i["repro"] for i in items),
        "kev": sum(1 for i in items if i["kev"]),
        "in_the_wild": sum(1 for i in items if i["in_the_wild"]),
        "malware": sum(1 for i in items if i["malware"]),
        "category": Counter(i["category"] for i in items),
    }


def strip_epss(doc):
    doc = copy.deepcopy(doc)
    for item in doc["items"]:
        item.pop("epss", None)
    return doc


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    repo = Path(args.repo).resolve()

    doc = json.loads((repo / "catalog.json").read_text(encoding="utf-8"))
    items = doc["items"]
    cve_ids = [i["id"] for i in items if CVE_RE.match(i["id"])]
    scored_before = {i["id"] for i in items if i.get("epss")}
    print(f"entries {len(items)}; CVE entries {len(cve_ids)}; "
          f"currently scored {len(scored_before)}")

    scores = fetch(sorted(cve_ids))
    dates = sorted({r["date"] for r in scores.values()})
    print(f"EPSS scored: {len(scores)}; data date(s): {', '.join(dates)}")
    kept = scored_before & set(scores)
    if scored_before and len(kept) < 0.9 * len(scored_before):
        print(f"ABORT: FIRST returned scores for only {len(kept)}/"
              f"{len(scored_before)} currently-scored CVEs; "
              "refusing to write a partial refresh.", file=sys.stderr)
        return 1

    new_doc = copy.deepcopy(doc)
    changed_items = 0
    for item in new_doc["items"]:
        rec = scores.get(item["id"])
        if rec and item.get("epss") != rec:
            item["epss"] = rec
            changed_items += 1
    print(f"catalog records with new EPSS values: {changed_items}")

    # Self-check: epss-only change, distributions invariant.
    assert distribution(items) == distribution(new_doc["items"]), \
        "distribution changed; aborting"
    assert strip_epss(doc) == strip_epss(new_doc), \
        "non-epss field changed; aborting"
    print("self-check OK: distributions unchanged, epss-only diff")

    if args.dry_run:
        print("dry-run: nothing written")
        return 0
    if not changed_items:
        print("no EPSS changes; nothing to write")
        return 0

    # meta.yaml blocks (source of truth for the next full regen).
    meta_changed = 0
    for item in new_doc["items"]:
        rec = scores.get(item["id"])
        if not rec:
            continue
        path = repo / item["path"] / "meta.yaml"
        old = path.read_text(encoding="utf-8")
        new = write_meta_block(old, rec)
        if new != old:
            path.write_text(new, encoding="utf-8")
            meta_changed += 1
    print(f"meta.yaml updated: {meta_changed}")

    (repo / "catalog.json").write_text(
        json.dumps(new_doc, ensure_ascii=False, indent=2, default=str)
        + "\n", encoding="utf-8")

    # dataset exports: same records, epss columns only.
    jsonl_path = repo / "dataset" / "cofflab.jsonl"
    lines = []
    for line in jsonl_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec["id"] in scores:
            rec["epss"] = scores[rec["id"]]
        lines.append(json.dumps(rec, ensure_ascii=False, default=str))
    jsonl_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    csv_path = repo / "dataset" / "cofflab.csv"
    rows = list(csv.reader(io.StringIO(
        csv_path.read_text(encoding="utf-8"))))
    head = rows[0]
    id_col = head.index("id")
    score_col = head.index("epss_score")
    pct_col = head.index("epss_percentile")
    for row in rows[1:]:
        rec = scores.get(row[id_col])
        if rec:
            row[score_col] = trim(rec["score"])
            row[pct_col] = trim(rec["percentile"])
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    csv_path.write_text(buf.getvalue(), encoding="utf-8")

    changed_slices = build_slices.write_slices(repo, new_doc)
    print(f"slices rewritten: {', '.join(changed_slices) or 'none'}")
    print(f"EPSS refresh done: {len(scores)} scored, "
          f"date {', '.join(dates)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
