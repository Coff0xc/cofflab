import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from evidence_v0_check import check, answer

PILOT = json.loads((Path(__file__).parent / "pilot.json").read_text())

def test_structure_and_semantics():
    assert check(PILOT) == []

def test_counterexample_lab_full_not_wild():
    full = PILOT["groups"]["full"][0]
    assert answer(PILOT, full, "wild_exploitation")[0] in ("insufficient_evidence", "reported")
    # strip any wild report: lab Full alone must not support wild claim
    p = copy.deepcopy(PILOT)
    p["records"] = [r for r in p["records"] if r["claim_type"] != "wild_report"]
    assert answer(p, full, "wild_exploitation") == (
        "insufficient_evidence", "no_wild_report_lab_does_not_imply_wild")

def test_counterexample_unconfirmed_observation_inconclusive():
    p = copy.deepcopy(PILOT)
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id="ev-synth-assess", claim_type="fix_assessment",
             outcome="not_observed", observation_conditions_confirmed=False,
             attribution="independent_assessment", independent=True,
             claimant="independent-lab")
    p["records"].append(r)
    assert answer(p, r["entry_id"], "fix_effective")[0] == "inconclusive"

def test_counterexample_no_target_not_unaffected():
    nt = PILOT["groups"]["no_target"][0]
    assert answer(PILOT, nt, "affected")[0] == "insufficient_evidence"

def test_counterexample_exact_build_not_range():
    p = copy.deepcopy(PILOT)
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id="ev-synth-scope", claim_type="affected_scope", outcome="affected",
             attribution="advisory_record", claimant="advisory")
    r["scope"]["version_selector"] = {"kind": "exact", "build": "1.2.3+build42"}
    p["records"].append(r)
    assert answer(p, r["entry_id"], "affected", scope_kind="range")[0] == "insufficient_evidence"
    assert answer(p, r["entry_id"], "affected", scope_kind="exact")[0] == "affected"

def test_positive_vendor_claim_plus_assessment():
    p = copy.deepcopy(PILOT)
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id="ev-synth-positive", claim_type="fix_assessment",
             outcome="effective", observation_conditions_confirmed=True,
             attribution="independent_assessment", independent=True,
             claimant="independent-lab")
    p["records"].append(r)
    assert answer(p, r["entry_id"], "fix_effective")[0] == "effective"

def test_withdrawal_and_correction_regression():
    p = copy.deepcopy(PILOT)
    target = next(r for r in p["records"] if r["claim_type"] == "vendor_fix_claim")
    assert answer(p, target["entry_id"], "fix_effective")[0] == "insufficient_evidence"
    p["events"].append({"type": "withdraw", "target": target["evidence_id"],
                        "actor": "reviewer-b", "at": "2026-12-22T00:00:00Z",
                        "reason": "synthetic regression", "citation": "test"})
    # history traceable, current conclusion unchanged and not derived from withdrawn record
    assert any(r["evidence_id"] == target["evidence_id"] for r in p["records"])
    assert answer(p, target["entry_id"], "fix_effective")[0] == "insufficient_evidence"

def test_execution_separation_not_merged_verified():
    # Historical Full + review_executed=false + unexecuted fixture must
    # come back as three separate fields, never one "verified" claim.
    for case in PILOT["execution_separation"]:
        out, reason = answer(PILOT, case["entry_id"], "execution_separation")
        assert reason == "label_execution_fixture_separate"
        assert out["catalog_label"]["repro"] == "Full"
        assert out["execution_record"]["review_executed"] is False
        assert out["fixture_status"]["status"] == "inconclusive"
        assert out["fixture_status"]["executed"] is False
        assert "verified" not in out

def _synth(p, eid, claim, outcome, selector=None, **kw):
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id=eid, claim_type=claim, outcome=outcome)
    r.pop("experiment_ref", None); r.pop("restated", None)
    if selector is not None:
        r["scope"] = dict(r["scope"], version_selector=selector)
    r.update(kw)
    p["records"].append(r)
    return r

def _assessment(p, eid="ev-synth-assess2", outcome="effective", build="2.0.0", **kw):
    base = dict(attribution="independent_assessment", independent=True,
                claimant="independent-lab", observation_conditions_confirmed=True)
    base.update(kw)
    return _synth(p, eid, "fix_assessment", outcome,
                  {"kind": "exact", "build": build}, **base)

def test_attribution_semantics_negative():
    # Third-party PoC publisher cannot carry a vendor fix claim.
    p = copy.deepcopy(PILOT)
    dead = {ev["target"] for ev in p["events"]}
    r = next(x for x in p["records"] if x["claim_type"] == "catalog_restatement"
             and x["evidence_id"] not in dead)
    r.update(claim_type="vendor_fix_claim", outcome="fix_available",
             attribution="vendor_statement")
    r["source_ref"] = dict(r["source_ref"], publisher="someone-poc",
                           source_kind="third_party_poc")
    assert any("vendor_fix_claim" in e for e in check(p)), check(p)
    # No experiment record -> no lab observation.
    p = copy.deepcopy(PILOT)
    r = next(x for x in p["records"] if x["claim_type"] == "lab_observation")
    r.pop("experiment_ref", None)
    assert any("experiment_ref" in e for e in check(p)), check(p)
    # Catalog restatement cannot masquerade with a vendor claimant.
    p = copy.deepcopy(PILOT)
    dead = {ev["target"] for ev in p["events"]}
    r = next(x for x in p["records"] if x["claim_type"] == "catalog_restatement"
             and x["evidence_id"] not in dead)
    r["attribution"] = "vendor_statement"
    assert any("catalog_restatement" in e for e in check(p)), check(p)

def test_pilot_attribution_invariants():
    withdrawn = {ev["target"] for ev in PILOT["events"]}
    by = {}
    for r in PILOT["records"]:
        if r["evidence_id"] in withdrawn:
            continue
        by.setdefault(r["entry_id"], []).append(r)
    # GeoServer / Grafana: vendor originals located 2026-12-22, so the
    # current vendor claim must rest on a vendor source, never the PoC repo.
    for eid in ("CVE-2024-36401", "CVE-2026-100105"):
        claims = [r for r in by[eid] if r["claim_type"] == "vendor_fix_claim"]
        assert claims and all(
            r["source_ref"]["source_kind"] == "vendor_advisory"
            and not r["source_ref"]["publisher"].endswith("-poc")
            for r in claims)
    # DirectX No target: no experiment, so no lab record at all.
    assert not [r for r in by["CVE-2009-1537"]
                if r["claim_type"] == "lab_observation"]
    for r in PILOT["records"]:
        if r["evidence_id"] in withdrawn:
            continue
        assert r.get("attribution"), r["evidence_id"]
        if r["claim_type"] == "lab_observation":
            assert r.get("experiment_ref"), r["evidence_id"]
        if r["claim_type"] == "vendor_fix_claim":
            assert r["attribution"] == "vendor_statement"
            assert r["source_ref"].get("source_kind") in (
                "vendor_advisory", "vendor_eol_notice")

def test_query_wrong_build_insufficient():
    p = copy.deepcopy(PILOT)
    r = _assessment(p, build="2.0.0")
    assert answer(p, r["entry_id"], "fix_effective", version="2.0.0")[0] == "effective"
    out, reason = answer(p, r["entry_id"], "fix_effective", version="2.0.1")
    assert out == "insufficient_evidence", (out, reason)
    assert reason == "no_assessment_for_requested_version"

def test_query_partial_range_does_not_cover_asked_range():
    p = copy.deepcopy(PILOT)
    r = _synth(p, "ev-synth-range", "affected_scope", "affected",
               {"kind": "range", "introduced": "1.0.0", "fixed": "1.5.0"},
               attribution="advisory_record", claimant="advisory")
    # Evidence for part of the asked range is not evidence for the whole.
    out, reason = answer(p, r["entry_id"], "affected",
                         range_query={"introduced": "1.0.0", "fixed": "2.0.0"})
    assert out == "insufficient_evidence", (out, reason)
    assert reason == "range_not_fully_covered"
    # Fully covered sub-range and a build inside the range do answer.
    assert answer(p, r["entry_id"], "affected",
                  range_query={"introduced": "1.1.0", "fixed": "1.5.0"})[0] == "affected"
    assert answer(p, r["entry_id"], "affected", version="1.4.9")[0] == "affected"
    assert answer(p, r["entry_id"], "affected", version="1.5.0")[0] == "insufficient_evidence"

def test_query_conflict_disputed_order_invariant():
    for order in (0, 1):
        p = copy.deepcopy(PILOT)
        recs = [
            _synth(p, "ev-synth-aff-a", "affected_scope", "affected",
                   {"kind": "exact", "build": "3.0.0"},
                   attribution="advisory_record", claimant="advisory-a"),
            _synth(p, "ev-synth-aff-b", "affected_scope", "not_affected",
                   {"kind": "exact", "build": "3.0.0"},
                   attribution="advisory_record", claimant="advisory-b"),
        ]
        if order:
            p["records"].reverse()
        out, reason = answer(p, recs[0]["entry_id"], "affected", version="3.0.0")
        assert (out, reason) == ("disputed", "conflicting_evidence_same_scope"), (order, out, reason)

def test_query_independence_required():
    p = copy.deepcopy(PILOT)
    r = _assessment(p, independent=False, claimant="vendor-itself")
    out, reason = answer(p, r["entry_id"], "fix_effective", version="2.0.0")
    assert out == "insufficient_evidence"
    assert reason == "assessment_not_independent"

def test_withdrawal_after_valid_conclusion():
    p = copy.deepcopy(PILOT)
    r = _assessment(p)
    assert answer(p, r["entry_id"], "fix_effective", version="2.0.0")[0] == "effective"
    p["events"].append({"type": "withdraw", "target": r["evidence_id"],
                        "actor": "reviewer-b", "at": "2026-12-22T00:00:00Z",
                        "reason": "synthetic regression", "citation": "test"})
    out, _ = answer(p, r["entry_id"], "fix_effective", version="2.0.0")
    assert out == "insufficient_evidence"
    # History stays queryable: record and event both remain.
    assert any(x["evidence_id"] == r["evidence_id"] for x in p["records"])
    assert any(ev["target"] == r["evidence_id"] for ev in p["events"])


def test_corrected_records_keep_old_id_traceable():
    # Same ID never points at a different claim: corrected records are
    # retained under their old ID with a supersede/withdraw event naming
    # the reason and, for supersede, the replacement record.
    ids = {r["evidence_id"] for r in PILOT["records"]}
    assert PILOT["data_revision"]
    assert PILOT["catalog_snapshot"]["id"]
    for ev in PILOT["events"]:
        assert ev["target"] in ids and ev["reason"]
        if ev["type"] == "supersede":
            assert ev["replacement"] in ids
            assert ev["replacement"] != ev["target"]
    # GeoServer old vendor claim is historical; current record restates.
    old = next(r for r in PILOT["records"]
               if r["evidence_id"] == "ev-v0-cve-2024-36401-vendor_fix_claim")
    assert old["claim_type"] == "vendor_fix_claim"
    assert any(ev["target"] == old["evidence_id"] and ev["type"] == "supersede"
               for ev in PILOT["events"])


def test_gap_fill_vendor_and_assessment_scope():
    # Independent assessment answers only for the build it covered.
    assert answer(PILOT, "CVE-2024-36401", "fix_effective",
                  version="2.25.2")[0] == "effective"
    assert answer(PILOT, "CVE-2024-36401", "fix_effective",
                  version="2.23.6")[0] == "effective"
    out, reason = answer(PILOT, "CVE-2024-36401", "fix_effective",
                         version="2.24.4")
    assert (out, reason) == ("insufficient_evidence",
                             "no_assessment_for_requested_version")
    assert answer(PILOT, "CVE-2026-100105", "fix_effective",
                  version="13.2.5")[0] == "effective"
    assert answer(PILOT, "CVE-2026-100105", "fix_effective",
                  version="12.4.14")[0] == "insufficient_evidence"
    # Bulletin-level / code-level / weak evidence stays inconclusive,
    # never upgraded to effective for a single CVE or build.
    for eid in ("CVE-2017-0143", "CVE-2017-0148", "CVE-2012-20007",
                "CVE-2014-3120", "CVE-2009-3459"):
        assert answer(PILOT, eid, "fix_effective")[0] == "inconclusive", eid
    # Remaining restatements are exactly the documented gaps.
    dead = {ev["target"] for ev in PILOT["events"]}
    rest = {r["evidence_id"] for r in PILOT["records"]
            if r["claim_type"] == "catalog_restatement"
            and r["evidence_id"] not in dead}
    assert rest == {g["evidence_id"] for g in
                    PILOT["gap_fill_audit"]["remaining_catalog_restatements"]}
