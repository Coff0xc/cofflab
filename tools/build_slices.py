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
  category, purl coverage, P0 two-caliber counts) plus metadata
- p0.json            P0 KEV caliber: kev && code_available &&
  fix_status != patched
- kev-not-wild.json  P0 KEV caliber minus confirmed in-the-wild:
  the priority hunt queue (KEV-listed, code collected, not
  patched, not yet wild-flagged)
- badge-*.json       shields.io endpoint payloads for dynamic badges
- evidence-v0.json   experimental evidence-layer pilot slice (24 entries;
                     not a basis for automatic determination)
- remediation-pilot.json  experimental benign-check / temporary-fix /
                     patch-guidance slice (all KEV, in-the-wild, and
                     P1 entries plus head cohorts; filename
                     kept from the pilot for URL stability; checks not
                     executed, inconclusive)
- index.json         manifest: every slice, record count, byte size

Files are rewritten only when their data changes (the `generated`
timestamp alone never triggers a rewrite), mirroring catalog.json /
catalog.slim.json handling in gen_catalog.py.
"""

import json
import re, re
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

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
        "fix_status": i.get("fix_status"),
        "normalized_score": i.get("normalized_score"),
        "priority": i.get("priority"),
        "buildable": i.get("buildable"),
        "env_ref": i.get("env_ref"),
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


ECO={"npm":"npm","pypi":"PyPI","gem":"RubyGems","cargo":"crates.io","golang":"Go","maven":"Maven","nuget":"NuGet"}
def _p0(items):
    return [i for i in items if i.get("kev") and i.get("code_available") and i.get("fix_status")!="patched"]
def _p0_wild(items):
    return [i for i in items if i.get("in_the_wild") and i.get("code_available") and i.get("fix_status")!="patched"]
def p0_calibers(items):
    """Both P0 calibers and their explicit set difference.

    KEV caliber (p0.json): kev && code_available && fix_status
    != patched. Wild caliber: same with in_the_wild in place of
    kev. The wild caliber is not a subset of the KEV caliber, so
    kev_only is computed as a set difference, never as a count
    subtraction.
    """
    kev=_p0(items); wild=_p0_wild(items)
    wild_ids={i["id"] for i in wild}; kev_ids={i["id"] for i in kev}
    return {"kev":kev,"wild":wild,
            "intersection":[i for i in kev if i["id"] in wild_ids],
            "kev_only":[i for i in kev if i["id"] not in wild_ids],
            "wild_only":[i for i in wild if i["id"] not in kev_ids]}
def _updates(doc, old_slim=None, old_updates=None):
    items=doc["items"]; today=str(doc["generated"])[:10]
    days={}
    if old_updates:
        for d in old_updates.get("days",[]): days[d["date"]]=d
    def day(date):
        return days.setdefault(date,{"date":date,"added":[],"state_flipped":[],"new_kev":[]})
    for i in items:
        c=i.get("collected")
        if c: 
            d=day(str(c)[:10])
            if i["id"] not in d["added"]: d["added"].append(i["id"])
        ka=(i.get("timeline") or {}).get("kev_added")
        if ka:
            d=day(str(ka)[:10])
            if i["id"] not in d["new_kev"]: d["new_kev"].append(i["id"])
    if old_slim:
        old={x["id"]:x for x in old_slim.get("items",[])}
        d=day(today)
        for i in items:
            o=old.get(i["id"])
            if not o: continue
            flips=[f for f in ("kev","in_the_wild","repro","code_available") if o.get(f)!=i.get(f)]
            if flips and not any(x["id"]==i["id"] for x in d["state_flipped"]):
                d["state_flipped"].append({"id":i["id"],"fields":flips})
    # keep last 90 days relative to generated date
    cutoff=sorted(days)[-90:] if days else []
    return {"schema_version":doc["schema_version"],"generated":doc["generated"],
            "note":"Daily delta: added by collected date, new_kev by timeline.kev_added, state_flipped vs previous published slim (kev/in_the_wild/repro/code_available). Query: filter days by date >= since.",
            "days":[days[d] for d in cutoff]}
def _osv(doc):
    out=[]
    for i in doc["items"]:
        if not i.get("purl"): continue
        affected=[]
        for purl in i["purl"]:
            m=re.match(r"pkg:([^/]+)/(.+?)(?:@(.+))?$",purl)
            if not m: continue
            eco,name,ver=m.groups()
            a={"package":{"ecosystem":ECO.get(eco,eco),"name":name,"purl":purl}}
            if i.get("ranges"): a["ranges"]=i["ranges"]
            if ver: a["versions"]=[ver]
            affected.append(a)
        if not affected: continue
        rec={"schema_version":"1.7.0","id":i["id"],"modified":doc["generated"],
             "published":((i.get("timeline") or {}).get("disclosed") or i.get("collected") or str(doc["generated"])[:10])+"T00:00:00Z",
             "summary":(i.get("product") or {}).get("en",""),"affected":affected,
             "references":[{"type":"WEB","url":"https://github.com/Coff0xc/cofflab/tree/main/"+i["path"]}]}
        sev=[{"type":"CVSS_V3","score":c["vector"]} for c in (i.get("scores") or []) if c.get("vector")]
        if sev: rec["severity"]=sev
        out.append(rec)
    return {"schema_version":doc["schema_version"],"generated":doc["generated"],"slice":"osv","entries":len(out),"items":out,
            "note":"OSV records only for entries with recorded purl; ecosystem never guessed."}
def _atom(doc, items, title):
    items=sorted(items,key=lambda x:(str(x.get("collected") or ""),x["id"]),reverse=True)[:100]
    entries=""
    for i in items:
        date=str(i.get("collected") or doc["generated"])[:10]
        entries+=f"<entry><title>{xml_escape(i['id'])} {xml_escape((i.get('product') or {}).get('en',''))}</title><id>urn:cofflab:{xml_escape(i['id'])}</id><updated>{date}T00:00:00Z</updated><link href=\"https://coff0xc.github.io/cofflab/#{xml_escape(i['id'])}\"/><summary>KEV={i.get('kev')} wild={i.get('in_the_wild')} repro={xml_escape(str(i.get('repro')))} priority={xml_escape(str(i.get('priority')))}</summary></entry>\n"
    return f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>{xml_escape(title)}</title><id>urn:cofflab:feed:{xml_escape(title)}</id><updated>{doc["generated"]}</updated>\n{entries}</feed>\n'

def _evidence_high_value(doc, items):
    """Experimental evidence skeleton for high-value cohorts.

    Cohorts: P0 both calibers, in-the-wild with code, KEV added in
    the 7 days before the catalog snapshot. Records are catalog
    restatements only: no vendor claim is inferred from a catalog
    label, no lab observation is generated without an experiment
    record, and gaps stay explicit. Not for automatic determination.
    """
    from datetime import date, timedelta
    gen = (doc.get("generated") or "")[:10]
    try:
        cutoff = (date.fromisoformat(gen) - timedelta(days=7)).isoformat()
    except Exception:
        cutoff = "9999-12-31"
    cohorts = {}
    def add(name, pred):
        cohorts[name] = [i for i in items if pred(i)]
    add("p0_kev_caliber", lambda i: i.get("kev") and i.get("code_available") and i.get("fix_status") != "patched")
    add("p0_wild_caliber", lambda i: i.get("in_the_wild") and i.get("code_available") and i.get("fix_status") != "patched")
    add("wild_with_code", lambda i: i.get("in_the_wild") and i.get("code_available"))
    add("kev_new_7d", lambda i: bool((i.get("timeline") or {}).get("kev_added")) and i["timeline"]["kev_added"] >= cutoff)
    seen = {}
    for name, lst in cohorts.items():
        for i in lst:
            seen.setdefault(i["id"], (i, []))[1].append(name)
    records = []
    for eid in sorted(seen):
        i, names = seen[eid]
        records.append({
            "evidence_id": f"ev-hv-{eid}", "entry_id": eid,
            "cohorts": names, "claim_type": "catalog_restatement",
            "catalog_label": {"repro": i.get("repro"), "fix_status": i.get("fix_status"),
                              "kev": bool(i.get("kev")), "in_the_wild": bool(i.get("in_the_wild")),
                              "code_available": bool(i.get("code_available"))},
            "scope": {"product": (i.get("product") or {}).get("en", ""),
                      "affected": i.get("affected") or "", "ranges": i.get("ranges") or []},
            "source_refs": [{"id": s.get("id"), "upstream": s.get("upstream"),
                             "pinned": False} for s in (i.get("sources") or [])],
            "gaps": ["vendor_fix_claim_not_verified",
                     "independent_fix_assessment_missing"],
            "status": "experimental"})
    counts = {k: len(v) for k, v in cohorts.items()}
    counts["unique_entries"] = len(records)
    return {"schema_version": doc["schema_version"], "generated": doc["generated"],
            "slice": "evidence-high-value", "status": "experimental",
            "data_revision": "evidence-high-value-r1-2026-12-24",
            "note": "Experimental evidence skeleton for high-value cohorts; catalog restatements only, not a basis for automatic determination.",
            "kev_new_cutoff": cutoff, "counts": counts,
            "entries": len(records), "items": records}


def _range_fixed_events(ranges):
    """Fixed-version tokens from structured ranges (OSV-style events)."""
    out = []
    for r in ranges or []:
        if not isinstance(r, dict):
            continue
        for e in r.get("events") or []:
            if isinstance(e, dict) and e.get("fixed"):
                out.append(str(e["fixed"]))
        if r.get("fixed"):
            out.append(str(r["fixed"]))
    return out


def _static_consistency(i, fixed, mit):
    """Static cross-check of one remediation record against its entry.

    Checks only that the benign-check basis, ranges, fixed field,
    fix_status, and mitigation block agree with each other. This is
    not execution evidence: a consistent record still has
    executed=false and stays inconclusive.
    """
    checks = {}
    issues = []
    checks["affected_present"] = bool(i.get("affected"))
    if not checks["affected_present"]:
        issues.append("affected_missing")
    ranges = i.get("ranges") or []
    checks["ranges_present"] = bool(ranges)
    if not ranges:
        issues.append("ranges_missing")
    range_fixed = _range_fixed_events(ranges)
    checks["range_fixed_events"] = range_fixed
    if range_fixed:
        norm = fixed.lower().replace(" ", "")
        checks["range_fixed_in_fixed_field"] = all(
            tok.lower().lstrip("v").replace(" ", "") in norm
            for tok in range_fixed)
        if not checks["range_fixed_in_fixed_field"]:
            issues.append("range_fixed_not_in_fixed_field")
    elif ranges:
        checks["range_fixed_in_fixed_field"] = None
        issues.append("range_has_no_fixed_event")
    checks["fixed_present"] = bool(fixed)
    status = i.get("fix_status")
    if status == "patched" and not fixed:
        issues.append("patched_without_fixed_version")
    if fixed and status in ("unpatched", "wontfix", "unknown"):
        # Fixed text on a non-patched record is usually a no-fix
        # instruction (remove/replace/EOL), not a version.
        checks["fixed_field_on_nonpatched"] = True
        issues.append("fixed_field_is_no_fix_instruction")
    checks["mitigation_complete"] = all(
        mit.get(k) for k in ("patch", "workaround", "detection"))
    if not checks["mitigation_complete"]:
        issues.append("mitigation_incomplete")
    hard = {"range_fixed_not_in_fixed_field",
            "patched_without_fixed_version", "affected_missing"}
    if hard & set(issues):
        verdict = "inconsistent"
    elif issues:
        verdict = "consistent_with_gaps"
    else:
        verdict = "consistent"
    return {"status": verdict, "checks": checks, "issues": issues,
            "executed": False,
            "note": ("Static agreement of affected/ranges/fixed/"
                     "fix_status/mitigation only; not execution "
                     "evidence.")}


def _benign_script(kind, product, ranges, fixed):
    """Readable, self-written benign-check snippet for head records.

    Presence/version/configuration determination only. The snippet is
    a template for the operator's own asset: placeholders must be
    filled from local inventory, it sends no exploit payload, runs no
    collected code, and was not executed for this slice (the record
    stays executed=false / inconclusive).
    """
    rng = repr(ranges or [])
    head = (
        "# Benign presence check for " + product + " (template, not executed)\n"
        "# Fill placeholders from your own inventory. No exploit payload,\n"
        "# no collected PoC code, no state change on the target.\n"
        "RANGES = " + rng + "\n"
        "FIXED = " + repr(fixed or "") + "\n")
    if kind == "benign_probe":
        body = (
            "import http.client\n"
            "HOST = '<host-from-your-inventory>'\n"
            "MARKER_PATH = '/<self-chosen-benign-marker>'\n"
            "conn = http.client.HTTPSConnection(HOST, timeout=5)\n"
            "conn.request('HEAD', MARKER_PATH)  # marker only, no payload\n"
            "resp = conn.getresponse(); resp.read()\n"
            "print('status', resp.status, 'server', resp.getheader('Server'))\n"
            "# Compare the served version against RANGES / FIXED above.\n")
    elif kind == "config_check":
        body = (
            "CHECKLIST = {\n"
            "    'affected_version_present': None,  # from inventory\n"
            "    'vulnerable_surface_enabled': None,  # from config audit\n"
            "    'reachable_without_credentials': None,  # from network policy\n"
            "}\n"
            "print(CHECKLIST)\n"
            "# All three True = affected configuration present.\n"
            "# Any None = inconclusive; do not guess.\n")
    else:
        body = (
            "INSTALLED = '<version-from-package-or-banner>'\n"
            "def key(v):\n"
            "    return tuple(int(x) if x.isdigit() else x\n"
            "                 for x in v.replace('-', '.').split('.'))\n"
            "for r in RANGES:\n"
            "    ev = {list(e)[0]: list(e.values())[0] for e in r['events']}\n"
            "    lo = ev.get('introduced', '0')\n"
            "    if 'fixed' in ev:\n"
            "        print('affected' if key(lo) <= key(INSTALLED) < key(ev['fixed']) else 'not-in-range')\n"
            "    elif 'last_affected' in ev:\n"
            "        print('affected' if key(lo) <= key(INSTALLED) <= key(ev['last_affected']) else 'not-in-range')\n"
            "if not RANGES:\n"
            "    print('inconclusive: no structured range recorded')\n")
    return {"language": "python", "code": head + body,
            "executed": False, "status": "inconclusive",
            "boundary": ("Template for the operator's own asset; "
                         "placeholders filled from local inventory; "
                         "presence/version/configuration only.")}


def _temp_fix_snippet(product):
    """Generic interim-control template; adapt, do not deploy blind."""
    return {
        "kind": "access_restriction_template",
        "snippet": (
            "# Interim control template for " + product + " -- adapt to\n"
            "# your stack and the workaround text in this record.\n"
            "# 1) Restrict the affected surface to a management allowlist:\n"
            "#    nginx:  location <affected-path> { allow <mgmt-cidr>; deny all; }\n"
            "#    WAF:    block untrusted sources on <affected-path> until patched\n"
            "# 2) Disable the named feature if the workaround offers it.\n"
            "# 3) Keep the detection guidance on until the fixed release\n"
            "#    is deployed and the benign check reads not-in-range.\n"),
        "boundary": ("Generic template with placeholders, not a "
                     "vendor-issued rule; the curated workaround "
                     "text in this record governs.")}




# Order matters: specific product families before the broad agent /
# framework buckets. 2026-12-25 second pass: the other-ai bucket held
# 73 of 205 AI entries; coding assistants, chat apps, image/speech
# generation, RAG, AI security and observability products now get
# their own labels, and known agent/inference products are named
# explicitly. Two malicious-package entries (anthropic-utils,
# claude-utils) stay other-ai on purpose: the package name is a lure,
# not a product family.
_AI_SUBCATS = [
    ("mcp", r"\bmcp\b|model context protocol|mcpjungle|mcpjam|dbhub"),
    ("llm-gateway", r"gateway|litellm|one-api|new-api|proxy|omniroute"),
    ("inference", r"vllm|ollama|sglang|llama\.cpp|triton|inference|lm studio|gpustack|lmdeploy|mooncake|lmcache"),
    ("coding-assistant", r"cursor|opencode|gemini cli|mistral vibe|ibm bob|deepseek harness|reasonix|continue"),
    ("rag", r"lightrag|weknora|yuxi|semantic-cache|unstract|knowns"),
    ("image-gen", r"comfyui|sd\.next|dgenerate|stable diffusion"),
    ("speech", r"gpt-sovits|watson speech|text-to-speech"),
    ("ai-security", r"fickling|guardrails|ai red team"),
    ("observability", r"logfire|arize|phoenix|fiftyone|langfuse"),
    ("chat-app", r"open webui|librechat|joyland|copilot|witsy|dialoqbase|aiui|pluggedin|splunk ai assistant|servicenow ai"),
    ("agent-framework", r"agent|autogpt|crewai|langgraph|nanobot|openclaw|artex|letta|praisonai|obot|joinly|network-ai|\beve\b|openhuman|newclaw|holaos|taos|omnigent|microsoft ufo|skillhub|aio sandbox|flyto|minds|zyrabit|nullhub|agenticseek|openshell"),
    ("llm-framework", r"langchain|llamaindex|haystack|dspy|langflow|flowise|dify|spring ai|languagemodels|pydantic|mesop|marimo"),
    ("vector-db", r"vector|milvus|weaviate|chroma|qdrant|pgvector|lancedb|vespa"),
    ("ml-platform", r"mlflow|monai|jupyter|ray\b|kubeflow|sagemaker|submarine|dlomix|schmitech"),
]

def _ai_subcategory(item):
    """Best-effort AI subcategory from product/affected text (slice only)."""
    text = ((item.get("product") or {}).get("en", "") + " "
            + (item.get("affected") or "")).lower()
    for name, pat in _AI_SUBCATS:
        if re.search(pat, text):
            return name
    return "other-ai"

def _remediation(doc, items):
    """Benign-check + temporary-fix + patch-guidance slice.

    Cohort: every KEV entry, every in-the-wild entry, and every P1
    entry, plus the head cohorts (P0 both calibers and in-the-wild
    with code). Head records also carry a readable benign-check
    script template and a generic interim-control snippet.
    Benign checks are presence/version/configuration determinations
    and benign-marker readback descriptions only -- never weaponized
    exploitation, never collected PoC code. Nothing here was
    executed for this slice: every record is inconclusive until a
    self-written trigger is run against an isolated target under the
    existing repro rules. Temporary-fix and patch text restate the
    curated mitigation and fixed fields; gaps stay explicit instead
    of being filled. Head-cohort records also carry a static
    consistency verdict (see _static_consistency); consistent head
    records are marked verification_level=static_consistent, which
    does not change executed/status.
    """
    cal = p0_calibers(items)
    cohorts = {}
    def add(name, lst):
        for i in lst:
            cohorts.setdefault(i["id"], (i, []))[1].append(name)
    add("kev", [i for i in items if i.get("kev")])
    add("in_the_wild", [i for i in items if i.get("in_the_wild")])
    add("p1", [i for i in items if i.get("priority") == "P1"])
    add("ai", [i for i in items if i.get("category") == "ai"])
    add("p0_kev_caliber", cal["kev"])
    add("p0_wild_caliber", cal["wild"])
    add("wild_with_code",
        [i for i in items if i.get("in_the_wild") and i.get("code_available")])
    head_ids = {i["id"] for i in cal["kev"] + cal["wild"]} | {
        i["id"] for i in items
        if i.get("in_the_wild") and i.get("code_available")}
    auth_cwe = {"CWE-287", "CWE-288", "CWE-290", "CWE-306", "CWE-308",
                "CWE-346", "CWE-639", "CWE-863", "CWE-798"}
    records = []
    for eid in sorted(cohorts):
        i, names = cohorts[eid]
        product = (i.get("product") or {}).get("en", "")
        affected = i.get("affected") or ""
        fixed = i.get("fixed") or ""
        mit = i.get("mitigation") or {}
        cat = i.get("category")
        if cat == "runtime":
            kind = "inventory_check"
            method = (f"Inventory installed {product} versions from package "
                      f"or binary metadata and compare against the affected "
                      f"range ({affected}); no input is sent to the "
                      f"vulnerable component.")
            signal = "Installed version inside the affected range."
        elif cat == "ai" or auth_cwe & set(i.get("cwe") or []):
            kind = "config_check"
            method = (f"Audit {product} configuration and authentication "
                      f"settings against the affected scope ({affected}); "
                      f"confirm whether the vulnerable surface is enabled "
                      f"and reachable without credentials. No exploit "
                      f"payload is sent.")
            signal = ("Affected version with the vulnerable surface "
                      "enabled and reachable.")
        elif cat == "web":
            kind = "benign_probe"
            method = (f"Request a benign, self-chosen marker resource from "
                      f"{product} and read back only whether the marker "
                      f"round-trips; compare the served version against "
                      f"the affected range ({affected}). The probe carries "
                      f"no exploit payload and changes no state.")
            signal = ("Marker round-trip plus a version inside the "
                      "affected range.")
        else:
            kind = "version_fingerprint"
            method = (f"Read the {product} version from its management "
                      f"interface, banner, or asset inventory and compare "
                      f"against the affected range ({affected}); no "
                      f"vulnerable input path is exercised.")
            signal = "Reported version inside the affected range."
        workaround = mit.get("workaround") or ""
        detection = mit.get("detection") or ""
        tf_source = "catalog_mitigation"
        if cat == "ai" and not workaround:
            workaround = (f"Until patched, keep the {product} AI surface "
                          "off untrusted networks: bind to loopback or a "
                          "management-plane allowlist, require "
                          "authentication on every tool/API endpoint, and "
                          "disable unused tools, plugins, and MCP servers. "
                          "Generic interim control, not a vendor rule; "
                          "the vendor advisory governs.")
            tf_source = "generic_ai_interim_control"
        if cat == "ai" and not detection:
            detection = (f"Alert on unauthenticated or unexpected-source "
                         f"requests to {product} tool/API endpoints, new "
                         "tool or MCP server registrations, and agent "
                         "actions outside the approved tool list.")
            if tf_source == "catalog_mitigation":
                tf_source = "generic_ai_interim_control"
        gaps = []
        if not fixed:
            gaps.append("no_fixed_version_recorded")
        if not workaround:
            gaps.append("workaround_missing")
        if not detection:
            gaps.append("detection_missing")
        if not i.get("ranges"):
            gaps.append("ranges_missing")
        consistency = _static_consistency(i, fixed, mit)
        is_head = eid in head_ids
        records.append({
            "entry_id": eid, "cohorts": names, "product": product,
            "category": cat,
            "ai_subcategory": _ai_subcategory(i) if cat == "ai" else None, "fix_status": i.get("fix_status"),
            "kev": bool(i.get("kev")),
            "in_the_wild": bool(i.get("in_the_wild")),
            "code_available": bool(i.get("code_available")),
            "head_cohort": is_head,
            "verification_level": (
                "static_consistent"
                if is_head and consistency["status"] == "consistent"
                else "static_with_gaps" if is_head
                else "catalog_restatement"),
            "static_consistency": consistency if is_head else None,
            "benign_poc": {
                "kind": kind, "method": method,
                "expected_signal": signal,
                "safety_boundary": ("Presence, version, and configuration "
                                    "determination only; no weaponized "
                                    "exploitation, no collected PoC code, "
                                    "no state change on the target."),
                "executed": False, "status": "inconclusive",
                "basis": (["affected", "category", "cwe"]
                          + (["ranges"] if i.get("ranges") else [])),
                **({"script": _benign_script(
                    kind, product, i.get("ranges") or [], fixed)}
                   if is_head else {})},
            "temporary_fix": {
                "workaround": workaround,
                "detection": detection,
                "source": tf_source,
                **({"config_snippet": _temp_fix_snippet(product)}
                   if is_head else {})},
            "patch_guidance": {
                "fixed": fixed,
                "patch": mit.get("patch") or "",
                "upgrade_path": (
                    f"Upgrade {product} to the fixed release: {fixed}"
                    if fixed else
                    "No fixed version recorded; follow the patch field "
                    "and vendor advisory, and treat the workaround as "
                    "the interim control."),
                "isolation_if_unable": (
                    "Until patched, remove the affected surface from "
                    "untrusted-network reachability (management-plane "
                    "allowlist, authentication gateway, or disable the "
                    "feature named in the workaround) and monitor with "
                    "the detection guidance."),
                "source": "catalog_fixed_and_mitigation"},
            "gaps": gaps, "status": "experimental"})
    from collections import Counter
    kinds = Counter(r["benign_poc"]["kind"] for r in records)
    head = [r for r in records if r["head_cohort"]]
    head_verdicts = Counter(
        r["static_consistency"]["status"] for r in head)
    head_issues = Counter(
        issue for r in head
        for issue in r["static_consistency"]["issues"])
    gap_counts = Counter(g for r in records for g in r["gaps"])
    counts = {
        "unique_entries": len(records),
        "kev": sum(1 for i in items if i.get("kev")),
        "in_the_wild": sum(1 for i in items if i.get("in_the_wild")),
        "p1": sum(1 for i in items if i.get("priority") == "P1"),
        "ai": sum(1 for i in items if i.get("category") == "ai"),
        "ai_subcategories": dict(sorted(Counter(
            r["ai_subcategory"] for r in records
            if r["category"] == "ai").items())),
        "head_with_script": sum(
            1 for r in head if r["benign_poc"].get("script")),
        "head_cohort": len(head),
        "p0_kev_caliber": len(cal["kev"]),
        "p0_wild_caliber": len(cal["wild"]),
        "wild_with_code": sum(
            1 for i in items
            if i.get("in_the_wild") and i.get("code_available")),
        "benign_poc_kinds": dict(sorted(kinds.items())),
        "with_workaround": sum(
            1 for r in records if r["temporary_fix"]["workaround"]),
        "with_detection": sum(
            1 for r in records if r["temporary_fix"]["detection"]),
        "with_fixed_version": sum(
            1 for r in records if r["patch_guidance"]["fixed"]),
        "gaps": dict(sorted(gap_counts.items())),
        "head_static_consistency": dict(sorted(head_verdicts.items())),
        "head_static_issues": dict(sorted(head_issues.items())),
        "executed": 0}
    return {"schema_version": doc["schema_version"],
            "generated": doc["generated"], "slice": "remediation",
            "status": "experimental",
            "data_revision": "remediation-r4-2026-12-25",
            "note": ("Experimental benign-check, temporary-fix, and "
                     "patch-guidance slice for all KEV, in-the-wild, "
                     "P1, and AI-category entries plus the head "
                     "cohorts; AI records carry an ai_subcategory and, "
                     "where curated mitigation is absent, a generic "
                     "AI interim control marked as such; head "
                     "records carry a benign-check script template "
                     "and an interim-control snippet "
                     "(filename kept from the pilot for URL "
                     "stability). Benign checks are presence/version/"
                     "configuration determinations only, were not "
                     "executed for this slice, and stay inconclusive; "
                     "head static_consistency is agreement of catalog "
                     "fields only, not execution evidence; not a "
                     "basis for automatic determination."),
            "counts": counts, "entries": len(records),
            "items": records}


# Backwards-compatible alias (pilot-era name).
_remediation_pilot = _remediation



def build_slice_docs(doc, old_slim=None, old_updates=None, evidence=None):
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
    cal=p0_calibers(items); p0=cal["kev"]
    out["p0.json"]={**_doc(doc,"p0",p0),"note":"P0 view (KEV caliber): kev && code_available && fix_status != patched (fix_status derived from fixed text; see dataset SCHEMA.md). Wild caliber and the set difference are in kev-not-wild.json and the recon report."}
    out["kev-not-wild.json"]={**_doc(doc,"kev-not-wild",cal["kev_only"]),
        "note":"Priority hunt queue: P0 KEV caliber (kev && code_available && fix_status != patched) minus confirmed in-the-wild. Hunt these first for reproduction and wild-status verification: CISA says exploited, code is collected, no patch is recorded, and no in-the-wild report is curated yet. Counts are set differences; the wild caliber is not a subset of the KEV caliber.",
        "definitions":{"kev_caliber":"kev && code_available && fix_status != patched","wild_caliber":"in_the_wild && code_available && fix_status != patched","kev_not_wild":"kev_caliber minus wild_caliber (set difference)"},
        "counts":{"kev_caliber":len(cal["kev"]),"wild_caliber":len(cal["wild"]),"intersection":len(cal["intersection"]),"kev_only":len(cal["kev_only"]),"wild_only":len(cal["wild_only"])},
        "kev_caliber_ids":[i["id"] for i in cal["kev"]],
        "wild_caliber_ids":[i["id"] for i in cal["wild"]],
        "intersection_ids":[i["id"] for i in cal["intersection"]],
        "wild_only_ids":[i["id"] for i in cal["wild_only"]]}
    out["updates.json"]=_updates(doc,old_slim,old_updates)
    out["osv.json"]=_osv(doc)
    out["feed.atom"]=_atom(doc,items,"cofflab latest entries")
    for cat in CATEGORIES:
        out[f"feed-{cat}.atom"]=_atom(doc,[i for i in items if i["category"]==cat],f"cofflab {cat} entries")
    stats["p0"]=len(p0)
    stats["p0_calibers"]={"kev":len(cal["kev"]),"wild":len(cal["wild"]),"intersection":len(cal["intersection"]),"kev_only":len(cal["kev_only"]),"wild_only":len(cal["wild_only"])}
    _purl_n=sum(1 for i in items if i.get("purl"))
    stats["purl"]={"entries_with_purl":_purl_n,"entries":len(items),"coverage_pct":round(100*_purl_n/len(items),2) if items else 0}
    stats["priority"]={p:sum(1 for i in items if i.get("priority")==p) for p in ("P0","P1","P2","P3")}
    stats["fix_status"]={p:sum(1 for i in items if i.get("fix_status")==p) for p in ("patched","unpatched","wontfix","unknown")}
    # Partial denominator split: malicious-package records are not
    # vulnerability reproductions; report repro by kind so consumers
    # do not read the blended Partial count as verification depth.
    stats["repro_by_kind"]={
        kind:{r:sum(1 for i in items if bool(i.get("malware"))==(kind=="malware") and i["repro"]==r)
              for r in ("Full","Partial","No target","Pending")}
        for kind in ("malware","vulnerability")}
    _rng=sum(1 for i in items if i.get("ranges"))
    stats["ranges"]={"entries_with_ranges":_rng,"entries":len(items),
                     "coverage_pct":round(100*_rng/len(items),2) if items else 0}
    stats["evidence_high_value"]=_evidence_high_value(doc,items)["counts"]
    stats["remediation"]=_remediation(doc,items)["counts"]
    stats["remediation_pilot"]=stats["remediation"]  # pilot-era alias
    out["stats.json"] = stats
    for name, label, value, color in (
            ("badge-entries.json", "entries", stats["entries"], "blue"),
            ("badge-kev.json", "CISA KEV", stats["kev"], "red"),
            ("badge-wild.json", "in the wild",
             stats["in_the_wild"], "orange")):
        out[name] = {"schemaVersion": 1, "label": label,
                     "message": str(value), "color": color}
    if evidence is not None:
        out["evidence-v0.json"] = evidence
    out["evidence-high-value.json"]=_evidence_high_value(doc,items)
    out["remediation-pilot.json"]=_remediation(doc,items)
    manifest = {
        "schema_version": doc["schema_version"],
        "generated": doc["generated"],
        "kev_catalog_version": doc["kev_catalog_version"],
        "base_url": PAGES_BASE,
        "slices": {},
    }
    for name, payload in out.items():
        text = _render(payload)
        entry = {
            "url": PAGES_BASE + name,
            "entries": (len(payload["entries"])
                        if name == "evidence-v0.json"
                        else payload.get("entries") if isinstance(payload, dict)
                        else None),
            "bytes": len(text.encode("utf-8")),
        }
        if name in ("evidence-v0.json","evidence-high-value.json","remediation-pilot.json"):
            entry["status"] = "experimental"
            entry["data_revision"] = payload.get("data_revision")
            entry["note"] = ("Experimental pilot slice; not a basis for "
                             "automatic determination.")
        manifest["slices"][name] = entry
    out["index.json"] = manifest
    return out


def _render(payload):
    if isinstance(payload,str): return payload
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
    if isinstance(payload,str):
        # ignore generated timestamp line for atom feeds
        norm=lambda t: re.sub(r"<updated>[^<]+</updated>","",t,count=1)
        return norm(old_text)==norm(payload)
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
    def _load(name):
        f=data_dir/name
        try: return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None
        except Exception: return None
    evidence_path = Path(repo) / "evidence" / "v0" / "pilot.json"
    evidence = (json.loads(evidence_path.read_text(encoding="utf-8"))
                if evidence_path.is_file() else None)
    for name, payload in build_slice_docs(
            doc, _load("catalog.slim.json"), _load("updates.json"),
            evidence=evidence).items():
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
