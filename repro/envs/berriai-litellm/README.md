# berriai-litellm repro fixture

Entry: CVE-2026-40217 (Full verdict in catalog). Image: `ghcr.io/berriai/litellm:main-v1.82.6`.
Status: fixture skeleton, inconclusive on the authoring host (no Docker daemon); third-party run: `docker compose up -d && ./verify.sh`, then apply the entry trigger in isolation and compare readback.
