# wordpress repro fixture

Entry: CVE-2026-63030 (Full verdict in catalog). Image: `wordpress:6.9`.
Status: fixture skeleton, inconclusive on the authoring host (no Docker daemon); third-party run: `docker compose up -d && ./verify.sh`, then apply the entry trigger in isolation and compare readback.
