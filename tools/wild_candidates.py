#!/usr/bin/env python3
"""Check in-the-wild candidates against the catalog; emit a checklist.

The in_the_wild flag is curated, never automatic: it derives from
the exploitation-reports record maintained outside this repository,
and flipping it requires a dated, named exploitation source (see
docs/wild-signal-channel.md). This script is the intake half of that
channel: feed it candidate IDs from a signal source and it reports,
per ID, whether the entry exists, its current kev / in_the_wild /
mitigation state, and exactly what a curator must supply before the
flag can flip. It writes nothing.

Usage:
  python3 tools/wild_candidates.py CVE-2026-123456 [CVE-...]
  python3 tools/wild_candidates.py --file candidates.txt
"""

import argparse
import json
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"CVE-\d{4}-\d+|GHSA-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--file", help="file with candidate IDs, any format")
    ap.add_argument("--repo", default=".")
    args = ap.parse_args()
    raw = list(args.ids)
    if args.file:
        raw += ID_RE.findall(Path(args.file).read_text(encoding="utf-8"))
    found = []
    for token in raw:
        for m in ID_RE.findall(token):
            found.append(m.upper() if m.upper().startswith("CVE")
                         else "GHSA-" + m[5:].lower())
    candidates = list(dict.fromkeys(found))
    if not candidates:
        print("no candidate IDs given", file=sys.stderr)
        return 2
    doc = json.loads((Path(args.repo) / "catalog.json")
                     .read_text(encoding="utf-8"))
    by_id = {i["id"]: i for i in doc["items"]}
    for cid in candidates:
        item = by_id.get(cid)
        if item is None:
            print(f"- {cid}: NOT in catalog — intake first "
                  f"(advisory/report source), wild flag after.")
            continue
        state = (f"kev={item['kev']} in_the_wild={item['in_the_wild']} "
                 f"mitigation={'yes' if item.get('mitigation') else 'MISSING'} "
                 f"repro={item['repro']}")
        if item["in_the_wild"]:
            print(f"- {cid}: already flagged wild ({state})")
        else:
            print(f"- {cid}: candidate ({state}) — to flip, curator "
                  f"adds a dated exploitation-report item naming the "
                  f"source, backfills mitigation if missing, then "
                  f"regenerates the catalog.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
