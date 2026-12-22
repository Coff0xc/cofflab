#!/usr/bin/env python3
"""Sync kev flags in catalog.json against the live CISA KEV feed.

Self-contained by design: the kev-sync workflow has no local caches
(repro-status.json, kev-cache.json, the in-the-wild reports file all
live outside the repository), so this script reads only catalog.json
and the public KEV feed, and touches only kev-derived fields:

- item.kev, item.timeline.kev_added, item.timeline.kev_due
- top-level kev_catalog_version
- the matching kev fields in catalog.slim.json
- docs/data/* slices, rebuilt by tools/build_slices.py

It never touches repro, in_the_wild, mitigation, or entry files.
Mitigation is curated by humans: when a newly KEV-listed entry has
no mitigation block, the script reports it (the workflow opens an
issue) instead of inventing guidance.

Stale-feed guard: a fetched feed whose catalogVersion is older than
the version recorded in catalog.json is a CDN-stale copy (observed
2026-11-26); the run aborts without changes. A feed with the same
version but different membership is still diffed (CISA occasionally
revises in place), and removals are reported but NOT auto-unflagged:
an entry leaving KEV is a curation decision, flagged in the report
for a human, because the local generator would re-derive the flag
from the same feed on its next run anyway.

Usage:
  python3 tools/kev_sync.py [--repo .] [--dry-run] [--report PATH]
Exit code 0 always on a completed diff (changes or not); nonzero
only when the feed cannot be fetched or parsed (fail closed).
"""

import argparse
import json
import sys
import urllib.request
from pathlib import Path

KEV_URL = ("https://www.cisa.gov/sites/default/files/feeds/"
           "known_exploited_vulnerabilities.json")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_slices


def fetch_kev():
    req = urllib.request.Request(
        KEV_URL, headers={"User-Agent": "cofflab-kev-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        feed = json.load(r)
    vulns = {v["cveID"]: v for v in feed["vulnerabilities"]}
    return str(feed.get("catalogVersion", "")), \
        str(feed.get("dateReleased", "")), vulns


def sync(repo, dry_run=False):
    repo = Path(repo)
    doc = json.loads((repo / "catalog.json").read_text(encoding="utf-8"))
    version, released, vulns = fetch_kev()
    recorded = str(doc.get("kev_catalog_version", ""))
    report = {
        "feed_catalog_version": version,
        "feed_date_released": released,
        "recorded_catalog_version": recorded,
        "feed_entries": len(vulns),
        "newly_flagged": [],
        "removed_from_feed_still_flagged": [],
        "kev_without_mitigation": [],
        "stale_feed": False,
    }
    if recorded and version and version < recorded:
        report["stale_feed"] = True
        return report, doc, False
    changed = False
    for item in doc["items"]:
        in_feed = item["id"] in vulns
        if in_feed and not item["kev"]:
            item["kev"] = True
            item["timeline"]["kev_added"] = \
                vulns[item["id"]].get("dateAdded")
            item["timeline"]["kev_due"] = \
                vulns[item["id"]].get("dueDate")
            report["newly_flagged"].append(item["id"])
            changed = True
        elif in_feed and item["kev"]:
            # Keep timeline dates aligned with the feed.
            for field, key in (("kev_added", "dateAdded"),
                               ("kev_due", "dueDate")):
                if item["timeline"].get(field) != \
                        vulns[item["id"]].get(key):
                    item["timeline"][field] = vulns[item["id"]].get(key)
                    changed = True
        elif item["kev"] and not in_feed:
            report["removed_from_feed_still_flagged"].append(item["id"])
        if item["kev"] and not item.get("mitigation"):
            report["kev_without_mitigation"].append(item["id"])
    if version and version != recorded:
        doc["kev_catalog_version"] = version
        changed = True
    if changed and not dry_run:
        (repo / "catalog.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=2,
                       default=str) + "\n", encoding="utf-8")
        _sync_slim(repo, doc)
        build_slices.write_slices(repo, doc)
    return report, doc, changed


def _sync_slim(repo, doc):
    """Mirror kev flags into catalog.slim.json, preserving its
    one-record-per-line layout (same rendering as build_slices)."""
    slim_path = repo / "catalog.slim.json"
    slim = json.loads(slim_path.read_text(encoding="utf-8"))
    kev_by_id = {i["id"]: i["kev"] for i in doc["items"]}
    for s in slim["items"]:
        s["kev"] = kev_by_id.get(s["id"], s["kev"])
    slim["kev_catalog_version"] = doc["kev_catalog_version"]
    slim_path.write_text(build_slices._render(slim), encoding="utf-8")


def render_report(report):
    lines = [
        "## KEV sync report",
        "",
        f"- Feed catalog version: {report['feed_catalog_version']} "
        f"(released {report['feed_date_released']}, "
        f"{report['feed_entries']} entries)",
        f"- Recorded in catalog.json: "
        f"{report['recorded_catalog_version']}",
    ]
    if report["stale_feed"]:
        lines.append("- Stale feed copy detected; no changes made.")
        return "\n".join(lines) + "\n"
    for title, key in (
            ("Newly flagged kev=true", "newly_flagged"),
            ("Flagged in catalog but no longer in feed "
             "(human decision, not auto-unflagged)",
             "removed_from_feed_still_flagged"),
            ("KEV entries without curated mitigation "
             "(needs curation, never auto-generated)",
             "kev_without_mitigation")):
        ids = report[key]
        lines += ["", f"### {title}: {len(ids)}"]
        lines += [f"- {i}" for i in ids] or ["- none"]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--dry-run", action="store_true",
                    help="diff and report only, write nothing")
    ap.add_argument("--report", help="write the markdown report here")
    ap.add_argument("--json-report", help="write the JSON report here")
    args = ap.parse_args()
    try:
        report, _doc, changed = sync(args.repo, dry_run=args.dry_run)
    except Exception as e:
        print(f"kev-sync failed closed: {e}", file=sys.stderr)
        return 1
    text = render_report(report)
    print(text)
    print(f"changed: {changed}")
    if args.report:
        Path(args.report).write_text(text, encoding="utf-8")
    if args.json_report:
        Path(args.json_report).write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8")
    # Machine-readable line for the workflow.
    print("KEV_SYNC_NEEDS_ISSUE=" + str(bool(
        report["newly_flagged"]
        or report["removed_from_feed_still_flagged"]
        or report["kev_without_mitigation"])).lower())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
