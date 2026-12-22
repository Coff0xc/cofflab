# tools/

Tracked scripts in this directory are part of the repository.
Workflows invoke them by path; deleting one breaks production
automation silently. On 2026-12-22 a catalog sync removed all
four scripts below and the KEV / EPSS workflows kept referencing
them. Do not repeat that.

## Tracked files (never delete during cleanup)

- `build_slices.py` — builds the `docs/data/` JSON slices.
- `kev_sync.py` — daily CISA KEV flag sync (`kev-sync.yml`).
- `epss_refresh.py` — weekly EPSS refresh (`epss-refresh.yml`).
- `wild_candidates.py` — in-the-wild candidate query helper.
- `check_osv_export.py` — osv-scanner parse-check of
  `docs/data/osv.json` (`osv-export.yml`).
- `recon.py` — weekly reconciliation report (`recon.yml`):
  KEV feed diff, both P0 calibers with the explicit set
  difference, source-health sample. Report-only.
- `evidence_v0_check.py` — evidence v0 pilot checker and reading rules.
- `evidence_cross_check.py` — cross-validation client: public JSON vs MCP.
- `README.md` — this file.

`.gitignore` ignores `/tools/*` and then re-includes each tracked
file by name. Adding a tracked script here requires adding its
`!/tools/<name>` exemption in the same commit.

## Temporary generator copies (not tracked)

Catalog regeneration copies five maintainer-local files into
`tools/` so the generator finds its caches beside itself:

- `gen_catalog.py`
- `catalog_json.py`
- `repro-status.json`
- `kev-cache.json`
- `timeline-cache.json`

These five are gitignored and must be removed after the run —
by name, one file at a time (whitelist unlink). Never remove
the `tools/` directory itself: `rm -rf tools` and
`shutil.rmtree("tools")` are banned in sync/cleanup code,
because they take the tracked scripts with them.

## Guard

CI (`validate.yml`, step "Workflow tools references exist")
fails if any workflow names a `tools/<script>.py` path that
does not exist in the tree.
