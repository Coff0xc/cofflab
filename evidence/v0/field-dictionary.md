# Evidence layer v0 — field dictionary (pilot v0.1, experimental)

Independent, versioned, experimental pilot slice. It is not a basis for
automatic determination. It does not migrate the catalog, does not
rewrite historical `repro` / `fix_status` labels, publishes no CSAF/VEX
document, and introduces no executable verification package.

## Record fields

| Field | Rule |
| --- | --- |
| `evidence_id` | Immutable record ID. Independent review cites this ID, not the whole CVE. |
| `entry_id` | Catalog entry the record belongs to. |
| `recorded_at` | UTC timestamp of recording. |
| `recorded_by` | Who recorded it. Distinct from the claimant. |
| `claimant` | Who originally made the claim. |
| `claim_type` | One of `affected_scope`, `wild_report`, `lab_observation`, `vendor_fix_claim`, `fix_assessment`, `catalog_restatement`. |
| `attribution` | Who the claim is attributed to: `vendor_statement`, `advisory_record`, `third_party_report`, `kev_listing`, `lab_experiment`, `independent_assessment`, or `catalog_restatement`. The checker rejects a claim type whose attribution cannot carry it. |
| `experiment_ref` | Required on `lab_observation`: path to the experiment record. No experiment record means no lab record is generated; a missing record is not `not_observed`. |
| `restated` | Required on `catalog_restatement`: the catalog field and value being restated, with the historical labels. A restatement is a label, never evidence. |
| `independent` | On `fix_assessment`: true only when the assessor is independent of the vendor claimant and of the recorder. |
| `outcome` | Controlled enum per claim type (below). `not_observed`, `inconclusive`, and a missing record are three different things. |
| `source_ref` | Original URL, access date, publisher, and a pinned reference (fixed commit, versioned document, or revisit-able snapshot hash). Without a pin the record is `unpinned` and does not count in the traceability numerator. |
| `ai_disclosure` | Only explicit disclosure is recorded; no disclosure is `unknown`. |
| `scope` | Structured product identifier, version selector, key configuration. Version selector kind is `exact` (keeps build identifier), `range` (states comparison rule and endpoint inclusion), or `unknown`. Unknown configuration does not mean any configuration. |
| `relations` | `supports` / `contradicts` / `supersedes` point at evidence IDs. `supports` does not widen the original scope; `contradicts` puts only the overlapping scope into dispute; `supersedes` revises one claim lineage and cannot erase another source's objection. |
| `review` | `source_checked` means a reviewer confirmed the citation supports the claim and its scope. `independently_reviewed` requires the reviewer took no part in the claim or its recording, disclosed interests, and left review grounds. Independently reading a vendor advisory does not turn a vendor fix claim into independent fix evidence. |

## Outcome enums

- `affected_scope`: `affected`, `not_affected`, `inconclusive`
- `wild_report`: `reported`, `not_observed`, `inconclusive`
- `lab_observation`: `observed`, `not_observed`, `inconclusive`
- `vendor_fix_claim`: `fix_available`, `no_fix_planned`, `inconclusive`
- `fix_assessment`: `effective`, `ineffective`, `inconclusive`, `not_observed`
- `catalog_restatement`: `restated`

## Attribution rules (2026-12-22 repair)

Only an old catalog label found: keep a `catalog_restatement`. A
third-party PoC repository, an NVD record, or the catalog itself cannot
carry a `vendor_fix_claim`; only a vendor statement source can. No
experiment record: no `lab_observation` record is generated.

## Events

Review, dispute, and withdrawal are appended events naming the target
evidence ID, actor, time, reason, and citation. The current view is derived
from events. Withdrawn or superseded records stay traceable but are not a
basis for current conclusions. A dispute is adjudicated by someone other
than the original reviewer; with no qualified adjudicator it stays
`disputed` — time and majority vote never auto-resolve it.

## Gap labels (Partial / No target, multi-select)

`target_unavailable`, `source_unverifiable`, `observation_insufficient`,
`unknown`. Denominator is entries; label shares need not sum to 100%.
