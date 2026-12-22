# Contributing to cofflab

cofflab is a curated library for vulnerability tracking and threat tracking:
high-threat CVE and GHSA entries with public proof-of-concept records, CISA
KEV and in-the-wild exploitation flags, and mitigation guidance, maintained
by Coff0xc. The curation rules are in `METHODOLOGY.md`; read the inclusion
rules there before submitting. External submissions are welcome through the
templates in this repository. Every submission is reviewed and curated by
the maintainer; submitting a pull request does not guarantee that the entry
is accepted.

## Reporting a new vulnerability or a correction

- **New vulnerability not in the catalog**: open an issue with the
  new-entry template. Include the CVE or GHSA identifier, the advisory
  link, CVSS scores with their scoring sources, and links to the public
  PoC material. Entries below CVSS 8.5 are accepted only when the CVE is
  in CISA KEV or confirmed exploited in the wild; malicious-package
  advisories are collected from the GHSA record.
- **Correction to an existing entry**: open an issue with the
  correction/update template, naming the entry ID, the field that is
  wrong, and the public source that establishes the correct value.
- **Bad entry** (backdoored source, wrong PoC, claim mismatch): report
  it as an issue per `SECURITY.md`. Do not fix it silently.

## What can be submitted

- A new entry for a vulnerability that is not in the catalog yet.
- A new source for an entry that is already in the catalog.
- A correction or update to an existing entry (scores, affected or fixed
  versions, advisory links, source metadata).

Use the matching template: open an issue with the new-entry or
correction/update template first for anything that needs discussion, and open
a pull request with the pull request template when the material is ready.

## Rules for a submission

- One commit per source. A pull request that adds two sources has two commits,
  one for each source.
- Follow the entry layout: `<ID>/README.md`, `<ID>/meta.yaml`, and
  `sources/<author>-<slug>/SOURCE.yaml` under `sources/`. The entry ID is the
  CVE ID, the GHSA ID, or, for entries with neither, the
  `<vendor>-<product>-<year>-<summary>` name.
- Every CVSS entry carries a version, a score, and a source. A score without
  one of the three is not accepted. Do not invent a score; write `unknown`
  when no scored source exists.
- `category` is one of `web`, `ai`, `net`, `runtime`, `db`, `os`.
  `demonstrated` uses only the values listed in the ingestion specification.
- Each source is pinned to its exact 40-character commit in `SOURCE.yaml`,
  or carries a `content_sha256` for a non-git source. Do not submit a source
  without either.
- Repository files are written in English or Traditional Chinese; Simplified
  Chinese is not accepted (CI checks `meta.yaml` text fields). Do not write
  first-person curatorial narration in entry text (no "I collected this" and
  no similar phrasing). Entry text states facts and sources.
- Do not execute any proof-of-concept code. Verification is read-only:
  read the code and check it against the NVD, CVE, or vendor record
  (description, affected versions, CWE, CVSS). A submission that requires
  running the exploit to be checked is not accepted.
- Only publicly available material is collected. Do not submit private
  material, credentials, or anything that requires unauthorized access.
- Do not submit a new entry for a vulnerability that is already in the
  catalog; submit the new source against the existing entry instead.

## What is not accepted

- PoC material with no public source: no upstream link, no advisory, no
  verifiable origin. Private material and credentials are never collected.
- Detection templates: scripts that infer vulnerability from a status
  code, timing, a crash, or a reflected marker without delivering the
  payload the advisory describes and confirming its effect.
- Simulators: labs that re-implement the vulnerable logic instead of
  running the real product or library.
- Claim mismatches: material for a different CVE than the entry claims,
  or an exploitability label presented as a public PoC.
- Malicious code itself: malicious-package entries cite the GHSA
  advisory record only; package code is not collected or executed.
- Invented data: CVSS scores, affected ranges, or exploitation claims
  without a named public source.

## Checks that must pass before a pull request is opened

The local gates live outside the repository and cannot be run from a
fresh clone: `tools/` is gitignored, so `tools/check_layout.py` and
`tools/check_deps.py` are not in the checkout. Do not run them as a
contributor, and do not ask contributors to run them.

- Open the pull request: the CI workflow `.github/workflows/validate.yml`
  runs a subset of the checks (layout + catalog consistency + Traditional
  Chinese check + dependency checks for changed entries) on every push
  and pull request. Fix every CI failure before asking for review.
- The maintainer runs the full local gates before merging, from the
  maintainer's tool checkout: `python tools/check_layout.py` must exit
  0, and `python tools/check_deps.py --source
  entries/<YEAR>/<BUCKET>/<ID>/sources/<author>-<slug>` must pass for
  every new source. A dependency that is not on its registry, or that
  has an OSV `MAL-*` record, blocks the merge.

Passing CI does not replace the local gates: the local checks cover the
full entry, including dependency files that CI checks only for changed
entries.

## Review

The maintainer checks each submission against the vendor advisory, the NVD or
CVE record, and the GHSA record where one exists, and may ask for changes,
re-scope the entry, or decline it. A declined submission is not a judgement
on the reporter; the entry may be out of scope, duplicated, or unverifiable
from public material.

## Reporting a bad entry

Do not fix a bad entry silently. Report a backdoored source, a wrong PoC, or
a claim mismatch as an issue (see `SECURITY.md`): report it, do not ingest
from the reported source, and do not open a pull request that quietly rewrites
the entry.
