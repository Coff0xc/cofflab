#!/usr/bin/env python3
"""Evidence layer v0 pilot: structural + semantic checks and reading-rule queries.

Three gates: structure (shape/enums), semantics (attribution, cross-record
relations and scope), consumption (fixed questions must yield fixed
conclusions). The JSON slice checker and the read-only MCP server implement
the same reading rules and reason codes; free text never drives a state
transition.

Attribution rules (2026-12-22 repair):
- Only an old catalog label found: keep a ``catalog_restatement`` record.
  It is never a vendor statement, an affected-scope claim, or evidence.
- No experiment record: no ``lab_observation`` record is generated.
  ``not_observed`` without an experiment is an attribution error.
- ``vendor_fix_claim`` requires a vendor statement source; a third-party
  PoC repository, an NVD record, or the catalog itself cannot carry one.
"""
import json, re, sys
from pathlib import Path

OUTCOMES = {
    "affected_scope": {"affected", "not_affected", "inconclusive"},
    "wild_report": {"reported", "not_observed", "inconclusive"},
    "lab_observation": {"observed", "not_observed", "inconclusive"},
    "vendor_fix_claim": {"fix_available", "no_fix_planned", "inconclusive"},
    "fix_assessment": {"effective", "ineffective", "inconclusive", "not_observed"},
    "catalog_restatement": {"restated"},
}
# claim_type -> allowed attribution values
ATTRIBUTIONS = {
    "affected_scope": {"advisory_record", "vendor_statement", "third_party_report"},
    "wild_report": {"advisory_record", "vendor_statement", "third_party_report",
                    "kev_listing"},
    "lab_observation": {"lab_experiment"},
    "vendor_fix_claim": {"vendor_statement"},
    "fix_assessment": {"independent_assessment", "vendor_statement",
                       "third_party_report"},
    "catalog_restatement": {"catalog_restatement"},
}
VENDOR_SOURCE_KINDS = {"vendor_advisory", "vendor_eol_notice"}
GAPS = {"target_unavailable", "source_unverifiable", "observation_insufficient", "unknown"}


def check(pilot):
    errors = []
    ids = set()
    historical = {ev["target"] for ev in pilot.get("events", [])
                  if ev.get("type") in ("withdraw", "supersede")}
    for r in pilot["records"]:
        for f in ("evidence_id", "entry_id", "recorded_at", "recorded_by", "claimant",
                  "claim_type", "outcome", "source_ref", "ai_disclosure", "scope",
                  "attribution"):
            if f == "attribution" and r.get("evidence_id") in historical:
                continue  # retained pre-repair record; see its event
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
        if r["evidence_id"] in historical:
            continue  # superseded/retracted: traceable, not a current claim
        # --- attribution semantics ---
        allowed = ATTRIBUTIONS.get(r["claim_type"])
        if allowed is None:
            errors.append(f"{r['evidence_id']}: unknown claim_type {r['claim_type']}")
        elif r.get("attribution") not in allowed:
            errors.append(
                f"{r['evidence_id']}: {r['claim_type']} attribution "
                f"{r.get('attribution')!r} not in {sorted(allowed)}")
        kind = r["source_ref"].get("source_kind")
        publisher = str(r["source_ref"].get("publisher", ""))
        if r["claim_type"] == "vendor_fix_claim":
            if kind not in VENDOR_SOURCE_KINDS or publisher.endswith("-poc") \
                    or publisher in ("nvd-record", "cofflab-catalog", "fankh-poc"):
                errors.append(
                    f"{r['evidence_id']}: vendor_fix_claim source is not a vendor "
                    f"statement (publisher={publisher!r}, source_kind={kind!r}); "
                    "keep a catalog_restatement instead")
            if "catalog" in str(r["claimant"]).lower():
                errors.append(f"{r['evidence_id']}: vendor_fix_claim claimant is the catalog")
        if r["claim_type"] == "lab_observation" and not r.get("experiment_ref"):
            errors.append(
                f"{r['evidence_id']}: lab_observation without experiment_ref; "
                "no experiment record means no lab record")
        if r["claim_type"] == "catalog_restatement":
            if r.get("attribution") != "catalog_restatement" \
                    or not isinstance(r.get("restated"), dict) \
                    or "field" not in r["restated"]:
                errors.append(
                    f"{r['evidence_id']}: catalog_restatement must carry "
                    "attribution=catalog_restatement and restated.field")
        if r["claim_type"] in ("wild_report", "affected_scope") \
                and "catalog" in str(r["claimant"]).lower() \
                and r.get("attribution") == "catalog_restatement":
            errors.append(
                f"{r['evidence_id']}: {r['claim_type']} cannot rest on a catalog label")
    for r in pilot["records"]:
        for rel in ("supports", "contradicts", "supersedes"):
            for t in r["relations"].get(rel, []):
                if t not in ids:
                    errors.append(f"{r['evidence_id']}: {rel} -> unknown {t}")
    for ev in pilot.get("events", []):
        if ev.get("target") not in ids:
            errors.append(f"event target unknown {ev.get('target')}")
        if not ev.get("reason"):
            errors.append(f"event for {ev.get('target')}: missing reason")
        if ev.get("type") == "supersede" and ev.get("replacement") not in ids:
            errors.append(f"supersede {ev.get('target')}: replacement unknown")
    for e in pilot["entries"]:
        bad = set(e.get("gap_labels", [])) - GAPS
        if bad:
            errors.append(f"{e['entry_id']}: bad gap labels {bad}")
    if len(pilot["entries"]) != 24:
        errors.append(f"expected 24 entries, got {len(pilot['entries'])}")
    return errors


def current_records(pilot, entry_id):
    withdrawn = {ev["target"] for ev in pilot.get("events", [])
                 if ev["type"] in ("withdraw", "supersede")}
    return [r for r in pilot["records"]
            if r["entry_id"] == entry_id and r["evidence_id"] not in withdrawn]


# --- version scope matching -------------------------------------------------
def _vkey(v):
    """Comparable key for a dotted version/build string.

    Numeric components compare numerically; a trailing +build or -suffix
    is kept as a tie-breaker so exact builds stay distinct.
    """
    s = str(v).strip()
    core, _, suffix = s.partition("+")
    parts = []
    for piece in re.split(r"[.\-_]", core):
        parts.append((0, int(piece), "") if piece.isdigit() else (1, 0, piece))
    return (tuple(parts), suffix)


def _range_bounds(sel):
    """(low, low_inclusive, high, high_inclusive); None = unbounded."""
    low = sel.get("introduced", sel.get("min"))
    high = sel.get("fixed", sel.get("max", sel.get("before")))
    low_inc = sel.get("min_inclusive", True)
    # `fixed`/`before` are exclusive by definition; explicit max defaults
    # to inclusive unless max_inclusive says otherwise.
    if "fixed" in sel or "before" in sel:
        high_inc = False
    else:
        high_inc = sel.get("max_inclusive", True)
    return low, low_inc, high, high_inc


def _in_range(version, sel):
    low, low_inc, high, high_inc = _range_bounds(sel)
    v = _vkey(version)
    if low is not None:
        if v < _vkey(low) or (v == _vkey(low) and not low_inc):
            return False
    if high is not None:
        if v > _vkey(high) or (v == _vkey(high) and not high_inc):
            return False
    return True


def _range_covers(record_sel, query_range):
    """True only when the record range covers the whole asked range."""
    if record_sel.get("kind") != "range":
        return False
    rl, rl_inc, rh, rh_inc = _range_bounds(record_sel)
    ql, ql_inc, qh, qh_inc = _range_bounds(query_range)
    if rl is not None:
        if ql is None or _vkey(rl) > _vkey(ql):
            return False
        if _vkey(rl) == _vkey(ql) and ql_inc and not rl_inc:
            return False
    if rh is not None:
        if qh is None or _vkey(rh) < _vkey(qh):
            return False
        if _vkey(rh) == _vkey(qh) and qh_inc and not rh_inc:
            return False
    return True


def _matches(record, version=None, range_query=None):
    if version is None and range_query is None:
        return True
    sel = record["scope"]["version_selector"]
    if version is not None:
        if sel["kind"] == "exact":
            return _vkey(sel.get("build")) == _vkey(version)
        if sel["kind"] == "range":
            return _in_range(version, sel)
        return False  # unknown scope never matches a named build
    if range_query is not None:
        return _range_covers(sel, range_query)
    return True


def _adjudicate(records, decisive):
    """Order-invariant conflict adjudication over matching records."""
    outcomes = {r["outcome"] for r in records if r["outcome"] in decisive}
    if len(outcomes) > 1:
        return ("disputed", "conflicting_evidence_same_scope")
    if outcomes:
        return (next(iter(outcomes)), None)
    return (None, None)


def answer(pilot, entry_id, question, scope_kind=None, version=None,
           range_query=None):
    """Reading rules. Returns (conclusion, reason_code).

    A named build or range is checked against each record's actual scope;
    the first record never wins by position. Same-scope conflicts are
    ``disputed`` regardless of record order. Catalog restatements are
    labels, never evidence.
    """
    recs = current_records(pilot, entry_id)
    entry = next((e for e in pilot["entries"] if e["entry_id"] == entry_id), None)
    if question == "catalog_label":
        return (entry["catalog_labels"] if entry else None, "catalog_label_only")
    if question == "wild_exploitation":
        wild = [r for r in recs if r["claim_type"] == "wild_report"]
        matched = [r for r in wild if _matches(r, version, range_query)]
        if version is not None or range_query is not None:
            if not matched:
                return ("insufficient_evidence", "no_wild_report_for_requested_version")
        outcome, reason = _adjudicate(matched, {"reported", "not_observed"})
        if outcome == "disputed":
            return (outcome, reason)
        if outcome == "reported":
            return ("reported", "wild_report_present")
        return ("insufficient_evidence", "no_wild_report_lab_does_not_imply_wild")
    if question == "fix_effective":
        assess = [r for r in recs if r["claim_type"] == "fix_assessment"]
        if not assess:
            return ("insufficient_evidence",
                    "vendor_claim_without_independent_assessment")
        matched = [r for r in assess if _matches(r, version, range_query)]
        if (version is not None or range_query is not None) and not matched:
            return ("insufficient_evidence", "no_assessment_for_requested_version")
        vendor_claimants = {r["claimant"] for r in recs
                            if r["claim_type"] == "vendor_fix_claim"}
        independent = [r for r in matched
                       if r.get("independent") is True
                       and r.get("attribution") == "independent_assessment"
                       and r["claimant"] not in vendor_claimants
                       and r["claimant"] != r.get("recorded_by")]
        if not independent:
            return ("insufficient_evidence", "assessment_not_independent")
        outcome, reason = _adjudicate(independent, {"effective", "ineffective"})
        if outcome is None:
            rest = {r["outcome"] for r in independent}
            outcome = ("not_observed" if "not_observed" in rest else
                       "inconclusive" if "inconclusive" in rest else None)
        if outcome == "disputed":
            return (outcome, reason)
        if outcome == "not_observed" and not all(
                r.get("observation_conditions_confirmed") is True
                for r in independent if r["outcome"] == "not_observed"):
            return ("inconclusive", "observation_conditions_unconfirmed")
        if outcome is None:
            return ("insufficient_evidence",
                    "vendor_claim_without_independent_assessment")
        return (outcome, "fix_assessment_present")
    if question == "affected":
        aff = [r for r in recs if r["claim_type"] == "affected_scope"]
        if scope_kind == "range" and range_query is None:
            # Legacy scope_kind="range" without bounds: an exact build or
            # unknown scope cannot answer for a whole range.
            matched = [r for r in aff
                       if r["scope"]["version_selector"]["kind"] == "range"]
            if not matched:
                return ("insufficient_evidence", "exact_build_does_not_cover_range")
        elif scope_kind == "exact" and version is None:
            matched = aff
        else:
            matched = [r for r in aff if _matches(r, version, range_query)]
            if range_query is not None and not matched:
                if aff:
                    return ("insufficient_evidence", "range_not_fully_covered")
                return ("insufficient_evidence", "no_affected_scope_evidence")
            if version is not None and not matched:
                return ("insufficient_evidence",
                        "no_affected_evidence_for_requested_version")
        if not matched:
            return ("insufficient_evidence", "no_affected_scope_evidence")
        outcome, reason = _adjudicate(matched, {"affected", "not_affected"})
        if outcome == "disputed":
            return (outcome, reason)
        if outcome is None:
            return ("inconclusive", "affected_scope_inconclusive")
        return (outcome, "affected_scope_present")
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
    pilot = json.loads(Path(sys.argv[1] if len(sys.argv) > 1
                            else "evidence/v0/pilot.json").read_text())
    errs = check(pilot)
    dead = {ev["target"] for ev in pilot.get("events", [])}
    current = sum(1 for r in pilot["records"] if r["evidence_id"] not in dead)
    print("\n".join(errs) if errs else
          f"OK {len(pilot['entries'])} entries {current} current records "
          f"{len(pilot['records']) - current} historical")
    sys.exit(1 if errs else 0)
