# Schema changelog

- 1.5 (2026-12-22): added derived `ranges`, `fix_status`,
  `normalized_score`, `scores`, `priority`, `rationale`, `lifecycle`,
  `buildable`, `env_ref`. Additive; 1.4 consumers keep working.
  Slices added: `p0.json`, `updates.json`, `osv.json`, Atom feeds.
- 1.5 slices, continued (2026-12-22): added `kev-not-wild.json`
  (P0 KEV caliber minus confirmed in-the-wild, with both
  calibers' ID lists and counts) and `stats.json` fields
  `p0_calibers` and `purl` coverage. Additive; no record
  fields changed. EPSS refresh is weekly and KEV sync daily;
  METHODOLOGY.md and dataset/SCHEMA.md now state those cycles
  instead of "manual refresh".
- 1.4 (2026-12-21): added `purl`.
- 1.3 (2026-12-18): added `path`, `mitigation`, `updated`.
- 1.2 (2026-12-16): added `code_available`.
- 1.1 (2026-12-16): added `timeline`, `timeline_metrics`.
