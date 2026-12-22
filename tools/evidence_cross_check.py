#!/usr/bin/env python3
"""Cross-validation client for the experimental evidence v0 slice.

This is an independent implementation of the reading rules (it imports
neither the slice checker nor the MCP server): it reads the public JSON
slice, computes conclusions from structured fields only, then calls the
actual MCP server over stdio and compares conclusion, reason code, and
evidence IDs per question. It is cross-validation by the same team, not
independent-user acceptance; external adoption is unverified.

Usage:
  python3 tools/evidence_cross_check.py \
      --evidence-url https://coff0xc.github.io/cofflab/data/evidence-v0.json \
      --mcp-command "python3 /path/to/cofflab-mcp/cofflab_mcp.py"
  # local / synthetic mode:
  python3 tools/evidence_cross_check.py --evidence-path evidence/v0/pilot.json \
      --mcp-command "python3 /path/to/cofflab-mcp/cofflab_mcp.py" --synthetic
"""
import argparse, json, os, subprocess, sys, tempfile, urllib.request
from pathlib import Path


def vkey(v):
    parts = []
    for piece in str(v).replace("-", ".").split("+")[0].split("."):
        parts.append((0, int(piece)) if piece.isdigit() else (1, piece))
    return parts


def in_range(version, sel):
    lo = sel.get("introduced", sel.get("min"))
    hi = sel.get("fixed", sel.get("max", sel.get("before")))
    if lo is not None and vkey(version) < vkey(lo):
        return False
    if hi is not None:
        if "fixed" in sel or "before" in sel:
            if vkey(version) >= vkey(hi):
                return False
        elif vkey(version) > vkey(hi):
            return False
    return True


def covers(sel, query):
    if sel.get("kind") != "range":
        return False
    rl, rh = sel.get("introduced", sel.get("min")), sel.get("fixed", sel.get("max"))
    ql, qh = query.get("introduced", query.get("min")), query.get("fixed", query.get("max"))
    if rl is not None and (ql is None or vkey(rl) > vkey(ql)):
        return False
    if rh is not None and (qh is None or vkey(rh) < vkey(qh)):
        return False
    return True


def matches(rec, version, range_query):
    if version is None and range_query is None:
        return True
    sel = rec["scope"]["version_selector"]
    if version is not None:
        if sel["kind"] == "exact":
            return vkey(sel["build"]) == vkey(version)
        return sel["kind"] == "range" and in_range(version, sel)
    return covers(sel, range_query)


def conclude(pilot, entry_id, version=None, range_query=None):
    dead = {e["target"] for e in pilot.get("events", [])
            if e["type"] in ("withdraw", "supersede")}
    recs = [r for r in pilot["records"] if r["entry_id"] == entry_id
            and r["evidence_id"] not in dead]
    out = {"evidence_ids": [r["evidence_id"] for r in recs]}
    # wild
    m = [r for r in recs if r["claim_type"] == "wild_report"
         and matches(r, version, range_query)]
    outcomes = {r["outcome"] for r in m} & {"reported", "not_observed"}
    if (version or range_query) and not m:
        out["wild_exploitation"] = ("insufficient_evidence",
                                    "no_wild_report_for_requested_version")
    elif len(outcomes) > 1:
        out["wild_exploitation"] = ("disputed", "conflicting_evidence_same_scope")
    elif outcomes == {"reported"}:
        out["wild_exploitation"] = ("reported", "wild_report_present")
    else:
        out["wild_exploitation"] = (
            "insufficient_evidence", "no_wild_report_lab_does_not_imply_wild")
    # fix
    assess = [r for r in recs if r["claim_type"] == "fix_assessment"]
    m = [r for r in assess if matches(r, version, range_query)]
    if not assess:
        out["fix_effective"] = ("insufficient_evidence",
                                "vendor_claim_without_independent_assessment")
    elif (version or range_query) and not m:
        out["fix_effective"] = ("insufficient_evidence",
                                "no_assessment_for_requested_version")
    else:
        vendors = {r["claimant"] for r in recs
                   if r["claim_type"] == "vendor_fix_claim"}
        ind = [r for r in m if r.get("independent") is True
               and r.get("attribution") == "independent_assessment"
               and r["claimant"] not in vendors
               and r["claimant"] != r.get("recorded_by")]
        if not ind:
            out["fix_effective"] = ("insufficient_evidence",
                                    "assessment_not_independent")
        else:
            outcomes = {r["outcome"] for r in ind} & {"effective", "ineffective"}
            if len(outcomes) > 1:
                out["fix_effective"] = ("disputed",
                                        "conflicting_evidence_same_scope")
            elif outcomes:
                out["fix_effective"] = (next(iter(outcomes)),
                                        "fix_assessment_present")
            elif any(r["outcome"] == "not_observed" for r in ind):
                if all(r.get("observation_conditions_confirmed") is True
                       for r in ind if r["outcome"] == "not_observed"):
                    out["fix_effective"] = ("not_observed",
                                            "fix_assessment_present")
                else:
                    out["fix_effective"] = (
                        "inconclusive", "observation_conditions_unconfirmed")
            else:
                out["fix_effective"] = ("inconclusive", "fix_assessment_present")
    # affected
    aff = [r for r in recs if r["claim_type"] == "affected_scope"]
    m = [r for r in aff if matches(r, version, range_query)]
    if range_query and not m:
        out["affected"] = ("insufficient_evidence",
                           "range_not_fully_covered" if aff
                           else "no_affected_scope_evidence")
    elif version and not m:
        out["affected"] = ("insufficient_evidence",
                           "no_affected_evidence_for_requested_version")
    elif not m:
        out["affected"] = ("insufficient_evidence", "no_affected_scope_evidence")
    else:
        outcomes = {r["outcome"] for r in m} & {"affected", "not_affected"}
        if len(outcomes) > 1:
            out["affected"] = ("disputed", "conflicting_evidence_same_scope")
        elif outcomes:
            out["affected"] = (next(iter(outcomes)), "affected_scope_present")
        else:
            out["affected"] = ("inconclusive", "affected_scope_inconclusive")
    return out


class Mcp:
    def __init__(self, command, env_extra):
        env = dict(os.environ, **env_extra)
        self.proc = subprocess.Popen(command, shell=True, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, text=True, env=env)
        self.seq = 0
        self.call("initialize", {"protocolVersion": "2024-11-05",
                                 "capabilities": {}, "clientInfo":
                                 {"name": "evidence-cross-check", "version": "0.1"}})

    def call(self, method, params):
        self.seq += 1
        self.proc.stdin.write(json.dumps(
            {"jsonrpc": "2.0", "id": self.seq, "method": method,
             "params": params}) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("MCP server closed stdout")
        return json.loads(line)

    def get_evidence(self, args):
        resp = self.call("tools/call", {"name": "get_evidence", "arguments": args})
        result = resp["result"]
        text = result["content"][0]["text"]
        return json.loads(text)

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(timeout=10)


def synthetic_pilot():
    def rec(eid, claim, outcome, sel, **kw):
        r = {"evidence_id": eid, "entry_id": "CVE-SYNTH", "claim_type": claim,
             "outcome": outcome, "claimant": kw.pop("claimant", "advisory"),
             "recorded_by": "recorder",
             "scope": {"product": "x", "version_selector": sel,
                       "configuration": "unknown"}}
        r.update(kw)
        return r
    return {
        "pilot_version": "evidence-v0.1", "data_revision": "synthetic",
        "catalog_snapshot": {"id": "synthetic"}, "status": "experimental",
        "entries": [{"entry_id": "CVE-SYNTH",
                     "catalog_labels": {"repro": "Full", "fix_status": "patched"},
                     "gap_labels": []}],
        "records": [
            rec("ev-synth-assess", "fix_assessment", "effective",
                {"kind": "exact", "build": "2.0.0"},
                attribution="independent_assessment", independent=True,
                claimant="independent-lab",
                observation_conditions_confirmed=True),
            rec("ev-synth-range", "affected_scope", "affected",
                {"kind": "range", "introduced": "1.0.0", "fixed": "1.5.0"},
                attribution="advisory_record"),
            rec("ev-synth-conf-a", "affected_scope", "affected",
                {"kind": "exact", "build": "3.0.0"},
                attribution="advisory_record", claimant="a"),
            rec("ev-synth-conf-b", "affected_scope", "not_affected",
                {"kind": "exact", "build": "3.0.0"},
                attribution="advisory_record", claimant="b"),
        ],
        "events": [], "execution_separation": []}


def run(pilot, mcp, questions):
    failures = []
    for q in questions:
        expected = conclude(pilot, q["id"], q.get("version"), q.get("range"))
        got = mcp.get_evidence(q)
        for field, reason_key in (("wild_exploitation", "wild"),
                                  ("fix_effective", "fix"),
                                  ("affected", "affected")):
            exp = expected[field]
            actual = (got.get(field), got.get("reason_codes", {}).get(reason_key))
            if exp != actual:
                failures.append(f"{q} {field}: json={exp} mcp={actual}")
        if expected["evidence_ids"] != got.get("evidence_ids"):
            failures.append(f"{q} evidence_ids: json={expected['evidence_ids']} "
                            f"mcp={got.get('evidence_ids')}")
        if got.get("data_revision") != pilot.get("data_revision"):
            failures.append(f"{q} data_revision: json={pilot.get('data_revision')} "
                            f"mcp={got.get('data_revision')}")
    return failures


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--evidence-url")
    ap.add_argument("--evidence-path")
    ap.add_argument("--mcp-command", required=True)
    ap.add_argument("--synthetic", action="store_true",
                    help="also run wrong-build/range/conflict/withdrawal cases")
    args = ap.parse_args()
    if args.evidence_url:
        with urllib.request.urlopen(args.evidence_url, timeout=30) as resp:
            pilot = json.loads(resp.read())
        env = {"COFFLAB_EVIDENCE_URL": args.evidence_url}
    else:
        path = str(Path(args.evidence_path).resolve())
        pilot = json.loads(Path(path).read_text())
        env = {"COFFLAB_EVIDENCE_PATH": path}
    questions = [{"id": e["entry_id"]} for e in pilot["entries"]]
    # A named-build question per entry as well (unknown scope must not match).
    questions += [{"id": e["entry_id"], "version": "0.0.0-nonexistent"}
                  for e in pilot["entries"]]
    mcp = Mcp(args.mcp_command, env)
    try:
        failures = run(pilot, mcp, questions)
    finally:
        mcp.close()
    total = len(questions)
    if args.synthetic:
        synth = synthetic_pilot()
        synth_questions = [
            {"id": "CVE-SYNTH", "version": "2.0.0"},   # positive
            {"id": "CVE-SYNTH", "version": "2.0.1"},   # wrong build
            {"id": "CVE-SYNTH", "range": {"introduced": "1.0.0",
                                          "fixed": "2.0.0"}},  # range not covered
            {"id": "CVE-SYNTH", "version": "3.0.0"},   # conflict
        ]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(synth, f)
            synth_path = f.name
        mcp = Mcp(args.mcp_command, {"COFFLAB_EVIDENCE_PATH": synth_path})
        try:
            failures += run(synth, mcp, synth_questions)
            # Conflict order invariance: reversed records, same conclusion.
            synth_rev = dict(synth, records=list(reversed(synth["records"])))
            Path(synth_path).write_text(json.dumps(synth_rev))
            mcp2 = Mcp(args.mcp_command, {"COFFLAB_EVIDENCE_PATH": synth_path})
            try:
                failures += run(synth_rev, mcp2, [{"id": "CVE-SYNTH",
                                                   "version": "3.0.0"}])
            finally:
                mcp2.close()
            # Withdrawal re-adjudication.
            synth_w = dict(synth, events=[{
                "type": "withdraw", "target": "ev-synth-assess",
                "actor": "reviewer-b", "at": "2026-12-22T00:00:00Z",
                "reason": "cross-check", "citation": "test"}])
            Path(synth_path).write_text(json.dumps(synth_w))
            mcp3 = Mcp(args.mcp_command, {"COFFLAB_EVIDENCE_PATH": synth_path})
            try:
                failures += run(synth_w, mcp3, [{"id": "CVE-SYNTH",
                                                 "version": "2.0.0"}])
            finally:
                mcp3.close()
        finally:
            mcp.close()
        total += len(synth_questions) + 2
    if failures:
        print("FAIL cross-validation")
        print("\n".join(failures))
        return 1
    print(f"OK cross-validation {total} questions: public JSON conclusions, "
          "reason codes, and evidence IDs match the MCP server")
    return 0


if __name__ == "__main__":
    sys.exit(main())
