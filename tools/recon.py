#!/usr/bin/env python3
"""Reconciliation report (report-only; never writes catalog).

KEV diff: CISA feed vs catalog kev flags -> missing/stale queues.
Source health: HEAD-check a bounded sample of source upstream URLs.
Truth-source: lists entries whose updated date is within --days for
manual/NVD field diff review (no auto-correction, no issue spam).
"""
import argparse, json, urllib.request
from pathlib import Path
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--repo",default="."); ap.add_argument("--source-limit",type=int,default=50); ap.add_argument("--out",default="")
    a=ap.parse_args(); repo=Path(a.repo)
    doc=json.loads((repo/"catalog.json").read_text()); items={i["id"]:i for i in doc["items"]}
    kev=json.load(urllib.request.urlopen("https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",timeout=60))
    kev_ids={v["cveID"] for v in kev["vulnerabilities"]}
    missing=sorted(kev_ids-set(items)); stale=sorted(i for i,x in items.items() if x["kev"] and i not in kev_ids)
    health=[]
    seen=set()
    for i in doc["items"]:
        for s in i.get("sources") or []:
            u=s.get("upstream") or ""
            if not u.startswith("http") or u in seen: continue
            seen.add(u)
            if len(health)>=a.source_limit: break
            try:
                req=urllib.request.Request(u,method="HEAD",headers={"User-Agent":"cofflab-recon"})
                with urllib.request.urlopen(req,timeout=15) as r: health.append({"url":u,"status":r.status})
            except Exception as e: health.append({"url":u,"status":str(e)[:120]})
        if len(health)>=a.source_limit: break
    report={"kev_feed_version":kev.get("catalogVersion"),"kev_feed_count":len(kev_ids),
            "catalog_entries":len(items),"missing":missing,"missing_count":len(missing),
            "stale":stale,"stale_count":len(stale),"source_health_sample":health,
            "truth_source_note":"Report-only. Compare NVD 48h modified fields against meta.yaml before any correction; this script never edits entries."}
    text=json.dumps(report,ensure_ascii=False,indent=2)
    if a.out: Path(a.out).write_text(text+"\n")
    print(f"missing={len(missing)} stale={len(stale)} source_sample={len(health)}")
    return 0
if __name__=="__main__": raise SystemExit(main())
