# Evidence layer v0 — reading rules

Old fields answer how the catalog labels an entry; new fields answer what
the evidence supports.

| Downstream question | Read | On conflict or absence |
| --- | --- | --- |
| What label does cofflab currently give this entry? | `repro` / `fix_status` | Return as-is, explicitly a catalog label, not a conclusion about a specified build. |
| Who claims which version is fixed? Is there independent evidence? | `vendor_fix_claim` and `fix_assessment` separately | Return both separately; with no assessment return `insufficient_evidence`. Never back-fill from `fix_status`. |
| Is there evidence of exploitation or affectedness for this build/configuration? | Only valid evidence matching claim type and scope | No matching evidence: `insufficient_evidence`. Unresolved conflict in the same scope: `disputed`. |

Historical labels and evidence that disagree are shown side by side with the
difference marked, never silently overwritten. The JSON slice and the
read-only MCP server use the same machine-readable conclusions and reason
codes; free text explains, it does not drive state transitions.

Future CSAF/VEX mapping, if any, is a source-traceable restatement or
evidence link from this pilot export, preserving the original claimant and
product scope. A `lab_observation` is never promoted to a vendor product
status.

## Version, independence, and conflict (2026-12-22 repair)

A query that names a build or a range is checked against each record's
actual scope; record order never decides. An exact-build record does not
cover a range, a partial range does not cover the whole asked range
(`range_not_fully_covered`), and an assessment for a different build is
`insufficient_evidence` (`no_assessment_for_requested_version`). A
`fix_assessment` counts only when it is independent of the vendor
claimant and of the recorder (`assessment_not_independent` otherwise).
Same-scope records with contradictory decisive outcomes are `disputed`
(`conflicting_evidence_same_scope`), invariant under record reordering.
Catalog restatements never answer an evidence question. The pilot slice
is experimental and is not a basis for automatic determination.
