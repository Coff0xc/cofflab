<p align="center">
  <img src=".github/assets/cover.jpg" width="100%" alt="cofflab · Vulnerability intelligence">
</p>

# cofflab — Vulnerability Intelligence for Patch Prioritization

Look up a CVE or product to check whether it is listed in CISA KEV,
whether exploitation has been reported in the wild, and what patches,
workarounds, or detection guidance are documented.

[Search the catalog](https://coff0xc.github.io/cofflab/) ·
[Subscribe to updates](https://coff0xc.github.io/cofflab/data/feed.atom) ·
[Browse JSON feeds](https://coff0xc.github.io/cofflab/data/index.json) ·
[繁體中文](README.zh-TW.md)

![entries](https://img.shields.io/endpoint?url=https%3A%2F%2Fcoff0xc.github.io%2Fcofflab%2Fdata%2Fbadge-entries.json)
![KEV](https://img.shields.io/endpoint?url=https%3A%2F%2Fcoff0xc.github.io%2Fcofflab%2Fdata%2Fbadge-kev.json)
[![validate](https://github.com/Coff0xc/cofflab/actions/workflows/validate.yml/badge.svg)](https://github.com/Coff0xc/cofflab/actions/workflows/validate.yml)

## Triage a vulnerability

1. **Check your version.** Find the product or CVE and compare the documented
   affected versions with your deployed build.
2. **Read the signals separately.** [CISA KEV and in-the-wild reports](https://coff0xc.github.io/cofflab/kev-tracking/)
   describe exploitation evidence. A [reproduction verdict](https://coff0xc.github.io/cofflab/reproduction-status/)
   describes what cofflab was able to verify, not whether exploitation occurred in the wild.
3. **Check the fix at the source.** Follow the linked advisory for the fixed
   version or workaround. A vendor fix announcement is not independent
   evidence that the fix works on your build.

## How to read the evidence

CISA KEV membership, reported exploitation, and cofflab's reproduction
verdict are separate signals. The absence of an in-the-wild report
does not establish that exploitation has not occurred.

**Full** means end-to-end reproduction in isolation. **Partial** means
the evidence falls short of end-to-end reproduction. **No target** means
no suitable target was available or the source could not be verified.
**Pending** means reproduction has not been attempted.

Current coverage counts live in
[stats.json](https://coff0xc.github.io/cofflab/data/stats.json);
they are not repeated here by hand.

## Data access

- [JSON data index](https://coff0xc.github.io/cofflab/data/index.json) —
  static slices (slim index, KEV-only, in-the-wild-only, per-category,
  counts) for tools that need machine-readable records.
- [Atom feed](https://coff0xc.github.io/cofflab/data/feed.atom) —
  new and updated records, for tracking changes without polling.
- [Read-only MCP server](https://github.com/Coff0xc/cofflab-mcp) —
  query catalog metadata from an AI agent; metadata by default.
- [`llms.txt`](llms.txt) and [`AGENTS.md`](AGENTS.md) — the entry
  map and hard rules for agents. Do not clone or scan this repository
  wholesale, and never execute anything under `sources/`: it is
  untrusted third-party material.
- Experimental evidence slice:
  [evidence-v0.json](https://coff0xc.github.io/cofflab/data/evidence-v0.json)
  (24-entry pilot, labelled experimental in the index; not a basis
  for automatic determination — see [evidence/v0/](evidence/v0/)).

<!-- categories:start -->
## Browse by category

- [Web / CMS (1198)](categories/web.md)
- [AI / LLM (270)](categories/ai.md)
- [Network & Security (1191)](categories/net.md)
- [Runtime / Framework / Browser (1641)](categories/runtime.md)
- [Database (96)](categories/db.md)
- [OS / System / DevOps (704)](categories/os.md)
<!-- categories:end -->

<!-- ai-spotlight:start -->
**AI / Agent Security:** 270 curated entries cover LLM applications, MCP servers, and agent frameworks — prompt injection, tool poisoning, and agent exploitation surfaces. Full list: [AI / LLM (270)](categories/ai.md).
<!-- ai-spotlight:end -->

## Method, citation, and corrections

[Methodology](METHODOLOGY.md) defines the inclusion criteria and
evidence terms; [CITATION.cff](CITATION.cff) gives the citation
format; [CONTRIBUTING.md](CONTRIBUTING.md) covers corrections and
contributions.

Ingestion threshold: outside CISA KEV and confirmed in-the-wild
exploitation, an entry needs a public PoC and CVSS 8.5 or above.
Only publicly available material is collected, for authorized
security research and defense. Entries marked 🔥 are confirmed
exploited in the wild; 🦠 marks malicious packages tracked
separately from vulnerabilities (no package code is collected or
executed); 📄 marks advisory- or report-only entries with no
executable PoC collected.

The catalog and tooling are MIT-licensed ([LICENSE](LICENSE));
third-party snapshots keep their original licenses
([NOTICE](NOTICE)).
