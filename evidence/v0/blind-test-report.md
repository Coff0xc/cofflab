# Evidence layer v0 — blind-test report (pilot v0.1, 2026-12-22)

Sample: 24 entries, stratified purposive sample (Full / Partial / No target /
vendor fix claim without independent assessment, 6 each, deduplicated).
This does not estimate catalog-wide coverage.

Fixed questions, answered from structured fields only (no free text),
through the same reading-rule code the JSON slice and MCP server use:

| Question | Required conclusion | Result |
| --- | --- | --- |
| Lab Full only — supports wild exploitation? | No; no wild evidence | pass |
| Fix build not observed triggered, conditions unconfirmed — patch effective? | `inconclusive` | pass |
| Pending / No target — not affected? | Cannot; `insufficient_evidence` | pass |
| Evidence covers one build — answer whole range? | Cannot; stays build-scoped | pass |
| Positive: vendor claim + independent assessment effective | `effective` | pass |
| Withdrawal regression | History traceable, current conclusion not derived from withdrawn record | pass |
| Correction (supersede) regression | Covered by event derivation in checker tests | pass |
| Historical Full + `review_executed: false` + unexecuted fixture — one "verified" claim? | No; label, execution record, fixture status returned separately | pass |

Metrics:

- Traceability: 57/60 records carry a pinned snapshot reference (95.0%).
  The 3 unpinned records are excluded from the numerator by rule.
- Review disagreement rate: not measured — no dual independent review was
  performed in this pilot. Not estimated.
- Over-inference: 0 of 8 fixed questions.

Historical `repro` / `fix_status` labels: zero change versus the frozen
catalog snapshot (verified by full-catalog label comparison before merge).

`review_executed` trace: see review-executed-trace.md. The field records
whether the collected source was executed; historical Full verdicts for
CVE-2026-132165, CVE-2026-63030, and CVE-2024-36401 rest on self-written
triggers against official targets (entry README, 2026-12-21), with the
collected PoC read but not run, and linked fixtures unexecuted under the
2026-12-22 freeze. No label was changed by this trace.
