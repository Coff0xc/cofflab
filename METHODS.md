# cofflab — methods

A curated library of public CVE proof-of-concept records. Every entry is a
directory named after its CVE or GHSA identifier, holding a `meta.yaml`,
a `README.md`, and one `sources/` subdirectory per source. Entries live
under `entries/`, sharded two levels deep by year and 10k CVE-number
bucket (`entries/2026/130000/CVE-2026-138355/`); GHSA-only entries live
under `entries/ghsa/`, descriptive ids under `entries/misc/`. GitHub
shows only 1,000 items per directory, so the root no longer holds entry
directories directly (two-level shard, 2026-11-30). This note
describes how entries get in, how they are verified, and what the
dataset does not claim. It is the methods note for the dataset; the
enforceable ingestion rules live in the local `ingest-spec.md`, and the
machine-readable field definitions live in `dataset/SCHEMA.md`.

## Scale (snapshot 2026-11-29)

893 entries. 106 in CISA KEV. 49 flagged as exploited in the wild.
871 with EPSS scores. 11 with a fully reproduced exploit (`repro: Full`).
Categories: web 325, network & security 292, runtime / framework /
browser 119, OS / system / DevOps 89, AI / LLM 41, database 27.
The library grows hourly; the numbers above are a snapshot, not a
promise. `catalog.json` always carries the current counts.

## Where entries come from

Sources, in the order they are preferred: vendor advisory, GHSA
advisory, ZDI advisory, VulnCheck, VulDB, NVD record, researcher
article. PoC repositories (GitHub, Exploit-DB, Packet Storm) are used
when their code can be read and verified. The hunt priority is:
CISA KEV entries with a public PoC first, then confirmed in-the-wild
exploitation with a public PoC, then CVSS 9.0 and above with a public
PoC, then other recent high-severity vulnerabilities with a public
PoC and CVSS 8.5 or above (threshold set 2026-11-30).

Confirmed in-the-wild exploitation is ingestible with no CVSS floor
and no public PoC: the entry then cites the vendor advisory,
researcher article, or threat-intelligence report, and its `meta.yaml`
states that no public exploit PoC exists yet.

## Verification

No PoC code is executed during ingestion. Verification is read-only:
the PoC is fetched and read, checked against the NVD / CVE record
(description, affected versions, CWE, CVSS), and rejected when it is
an empty skeleton, a placeholder, a pure mirror, a duplicate, or a
claim mismatch (a PoC that tests a different flaw than the CVE
describes). Each source is pinned to its exact 40-character commit in
`SOURCE.yaml`; non-git sources carry a `content_sha256` instead.
One commit per source. No force-push.

When a PoC is verified real but its clone is blocked by the
execution-risk check, the entry is ingested from an advisory source
instead and the PoC code is not taken. This is the auto-switch rule;
entries ingested this way say so in their notes.

Reproduction is a separate step, done only in an isolated environment.
`review.executed` records whether a PoC was actually executed, and
`repro` records the outcome (`Full`, `Partial`, `No target`,
`Pending`). Full-reproduction material lives in `repro/`.

## What the dataset does not claim

- A PoC being in the library does not mean it was executed here.
  Most entries are verified by reading only. `verified` in
  `catalog.json` is derived, never stored in `meta.yaml`: it is true
  when `review_executed` is true or `repro` is `Full`
  (`verified = review_executed OR repro == "Full"`).
  `review_executed` is true when any of the entry's `SOURCE.yaml`
  files has `review.executed: true`, meaning a PoC was executed in an
  isolated environment; `repro` comes from `repro-status.json` and
  defaults to `Pending`. `verified` therefore means the entry has
  either an executed verification or a fully reproduced exploit; it
  does not mean the PoC was executed for every source.
- CVSS scores come from several authorities (CNA, NVD, CISA-ADP) and
  can disagree for one CVE. Every score in `meta.yaml` carries its
  version, value, and source; the catalog table shows them all.
- EPSS scores lag for the newest CVEs: entries the FIRST model has
  not scored yet have no EPSS value. EPSS scores are backfilled from
  the FIRST EPSS API at intake time; there is no scheduled refresh
  (no cron or workflow does it) and no refresh is promised at release
  time — entries without an `epss` field are picked up when the
  maintainer runs a manual refresh, not on a fixed cycle. CVEs not yet
  present in the FIRST dataset are left without an `epss` field and
  picked up on the next refresh rather than assigned an invented score.
- Source concentration: a large share of the PoC sources point at a
  single upstream PoC monorepo. Every such source carries a
  `content_sha256` seal and a local mirror exists for byte-level
  verification, but the concentration itself is a limitation, not a
  feature.
- In-the-wild flags come from the curated exploitation-reports file,
  not from `meta.yaml` notes. An entry is flagged only when a report
  names it; absence of a flag is absence of a report, not proof of
  no exploitation.

## Files

- `README.md` (English, primary) and `README.zh-TW.md` (Traditional
  Chinese): the catalog tables, one per category, five columns
  (ID, Product, Score, Affected, Fixed). Affected / Fixed reproduce
  `meta.yaml` verbatim in both tables, so the English table carries
  Traditional Chinese in those two columns whenever the curator wrote
  the range that way; Product is curated per language (English in
  `README.md`, Traditional Chinese in `README.zh-TW.md`).
- `categories/`: one page per category, same five columns.
- `catalog.json`: the machine-readable catalog (five table columns
  plus repro, review_executed, kev, in_the_wild, verified, tags,
  epss).
- `dataset/cofflab.jsonl` and `dataset/cofflab.csv`: one row per
  entry, same records as `catalog.json`, for direct loading.
- `dataset/SCHEMA.md`: the field dictionary for the machine-readable
  files.
- `repro/`: reproduction material for the `Full` entries.
- `CITATION.cff`: citation metadata. Releases are versioned by date
  (for example `2026.11.27`); a Zenodo DOI is issued per release
  once the GitHub–Zenodo integration is enabled.

## Contributing

The library is curated by its maintainer, and external submissions are
welcome through the contribution templates: open an issue with the
new-entry or correction/update template, or open a pull request with
the pull request template. Every submission is reviewed and curated by
the maintainer, and submitting does not guarantee acceptance. A
submission adds one commit per source, follows the entry layout in the
ingestion specification, and is checked by the CI workflow on every
push and pull request; the maintainer runs the full local gates
(check_layout, check_deps) before merging. See CONTRIBUTING.md for the full
rules and SECURITY.md for reporting a bad entry (a backdoored source,
a wrong PoC, a claim mismatch): report it, do not fix it silently,
and do not ingest from the reported source.
