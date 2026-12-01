# Contributing to cofflab

cofflab is a curated collection of public proof-of-concept records for CVE and
non-CVE vulnerabilities, maintained by Coff0xc. External submissions are
welcome through the templates in this repository. Every submission is reviewed
and curated by the maintainer; submitting a pull request does not guarantee
that the entry is accepted.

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
- Repository files are written in English or Traditional Chinese. Do not write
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

## Checks that must pass before a pull request is opened

The local gates live outside the repository and cannot be run from a
fresh clone: `tools/` is gitignored, so `tools/check_layout.py` and
`tools/check_deps.py` are not in the checkout. Do not run them as a
contributor, and do not ask contributors to run them.

- Open the pull request: the CI workflow `.github/workflows/validate.yml`
  runs a subset of the checks (layout + catalog tables + Traditional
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
