#!/usr/bin/env python3
"""Build static JSON slices under docs/data/ for GitHub Pages.

Why: most machine consumers clone the whole repository (29k clones /
14 days at the 2026-12-21 audit) to read a few hundred records. The
slices are the cheap path: small static JSON on the Pages CDN, one
file per question (KEV only, in-the-wild only, one category, counts).

Single implementation, two callers:
- the local catalog generator (gen_catalog.py) calls build_slices()
  on every regeneration so slices never drift from catalog.json;
- the kev-sync workflow runs this file as a script after flipping
  kev flags in catalog.json, so the published slices match.

Slice contents:
- catalog.slim.json  copy of the root slim index (same records)
- kev.json           full catalog records, kev == true only
  (mitigation and KEV timeline included; that is the point)
- wild.json          full catalog records, in_the_wild == true only
- category-<cat>.json slim records for one category
- stats.json         counts (entries, kev, wild, malware, repro,
  category) plus generation metadata
- badge-*.json       shields.io endpoint payloads for dynamic badges
- index.json         manifest: every slice, record count, byte size

Files are rewritten only when their data changes (the `generated`
timestamp alone never triggers a rewrite), mirroring catalog.json /
catalog.slim.json handling in gen_catalog.py.
"""

import json
from pathlib import Path

CATEGORIES = ("web", "ai", "net", "runtime", "db", "os")
PAGES_BASE = "https://coff0xc.github.io/cofflab/data/"


def _slim_record(i):
    best = None
    for c in i.get("cvss") or []:
        try:
            score = float(c["score"])
        except (KeyError, TypeError, ValueError):
            continue
        key = (score, str(c.get("version") or ""))
        if best is None or key > best[0]:
            best = (key, score, str(c.get("version")))
    return {
        "id": i["id"],
        "product": (i.get("product") or {}).get("en", ""),
        "score_max": best[1] if best else None,
        "cvss_version": best[2] if best else None,
        "category": i["category"],
        "kev": i["kev"],
        "in_the_wild": i["in_the_wild"],
        "malware": i["malware"],
        "purl": i.get("purl"),
        "code_available": i["code_available"],
        "repro": i["repro"],
        "path": i["path"],
        "collected": i.get("collected"),
    }


def _doc(doc, kind, items):
    return {
        "schema_version": doc["schema_version"],
        "generated": doc["generated"],
        "kev_catalog_version": doc["kev_catalog_version"],
        "slice": kind,
        "entries": len(items),
        "items": items,
    }


def build_slice_docs(doc):
    """Return {filename: payload} for every slice, from a catalog doc."""
    items = doc["items"]
    slim = [_slim_record(i) for i in items]
    out = {
        "catalog.slim.json": _doc(doc, "catalog.slim", slim),
        "kev.json": _doc(doc, "kev", [i for i in items if i["kev"]]),
        "wild.json": _doc(
            doc, "wild", [i for i in items if i["in_the_wild"]]),
    }
    for cat in CATEGORIES:
        out[f"category-{cat}.json"] = _doc(
            doc, f"category-{cat}",
            [s for s in slim if s["category"] == cat])
    stats = {
        "schema_version": doc["schema_version"],
        "generated": doc["generated"],
        "kev_catalog_version": doc["kev_catalog_version"],
        "entries": len(items),
        "kev": sum(1 for i in items if i["kev"]),
        "in_the_wild": sum(1 for i in items if i["in_the_wild"]),
        "malware": sum(1 for i in items if i["malware"]),
        "code_available": sum(1 for i in items if i["code_available"]),
        "public_rce": sum(1 for i in items if i.get("public_rce")),
        "repro": {r: sum(1 for i in items if i["repro"] == r)
                  for r in ("Full", "Partial", "No target", "Pending")},
        "category": {c: sum(1 for i in items if i["category"] == c)
                     for c in CATEGORIES},
    }
    out["stats.json"] = stats
    for name, label, value, color in (
            ("badge-entries.json", "entries", stats["entries"], "blue"),
            ("badge-kev.json", "CISA KEV", stats["kev"], "red"),
            ("badge-wild.json", "in the wild",
             stats["in_the_wild"], "orange")):
        out[name] = {"schemaVersion": 1, "label": label,
                     "message": str(value), "color": color}
    manifest = {
        "schema_version": doc["schema_version"],
        "generated": doc["generated"],
        "kev_catalog_version": doc["kev_catalog_version"],
        "base_url": PAGES_BASE,
        "slices": {},
    }
    for name, payload in out.items():
        text = _render(payload)
        manifest["slices"][name] = {
            "url": PAGES_BASE + name,
            "entries": payload.get("entries"),
            "bytes": len(text.encode("utf-8")),
        }
    out["index.json"] = manifest
    return out


def _render(payload):
    """One compact record per line for item lists (grep-able, small)."""
    if isinstance(payload, dict) and isinstance(payload.get("items"), list):
        head = {k: v for k, v in payload.items() if k != "items"}
        lines = [json.dumps(head, ensure_ascii=False, default=str)[:-1]
                 + ', "items": [']
        lines += [json.dumps(i, ensure_ascii=False, default=str,
                             separators=(",", ":")) + ","
                  for i in payload["items"]]
        if payload["items"]:
            lines[-1] = lines[-1][:-1]
        lines.append("]}")
        return "\n".join(lines) + "\n"
    return json.dumps(payload, ensure_ascii=False, indent=2,
                      default=str) + "\n"


def _same_data(old_text, payload):
    """True when the file on disk carries the same data, ignoring the
    generated timestamp (and manifest byte counts derived from it)."""
    try:
        old = json.loads(old_text)
    except Exception:
        return False
    new = json.loads(_render(payload))
    for d in (old, new):
        if isinstance(d, dict):
            d.pop("generated", None)
    return old == new


def write_slices(repo, doc, dry_run=False):
    """Write docs/data/* under repo. Returns list of changed filenames."""
    data_dir = Path(repo) / "docs" / "data"
    changed = []
    for name, payload in build_slice_docs(doc).items():
        path = data_dir / name
        if path.is_file() and _same_data(
                path.read_text(encoding="utf-8"), payload):
            continue
        changed.append(name)
        if not dry_run:
            data_dir.mkdir(parents=True, exist_ok=True)
            path.write_text(_render(payload), encoding="utf-8")
    return changed


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".",
                    help="repository root holding catalog.json")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    repo = Path(args.repo).resolve()
    doc = json.loads((repo / "catalog.json").read_text(encoding="utf-8"))
    changed = write_slices(repo, doc, dry_run=args.dry_run)
    for name in changed:
        print(f"{'would write' if args.dry_run else 'wrote'} "
              f"docs/data/{name}")
    if not changed:
        print("docs/data slices unchanged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
