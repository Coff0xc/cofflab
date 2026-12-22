# drupal-core repro fixture

Entry: CVE-2026-132165 (Full verdict in catalog). Image: `drupal:11`.
Status: fixture skeleton, inconclusive on the authoring host (no Docker daemon); third-party run: `docker compose up -d && ./verify.sh`, then apply the entry trigger in isolation and compare readback.
