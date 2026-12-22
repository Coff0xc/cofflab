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

Metrics:

- Traceability: 57/60 records carry a pinned snapshot reference (95.0%).
  The 3 unpinned records are excluded from the numerator by rule.
- Review disagreement rate: not measured — no dual independent review was
  performed in this pilot. Not estimated.
- Over-inference: 0 of 7 fixed questions.

Historical `repro` / `fix_status` labels: zero change versus the frozen
catalog snapshot (verified by full-catalog label comparison before merge).
