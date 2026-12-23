#!/usr/bin/env python3
"""Reconciliation report (report-only; never writes catalog).

KEV diff: CISA feed vs catalog kev flags -> missing/stale queues.
P0 calibers: KEV caliber (kev && code_available && fix_status
!= patched) vs wild caliber (in_the_wild && code_available &&
fix_status != patched), with the explicit set difference
(kev_only = priority hunt queue, wild_only, intersection).
The wild caliber is not a subset of the KEV caliber, so the
difference is computed as sets, never as count subtraction.
Source health: HEAD-check a bounded sample of source upstream URLs.
Truth-source: lists entries whose updated date is within --days for
manual/NVD field diff review (no auto-correction, no issue spam).
"""
import argparse, json, urllib.request
from pathlib import Path

def p0_calibers(items):
    kev=[i["id"] for i in items if i.get("kev") and i.get("code_available") and i.get("fix_status")!="patched"]
    wild=[i["id"] for i in items if i.get("in_the_wild") and i.get("code_available") and i.get("fix_status")!="patched"]
    kev_set, wild_set=set(kev), set(wild)
    return {
        "definitions":{
            "kev_caliber":"kev && code_available && fix_status != patched",
            "wild_caliber":"in_the_wild && code_available && fix_status != patched",
            "kev_only":"kev_caliber minus wild_caliber (set difference); priority hunt queue, also published as docs/data/kev-not-wild.json",
            "wild_only":"wild_caliber minus kev_caliber (set difference)",
        },
        "counts":{"kev_caliber":len(kev),"wild_caliber":len(wild),
                  "intersection":len(kev_set & wild_set),
                  "kev_only":len(kev_set - wild_set),
                  "wild_only":len(wild_set - kev_set)},
        "kev_caliber":kev,"wild_caliber":wild,
        "intersection":[i for i in kev if i in wild_set],
        "kev_only":[i for i in kev if i not in wild_set],
        "wild_only":[i for i in wild if i not in kev_set],
    }

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--repo",default="."); ap.add_argument("--source-limit",type=int,default=50); ap.add_argument("--out",default=""); ap.add_argument("--unknown-baseline",type=int,default=384)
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
    p0=p0_calibers(doc["items"])
    unk=[i["id"] for i in doc["items"] if i.get("fix_status")=="unknown"]
    unknown={"count":len(unk),"baseline":a.unknown_baseline,
             "delta_vs_baseline":len(unk)-a.unknown_baseline,
             "alert":len(unk)>a.unknown_baseline,
             "note":"fix_status unknown must not regrow; new unknowns are checked against CNA/GHSA fixed fields before staying unknown.",
             "ids":unk}
    report={"fix_status_unknown":unknown,"kev_feed_version":kev.get("catalogVersion"),"kev_feed_count":len(kev_ids),
            "catalog_entries":len(items),"missing":missing,"missing_count":len(missing),
            "stale":stale,"stale_count":len(stale),"p0_calibers":p0,
            "source_health_sample":health,
            "truth_source_note":"Report-only. Compare NVD 48h modified fields against meta.yaml before any correction; this script never edits entries."}
    text=json.dumps(report,ensure_ascii=False,indent=2)
    if a.out: Path(a.out).write_text(text+"\n")
    c=p0["counts"]
    print(f"missing={len(missing)} stale={len(stale)} source_sample={len(health)}")
    print(f"p0 kev_caliber={c['kev_caliber']} wild_caliber={c['wild_caliber']} intersection={c['intersection']} kev_only={c['kev_only']} wild_only={c['wild_only']}")
    print("kev_only: "+" ".join(p0["kev_only"]))
    print("wild_only: "+" ".join(p0["wild_only"]))
    print(f"fix_status_unknown={unknown['count']} baseline={unknown['baseline']} delta={unknown['delta_vs_baseline']}" + (" ALERT regrowth" if unknown["alert"] else ""))
    return 0
if __name__=="__main__": raise SystemExit(main())
