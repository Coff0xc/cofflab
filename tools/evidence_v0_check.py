#!/usr/bin/env python3
"""Evidence layer v0 pilot: structural + semantic checks and reading-rule queries.

Three gates: structure (shape/enums), semantics (cross-record relations and
scope), consumption (fixed questions must yield fixed conclusions).
"""
import json, sys
from pathlib import Path

OUTCOMES = {
    "affected_scope": {"affected", "not_affected", "inconclusive"},
    "wild_report": {"reported", "not_observed", "inconclusive"},
    "lab_observation": {"observed", "not_observed", "inconclusive"},
    "vendor_fix_claim": {"fix_available", "no_fix_planned", "inconclusive"},
    "fix_assessment": {"effective", "ineffective", "inconclusive", "not_observed"},
}
GAPS = {"target_unavailable", "source_unverifiable", "observation_insufficient", "unknown"}

def check(pilot):
    errors = []
    ids = set()
    for r in pilot["records"]:
        for f in ("evidence_id", "entry_id", "recorded_at", "recorded_by", "claimant",
                  "claim_type", "outcome", "source_ref", "ai_disclosure", "scope"):
            if f not in r:
                errors.append(f"{r.get('evidence_id')}: missing {f}")
        if r["evidence_id"] in ids:
            errors.append(f"duplicate {r['evidence_id']}")
        ids.add(r["evidence_id"])
        if r["outcome"] not in OUTCOMES.get(r["claim_type"], set()):
            errors.append(f"{r['evidence_id']}: bad outcome {r['outcome']} for {r['claim_type']}")
        if r["scope"]["version_selector"]["kind"] not in ("exact", "range", "unknown"):
            errors.append(f"{r['evidence_id']}: bad version selector")
        if r["source_ref"].get("pinned") and not r["source_ref"].get("pin"):
            errors.append(f"{r['evidence_id']}: pinned without pin")
    for r in pilot["records"]:
        for rel in ("supports", "contradicts", "supersedes"):
            for t in r["relations"].get(rel, []):
                if t not in ids:
                    errors.append(f"{r['evidence_id']}: {rel} -> unknown {t}")
    for e in pilot["entries"]:
        bad = set(e.get("gap_labels", [])) - GAPS
        if bad:
            errors.append(f"{e['entry_id']}: bad gap labels {bad}")
    if len(pilot["entries"]) != 24:
        errors.append(f"expected 24 entries, got {len(pilot['entries'])}")
    return errors

def current_records(pilot, entry_id):
    withdrawn = {ev["target"] for ev in pilot.get("events", []) if ev["type"] in ("withdraw", "supersede")}
    return [r for r in pilot["records"] if r["entry_id"] == entry_id and r["evidence_id"] not in withdrawn]

def answer(pilot, entry_id, question, scope_kind=None):
    """Reading rules. Returns (conclusion, reason_code)."""
    recs = current_records(pilot, entry_id)
    entry = next((e for e in pilot["entries"] if e["entry_id"] == entry_id), None)
    if question == "catalog_label":
        return (entry["catalog_labels"] if entry else None, "catalog_label_only")
    if question == "wild_exploitation":
        wild = [r for r in recs if r["claim_type"] == "wild_report" and r["outcome"] == "reported"]
        if wild:
            return ("reported", "wild_report_present")
        return ("insufficient_evidence", "no_wild_report_lab_does_not_imply_wild")
    if question == "fix_effective":
        assess = [r for r in recs if r["claim_type"] == "fix_assessment"]
        if not assess:
            return ("insufficient_evidence", "vendor_claim_without_independent_assessment")
        a = assess[0]
        if a["outcome"] == "not_observed" and a.get("observation_conditions_confirmed") is not True:
            return ("inconclusive", "observation_conditions_unconfirmed")
        return (a["outcome"], "fix_assessment_present")
    if question == "affected":
        aff = [r for r in recs if r["claim_type"] == "affected_scope"]
        if scope_kind == "range" and not any(r["scope"]["version_selector"]["kind"] == "range" for r in aff):
            return ("insufficient_evidence", "exact_build_does_not_cover_range")
        if not aff:
            return ("insufficient_evidence", "no_affected_scope_evidence")
        return (aff[0]["outcome"], "affected_scope_present")
    if question == "execution_separation":
        case = next((c for c in pilot.get("execution_separation", [])
                     if c["entry_id"] == entry_id), None)
        if case is None:
            return ({"catalog_label": entry["catalog_labels"] if entry else None,
                     "execution_record": None, "fixture_status": None},
                    "no_execution_separation_record")
        # Three separate fields; never merged into a "verified" claim.
        return ({"catalog_label": case["catalog_label"],
                 "execution_record": case["execution_record"],
                 "fixture_status": case["fixture_status"]},
                "label_execution_fixture_separate")
    raise ValueError(question)

if __name__ == "__main__":
    pilot = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "evidence/v0/pilot.json").read_text())
    errs = check(pilot)
    print("\n".join(errs) if errs else f"OK {len(pilot['entries'])} entries {len(pilot['records'])} records")
    sys.exit(1 if errs else 0)
