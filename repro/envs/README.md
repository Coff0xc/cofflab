# Repro environments

One directory per product environment (`env_ref` in catalog). Each holds a compose fixture, a health/verify script, and an evidence seal. Fixtures marked inconclusive were not run on the authoring host (no Docker daemon) and need a third-party isolated run to confirm.

## Execution freeze (2026-12-22)

Fixture execution approval was not granted on 2026-12-22. All four fixtures in this directory (`drupal-core`, `wordpress`, `geoserver`, `berriai-litellm`) are under an execution freeze: do not run them, do not start their containers, and do not trigger any workflow to run them until execution is explicitly approved. The run instructions in the per-fixture READMEs are superseded by this freeze.

Each fixture's status remains **inconclusive**: it was not executed, so it is not evidence for or against the linked entry. Inconclusive fixture status is counted separately and must not be merged into, or used to change, the historical reproduction verdict recorded in the catalog. An unexecuted fixture never upgrades an entry to Full.

A static audit on 2026-12-22 (no fixture, container, or `sources/` content was executed) found known issues that must be fixed before any future approved run:

- Every compose file puts its only service on an `internal: true` network while also publishing `127.0.0.1:18080`, so the published port has no route to the host; all four fixtures also claim the same host port.
- `geoserver` maps container port 80, but GeoServer serves on 8080 under `/geoserver`; `berriai-litellm` maps container port 80, but the LiteLLM proxy serves on 4000.
- The `ghcr.io/berriai/litellm:main-v1.82.6` tag does not exist in the registry (checked 2026-12-22). `drupal:11` and `wordpress:6.9` are floating tags with no digest pin, so the image content can move across the fixed-version boundary.
- `drupal-core`, `wordpress`, and `berriai-litellm` have no database service or database configuration, although each product needs one for a working install.
- Every `verify.sh` ends its health check with `|| true`, so it exits 0 even when the target is unreachable or returns an HTTP error; it checks no version and no expected content.
- Each `evidence.sha256` seals only that fixture's `README.md`; it does not cover `docker-compose.yml` or `verify.sh`.
