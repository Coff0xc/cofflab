"""Regression: remediation slice cohort + static consistency gates.

Synthetic entries only; nothing here enters the catalog.
Run: python3 tools/test_remediation_slice.py  (or pytest)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_slices import _remediation, _static_consistency


def _entry(eid, **kw):
    base = {
        "id": eid, "product": {"en": "Synth Widget"},
        "category": "web", "affected": "Synth Widget < 1.2.3",
        "fixed": "1.2.3", "fix_status": "patched",
        "kev": False, "in_the_wild": False, "code_available": False,
        "cwe": ["CWE-79"],
        "ranges": [{"type": "ECOSYSTEM", "events": [
            {"introduced": "0"}, {"fixed": "1.2.3"}]}],
        "mitigation": {"patch": "Upgrade to 1.2.3.",
                       "workaround": "Disable the feature.",
                       "detection": "Watch for marker requests."},
    }
    base.update(kw)
    return base


def _doc(items):
    return {"schema_version": "1.5", "generated": "2026-12-24T00:00:00Z",
            "items": items}


def test_kev_full_plus_head_union():
    items = [
        _entry("CVE-SYNTH-KEV", kev=True),
        _entry("CVE-SYNTH-HEAD", in_the_wild=True, code_available=True),
        _entry("CVE-SYNTH-WILD", in_the_wild=True),
        _entry("CVE-SYNTH-P1", priority="P1"),
        _entry("CVE-SYNTH-OUT", priority="P3"),
    ]
    out = _remediation(_doc(items), items)
    ids = {r["entry_id"] for r in out["items"]}
    assert ids == {"CVE-SYNTH-KEV", "CVE-SYNTH-HEAD",
                   "CVE-SYNTH-WILD", "CVE-SYNTH-P1"}
    assert out["counts"]["in_the_wild"] == 2
    assert out["counts"]["p1"] == 1
    assert out["counts"]["kev"] == 1
    assert out["counts"]["head_cohort"] == 1
    assert out["counts"]["executed"] == 0
    assert all(r["benign_poc"]["executed"] is False
               and r["benign_poc"]["status"] == "inconclusive"
               for r in out["items"])


def test_consistent_head_upgraded_level_only():
    items = [_entry("CVE-SYNTH-HEAD", in_the_wild=True,
                    code_available=True)]
    rec = _remediation(_doc(items), items)["items"][0]
    assert rec["static_consistency"]["status"] == "consistent"
    assert rec["verification_level"] == "static_consistent"
    # Static consistency never claims execution.
    assert rec["benign_poc"]["executed"] is False
    assert rec["benign_poc"]["status"] == "inconclusive"


def test_range_fixed_mismatch_is_inconsistent():
    item = _entry("CVE-SYNTH-BAD", fixed="9.9.9")
    verdict = _static_consistency(item, item["fixed"],
                                  item["mitigation"])
    assert verdict["status"] == "inconsistent"
    assert "range_fixed_not_in_fixed_field" in verdict["issues"]


def test_gaps_explicit_not_filled():
    item = _entry("CVE-SYNTH-GAP", kev=True, fixed="",
                  fix_status="unknown", ranges=[],
                  mitigation={"patch": "", "workaround": "",
                              "detection": ""})
    rec = _remediation(_doc([item]), [item])["items"][0]
    assert "no_fixed_version_recorded" in rec["gaps"]
    assert "ranges_missing" in rec["gaps"]
    assert "workaround_missing" in rec["gaps"]
    assert rec["temporary_fix"]["workaround"] == ""


def test_head_script_and_snippet_unexecuted():
    items = [_entry("CVE-SYNTH-HEAD", in_the_wild=True,
                    code_available=True),
             _entry("CVE-SYNTH-KEV", kev=True)]
    out = _remediation(_doc(items), items)
    head = [r for r in out["items"] if r["head_cohort"]][0]
    script = head["benign_poc"]["script"]
    assert script["executed"] is False
    assert script["status"] == "inconclusive"
    assert "not executed" in script["code"]
    assert head["temporary_fix"]["config_snippet"]["snippet"]
    assert out["counts"]["head_with_script"] == 1
    non_head = [r for r in out["items"] if not r["head_cohort"]][0]
    assert "script" not in non_head["benign_poc"]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
    print("remediation slice tests ok")


def test_ai_cohort_full_coverage():
    items = [
        _entry("CVE-SYNTH-AI-MCP", category="ai", priority="P3",
               product={"en": "Synth MCP Server"}, mitigation={}),
        _entry("CVE-SYNTH-AI-GW", category="ai", priority="P2",
               product={"en": "LiteLLM Gateway"}),
        _entry("CVE-SYNTH-OUT2", priority="P3"),
    ]
    out = _remediation(_doc(items), items)
    ids = {r["entry_id"] for r in out["items"]}
    assert ids == {"CVE-SYNTH-AI-MCP", "CVE-SYNTH-AI-GW"}, ids
    mcp = next(r for r in out["items"] if r["entry_id"].endswith("MCP"))
    assert mcp["ai_subcategory"] == "mcp"
    assert mcp["temporary_fix"]["workaround"]
    assert mcp["temporary_fix"]["detection"]
    assert mcp["temporary_fix"]["source"] == "generic_ai_interim_control"
    assert "workaround_missing" not in mcp["gaps"]
    assert out["counts"]["ai"] == 2
    assert out["counts"]["ai_subcategories"]["mcp"] == 1


if __name__ == "__main__":
    test_ai_cohort_full_coverage()
    print("ai cohort ok")

def test_ai_subcategory_second_pass():
    # 2026-12-25: other-ai held 73/205; new labels must classify the
    # known families, and lure-named malicious packages stay other-ai.
    cases = {
        "Cursor": "coding-assistant", "Open WebUI": "chat-app",
        "ComfyUI-Bmad-Nodes": "image-gen", "GPT-SoVITS": "speech",
        "LightRAG": "rag", "Fickling": "ai-security",
        "Arize Phoenix": "observability", "MCPJungle": "mcp",
        "OmniRoute": "llm-gateway", "Letta": "agent-framework",
        "Spring AI": "llm-framework", "anthropic-utils (PyPI)": "other-ai",
    }
    items = [_entry(f"CVE-SYNTH-{i}", category="ai", priority="P3",
                    product={"en": name})
             for i, name in enumerate(cases)]
    out = _remediation(_doc(items), items)
    got = {r["product"]: r["ai_subcategory"] for r in out["items"]}
    assert got == cases, got


if __name__ == "__main__":
    test_ai_subcategory_second_pass()
    print("ai subcategory ok")
