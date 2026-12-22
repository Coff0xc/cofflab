# review_executed trace (2026-12-22)

## Field definition

`review_executed` (catalog) derives from SOURCE.yaml `review.executed`:
whether the **collected source** was executed in an isolated environment
during review (dataset/SCHEMA.md; METHODOLOGY.md: "never set for
read-only verification"; REPRO.md: "A custom probe or validator does
not count"). It says nothing about whether a self-written trigger was
run against an official target — that is what the historical `repro`
verdict records. The two fields answer different questions and must be
returned separately; neither may be inferred from the other, from a
fixture's existence, or from CI status.

Catalog-wide at trace time: 72 of 193 Full entries have
`review_executed: false`. That is the expected shape when Full was
earned with a self-written trigger and the collected PoC was only
read, not run. No bulk re-judging follows from this trace.

## The three fixture-linked cases

All three are historical Full, `review_executed: false`, with a linked
fixture under `repro/envs/` that has never been run (execution freeze,
2026-12-22; fixture status inconclusive, counted separately).

| Entry | Catalog label | Execution record | Fixture status | Original basis located |
| --- | --- | --- | --- | --- |
| CVE-2026-132165 (Drupal core) | Full | collected PoC not executed (`review.executed: false`, static review) | `drupal-core` inconclusive, not executed | Entry README "Reproduction" (2026-12-21): official Drupal 11.4.12, self-written trigger, site takeover read back from DB. Batch evidence file retained by curator. |
| CVE-2026-63030 (WordPress) | Full | collected PoC not executed (`review.executed: false`, static review) | `wordpress` inconclusive, not executed | Entry README "Reproduction" (2026-12-21): official WordPress 6.9.4, self-written trigger, boolean-blind SQLi read back matching DB. |
| CVE-2024-36401 (GeoServer) | Full | collected PoC not executed (`review.executed: false`, static review) | `geoserver` inconclusive, not executed | Entry README "Reproduction" (2026-12-21): official GeoServer 2.25.1 war, self-written trigger, marker file created and read back twice. |

For contrast, CVE-2026-40217 (BerriAI LiteLLM) is Full with
`review_executed: true`; its fixture is likewise inconclusive and
unexecuted. Fixture state never upgrades, downgrades, or confirms a
historical verdict in either direction.

## Reading rule added

Downstream answers for these entries must return three separate
fields — `catalog_label`, `execution_record`, `fixture_status` — and
must not merge them into a single "verified" claim. The derived
catalog `verified` flag (`review_executed OR repro == Full`) is a
directory convenience, not an execution fact; evidence-layer answers
do not use it. See `execution_separation` in pilot.json and the
consumption test in test_evidence_v0.py.
