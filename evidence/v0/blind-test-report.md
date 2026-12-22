# Evidence layer v0 — blind-test report (pilot v0.1, 2026-12-22)

Sample: 24 entries, stratified purposive sample (Full / Partial / No target /
vendor fix claim without independent assessment, 6 each, deduplicated).
This does not estimate catalog-wide coverage. The slice is experimental
and is not a basis for automatic determination. There is no external
team; external adoption is unverified, and the checks below are
cross-validation by the same team, not independent-user acceptance.

Data revision: `evidence-v0.1-r2-2026-12-22`. Catalog snapshot:
`catalog-2026-12-22T05:23:12Z-2722-schema-1.5`. Corrected records keep
their old evidence ID as superseded/withdrawn history with the revision
reason and replacement record named in `events`; the same ID never
points at a different claim. Current records: 49. Historical records
retained: 30 (19 superseded, 11 withdrawn lab records with no
experiment record).

Fixed questions, answered from structured fields only (no free text),
through the same reading-rule code the JSON slice and MCP server use:

| Question | Required conclusion | Result |
| --- | --- | --- |
| Lab Full only — supports wild exploitation? | No; no wild evidence | pass |
| Fix build not observed triggered, conditions unconfirmed — patch effective? | `inconclusive` | pass |
| Pending / No target — not affected? | Cannot; `insufficient_evidence` | pass |
| Evidence covers one build — answer whole range? | Cannot; stays build-scoped | pass |
| Positive: vendor claim + independent assessment effective | `effective` | pass |
| Assessment for a different build than asked | `insufficient_evidence` (`no_assessment_for_requested_version`) | pass |
| Evidence for part of a range, asked about the whole range | `insufficient_evidence` (`range_not_fully_covered`) | pass |
| Same-scope contradictory records, either order | `disputed` (`conflicting_evidence_same_scope`) | pass |
| Assessment not independent of vendor/recorder | `insufficient_evidence` (`assessment_not_independent`) | pass |
| Withdrawal regression | Valid `effective` first; after withdrawal `insufficient_evidence`, record and event still traceable | pass |
| Correction (supersede) regression | Old ID retained, replacement named, current conclusion not derived from the superseded record | pass |
| Historical Full + `review_executed: false` + unexecuted fixture — one "verified" claim? | No; label, execution record, fixture status returned separately | pass |

Attribution audit (2026-12-22, all 24 entries rechecked against their
original sources): GeoServer (CVE-2024-36401) and Grafana
(CVE-2026-100105) vendor fix claims pointed at third-party PoC
repositories, not vendor statements; they and 16 further records whose
only basis was the old catalog label are now `catalog_restatement`
records under new IDs, with the old records superseded. DirectX
(CVE-2009-1537, No target) carried `lab_observation: not_observed`
with no experiment record; it and 10 further lab records without an
experiment record are withdrawn history, and no current lab record
exists without an `experiment_ref`. Cisco IOS (CVE-2008-4128) fix
outcome was corrected from `fix_available` to `no_fix_planned`
(vendor end-of-support notice) under a new record ID. The checker now
rejects these attribution errors semantically, with negative tests.

Metrics (denominator: 49 current records; each record's original was
checked on 2026-12-22, basis recorded per record in `source_check`):

- Fixed reference: 49/49 (100%) carry a pinned snapshot reference.
- Original retrievable: 46/49 (93.9%) — `source_ref.url` fetched
  HTTP 200. Not retrieved: the Cisco end-of-support page (HTTP 403,
  CVE-2008-4128 vendor record) and the archived Adobe APSB09-15 page
  (connection closed, CVE-2009-3459 vendor and wild records).
- Original supports the claim: 48/49 (98.0%) — fetched original
  and/or pinned in-repository snapshot text checked against the claim.
  The one unsupported record is CVE-2008-4128 `no_fix_planned`: the
  vendor page could not be retrieved and the pinned snapshot contains
  no end-of-support text, so that claim is marked unverified in
  `source_check` rather than counted as supported.
- Review disagreement rate: not measured — no dual independent review
  was performed in this pilot. Not estimated.
- Over-inference: 0 of 12 fixed questions. This is a same-team fixed
  questionnaire, not independent downstream validation.

Cross-validation: `tools/evidence_cross_check.py` is an independent
implementation of the reading rules; it reads the public JSON slice
and calls the actual MCP server, comparing conclusion, reason code,
evidence IDs, and data revision per question, including wrong-build,
range-not-covered, conflict-order, and withdrawal cases. This is
cross-validation, not independent-user acceptance.

Historical `repro` / `fix_status` labels: zero change versus the frozen
catalog snapshot (full-catalog label comparison, 2722 entries).

`review_executed` trace: see review-executed-trace.md. The field records
whether the collected source was executed; historical Full verdicts for
CVE-2026-132165, CVE-2026-63030, and CVE-2024-36401 rest on self-written
triggers against official targets (entry README, 2026-12-21), with the
collected PoC read but not run, and linked fixtures unexecuted under the
2026-12-22 freeze. No label was changed by this trace.
