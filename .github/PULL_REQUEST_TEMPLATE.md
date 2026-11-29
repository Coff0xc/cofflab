<!--
Thank you for submitting to cofflab. This repository is curated by its
maintainer: a pull request is a proposal, not a merge. Fill in every section.
Delete a section only when it genuinely does not apply, and say why.
-->

## Entry

- Entry ID (CVE, GHSA, or `<vendor>-<product>-<year>-<summary>`):
- Source ID (`<author>-<slug>`):
- New entry, new source for an existing entry, or correction/update:

## What this changes

<!-- One commit per source. Describe the entry or the correction in one short paragraph. -->

## Sources checked

- Vendor advisory / GHSA / NVD record:
- PoC or write-up URL:
- CVSS (version, score, source for each value):

## Checklist

- [ ] One commit per source; this pull request adds no second source in the same commit.
- [ ] Entry layout follows `<ID>/README.md`, `<ID>/meta.yaml`, `sources/<author>-<slug>/SOURCE.yaml`.
- [ ] Every CVSS entry has a version, a score, and a source; nothing was invented (`unknown` where no scored source exists).
- [ ] `category` is one of `web`, `ai`, `net`, `runtime`, `db`, `os`; `demonstrated` uses only the allowed values.
- [ ] The source is pinned to its exact 40-character commit in `SOURCE.yaml`, or carries a `content_sha256` for a non-git source.
- [ ] No proof-of-concept code was executed; verification was read-only against the NVD / CVE / vendor record.
- [ ] `python tools/check_layout.py` exits 0 on this checkout.
- [ ] `python tools/check_deps.py --source sources/<author>-<slug>` passes for every new source.
- [ ] Entry text is in English or Traditional Chinese, with no first-person curatorial narration.
- [ ] No private material, credentials, or drop-listed files (`CLAUDE.md`, `AGENTS.md`, `.cursor/`, `.git/`, and the rest of the ingestion drop list) are included.
