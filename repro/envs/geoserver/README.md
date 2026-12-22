# geoserver repro fixture

Entry: CVE-2024-36401 (Full verdict in catalog). Image: `docker.osgeo.org/geoserver:2.25.1`.
Status: fixture skeleton, inconclusive on the authoring host (no Docker daemon); third-party run: `docker compose up -d && ./verify.sh`, then apply the entry trigger in isolation and compare readback.
