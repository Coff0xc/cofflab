---
name: Correction / update proposal
about: Propose a fix to an existing entry (score, versions, advisory, source metadata)
title: "Correction: [ENTRY ID]"
labels: ["correction"]
---

## Entry

- Entry ID (as it appears in the catalog):
- Field to correct (score, affected versions, fixed version, advisory link, source metadata, other):

## Current value

<!-- Quote the current value from the entry's meta.yaml or README. -->

## Proposed value

<!-- The corrected value, with the same precision as the current one. -->

## Evidence

- Source URL (vendor advisory, NVD / CVE record, GHSA, researcher write-up):
- What the source says, in one sentence:

## Checklist

- [ ] The evidence above is public and directly supports the proposed value.
- [ ] No proof-of-concept code was executed to prepare this proposal.
- [ ] This is a correction to an existing entry, not a new entry (use the new-entry template for that).
- [ ] If this reports a backdoored source, a wrong PoC, or a claim mismatch, it is reported here as a problem and not fixed silently (see SECURITY.md).
