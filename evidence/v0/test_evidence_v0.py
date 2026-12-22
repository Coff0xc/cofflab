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
             outcome="not_observed", observation_conditions_confirmed=False)
    p["records"].append(r)
    assert answer(p, r["entry_id"], "fix_effective")[0] == "inconclusive"

def test_counterexample_no_target_not_unaffected():
    nt = PILOT["groups"]["no_target"][0]
    assert answer(PILOT, nt, "affected")[0] == "insufficient_evidence"

def test_counterexample_exact_build_not_range():
    p = copy.deepcopy(PILOT)
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id="ev-synth-scope", claim_type="affected_scope", outcome="affected")
    r["scope"]["version_selector"] = {"kind": "exact", "build": "1.2.3+build42"}
    p["records"].append(r)
    assert answer(p, r["entry_id"], "affected", scope_kind="range")[0] == "insufficient_evidence"
    assert answer(p, r["entry_id"], "affected", scope_kind="exact")[0] == "affected"

def test_positive_vendor_claim_plus_assessment():
    p = copy.deepcopy(PILOT)
    r = copy.deepcopy(p["records"][0])
    r.update(evidence_id="ev-synth-positive", claim_type="fix_assessment",
             outcome="effective", observation_conditions_confirmed=True)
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
