# In-the-wild signal channel

How an entry earns `in_the_wild: true`, and where the signals come
from. The KEV flag is automatic (`.github/workflows/kev-sync.yml`
diffs the CISA feed daily); the in-the-wild flag is deliberately
not: it asserts confirmed exploitation, so every flip needs a
dated, named source a human has read.

## Signal sources, in the order they are checked

1. **CISA KEV feed** — listing itself is a federal confirmation of
   exploitation. The kev-sync workflow flips `kev` and reports new
   listings; a new KEV entry that is not yet `in_the_wild` is a
   wild candidate by default.
2. **Vendor advisories and PSIRT posts** — "actively exploited",
   "exploitation observed" statements from the vendor (Microsoft
   MSRC, Cisco PSIRT, F5, Ivanti, Fortinet, Citrix, VMware/Broadcom,
   Adobe, Apple, Google Chrome releases).
3. **Threat-intelligence reporting** — Mandiant/GTIG, Microsoft
   Threat Intelligence, CrowdStrike, Unit 42, Talos, ESET,
   Secureworks, VulnCheck exploitation reports and canary hits,
   GreyNoise exploitation observations.
4. **Government and CERT notices** — CISA alerts, FBI/CISA joint
   advisories, NCSC, BSI, JPCERT/CC, CERT/CC vulnerability notes.
5. **Researcher and press reporting** — named researcher write-ups
   with exploitation evidence, and trade press (BleepingComputer,
   The Hacker News, SecurityWeek, CyberScoop) only when they cite a
   primary source from tiers 1–4.

A signal counts only when it states exploitation happened (not
"could be exploited", not scanner activity alone, not a PoC
release). Month-precision dates stay null in the timeline; exact
days are never invented.

## Flip procedure

1. Collect candidate IDs from the signal. Run
   `python3 tools/wild_candidates.py <ID>...` — it reports catalog
   presence, current `kev` / `in_the_wild` / `mitigation` state,
   and what is missing. Unknown IDs go through normal intake first
   (advisory or report source); the wild flag follows.
2. Add a dated item to the curated exploitation-reports record
   naming the source and the earliest dated exploitation signal.
   That record is the single source of truth the catalog generator
   derives `in_the_wild` and `timeline.wild_first_reported` from —
   the flag is never edited in catalog.json by hand.
3. Backfill `mitigation` (patch / workaround / detection) in the
   entry's meta.yaml if missing. KEV and in-the-wild entries must
   carry mitigation; guidance is curated from the vendor advisory,
   never synthesized.
4. Regenerate the catalog. The flag, the 🔥 marker, the wild slice
   (`docs/data/wild.json`), and stats update together.

## What stays manual, on purpose

- No automated wild flips: feed-driven flipping would import other
  parties' false positives into a flag readers treat as confirmed.
- No auto-unflagging: a retracted exploitation claim is a curation
  decision recorded in the reports file, not a silent diff.
- The kev-sync issue ("KEV sync: entries needing curation") is the
  queue where tier-1 candidates surface between hunt rounds.
