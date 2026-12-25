# cofflab methodology

cofflab is a curated library for **vulnerability tracking and threat
tracking**, open to everyone: security researchers, defenders,
detection engineers, and anyone who needs to know which high-threat
vulnerabilities have public proof-of-concept (PoC) material, which are
being exploited in the wild, and what to do about them. It is a
curated library, not a mirror: entries are collected against the
rules below, verified before they enter, and rejected when they do
not meet them.

Every entry is a directory named after its CVE or GHSA identifier
(descriptive slug when it has neither), holding a `meta.yaml`, a
`README.md`, and one `sources/` subdirectory per collected source.
Entries live under `entries/`, sharded two levels deep by year and
10k CVE-number bucket (`entries/2026/130000/CVE-2026-138355/`);
GHSA-only entries live under `entries/ghsa/`, descriptive ids under
`entries/misc/`. The machine-readable catalog is `catalog.json`
(schema: `catalog.schema.json`, data dictionary:
`dataset/SCHEMA.md`); the human-readable catalog tables are the
per-category pages under `categories/` (English and Traditional
Chinese). The root READMEs are navigation only.

Snapshot 2026-12-16: 2,329 entries, 2,420 sources; 169 in CISA KEV;
103 confirmed exploited in the wild; 190 malicious-package entries
tracked separately. Categories: web 747, net 612, runtime 495,
os 221, ai 189, db 65. The library grows in hourly hunt rounds; the
numbers above are a snapshot, and `catalog.json` always carries the
current counts.

## Inclusion rules

An entry enters the library under one of these rules:

1. **CISA KEV listed** — no CVSS floor. A public PoC is preferred;
   without one, the entry cites the vendor advisory or threat report
   and states that no public exploit PoC exists yet.
2. **Confirmed exploited in the wild** — no CVSS floor and no public
   PoC required, on the same terms as KEV entries. In-the-wild
   entries are marked 🔥 on the category pages and carry mitigation
   guidance (below).
3. **High severity with a public PoC** — CVSS 8.5 or above (any
   authoritative CVSS 3.1 or 4.0 score) and a public PoC or exploit
   that passes verification. Hunt priority within this rule: CVSS
   9.0 and above first.
4. **Malicious packages** — GHSA malicious-package advisories are
   collected in full, from the advisory record only. No package code
   is collected or executed. These entries carry CWE-506, are marked
   🦠 on the category pages, have `malware: true` in `catalog.json`,
   and are tracked separately from vulnerabilities.

Below-threshold candidates with no KEV listing and no confirmed
exploitation are recorded on a watchlist, not ingested, and are
revisited only when a public PoC, exploitation report, or KEV
listing appears.

## Sources and hunt cadence

Hunt rounds run hourly. Each round sweeps: the CISA KEV feed (new
listings first, ordered by remediation due date), recently published
GHSA advisories, the NVD new/modified window, public PoC repositories
and exploit archives (GitHub, Exploit-DB, Packet Storm), vendor
advisories, and researcher write-ups. When an entry already in the
library gains a new PoC, a changed description, or a changed impact
assessment, the entry is updated in the same round rather than left
stale.

Advisory-source preference order when PoC code is not taken: vendor
advisory, GHSA advisory, ZDI, VulnCheck, VulDB, NVD record,
researcher article. Every source is pinned: git sources to their
exact 40-character commit, non-git sources by a `content_sha256`
directory hash, both recorded in the source's `SOURCE.yaml` with its
upstream URL and license (collected in `NOTICE`). One commit per
source.

## Verification

Verification is read-only at intake: the PoC material is fetched and
read, and checked against the CVE/NVD record and the vendor or GHSA
advisory — description, affected versions, CWE, CVSS. No PoC code is
executed to decide ingestion. A candidate is rejected when it is an
empty skeleton, a placeholder, a pure mirror, a duplicate of an
existing entry, or a claim mismatch (material that tests a different
flaw than the CVE describes).

When a PoC is verified real but fetching its code is blocked, the
entry is ingested from an advisory source instead and the PoC code is
not taken; the entry notes say so. The same applies when the only
public code is a detection template (below) but the advisory itself
carries a complete, reproducible account.

### Rejection standards

Three recurring failure modes are rejected on principle, whoever
published the material:

- **Detection templates**: scripts that probe an endpoint and infer
  vulnerability from a status code, a timing difference, a crash, a
  reflected marker, or an unverified callback — without delivering
  the payload the advisory describes and reading back its effect.
  A script that sends the real payload and confirms the result from
  the response is a PoC; one that guesses endpoints the advisory
  never named is not.
- **Simulators**: labs that re-implement the vulnerable logic in
  miniature instead of running the real product or library. A
  differential reproduction against the real code qualifies; a model
  of it does not.
- **Claim mismatches**: material renamed or repackaged from a
  different CVE, or an exploitability label (an SSVC `poc` marker, a
  reference tagged "exploit") presented as if a public PoC existed.
  Labels are not PoCs.

Rejected candidates are recorded with the reason, so the same
material is not re-litigated every round. A rejection is revisited
only on new evidence: a real PoC, confirmed exploitation, or a KEV
listing.

### Reproduction

Reproduction is a separate step after ingestion, done only in an
isolated environment, never against real targets, and never with
payloads that call out, persist, or exfiltrate — those are judged
statically and the limitation is recorded. Each entry carries a
reproduction verdict in `catalog.json`:

- **Full** — the exploit chain was reproduced end to end in
  isolation, with the evidence recorded in the entry.
- **Partial** — partially verified: a crash, a differential result
  against the real code, or static confirmation of a real PoC,
  short of the full chain. The limitation is stated in the entry.
- **No target** — no buildable target exists (commercial appliance,
  end-of-life product, advisory-only source) or the source cannot be
  verified. The reason is recorded in the entry.
- **Pending** — reproduction not yet attempted.

`review_executed` records honestly whether any source was actually
executed in isolation; it is never set for read-only verification.
`verified` is derived (`review_executed` OR `repro == Full`) and
never stored. Reproduction proceeds in threat order: KEV ∩
in-the-wild first, then the remaining in-the-wild and KEV entries,
then CVSS 9.0 and above, then the long tail. Malicious-package code
is never executed; those entries are judged statically.

## In-the-wild marking and mitigation

An entry is flagged `in_the_wild` only when a curated exploitation
report names it; absence of the flag is absence of a report, not
proof of no exploitation. Flagged entries are marked 🔥 on the
category pages, and each carries mitigation guidance in its
`meta.yaml` and README, in three parts:

- **patch** — fixed versions and the vendor advisory identifier; when
  no fix exists, that fact and the vendor's interim guidance.
- **workaround** — a concrete blocking step usable before patching.
- **detection** — indicators of compromise, log-query keywords, and
  anomalous-behavior signatures, taken from vendor advisories and
  threat-intelligence reporting.

Where no public material exists for a part, the entry says so
explicitly instead of filling the gap. Mitigation guidance covers
the defensive side only; it does not include exploitation steps.

## Benign checks, temporary fixes, and patch guidance

`docs/data/remediation-pilot.json` is an experimental slice covering
every KEV entry, every in-the-wild entry, and every P1 entry, plus
the head cohorts (P0 both calibers and in-the-wild entries with
code); the pilot-era filename is kept for URL stability. Head-cohort
records additionally carry a readable benign-check script template
(placeholders filled from the operator's own inventory; not executed)
and a generic interim-control snippet (access restriction / WAF /
disable-feature template with placeholders, not a vendor-issued
rule; the curated workaround text governs). Each record
carries three parts:

- **benign_poc** — a harmless presence check only: version
  fingerprint, configuration audit, installed-version inventory, or a
  benign-marker readback description. It never delivers an exploit
  payload, never runs collected PoC code, and changes no state on
  the target. Checks in this slice were not executed; every record
  is `executed: false` and `status: inconclusive` until a
  self-written trigger is run against an isolated target under the
  reproduction rules above. A benign check answers "is an affected
  version/configuration present", not "is it exploitable here".
- **temporary_fix** — the curated workaround (disable the feature,
  restrict access, tighten configuration, WAF rule) and detection
  guidance, restated from the entry mitigation block.
- **patch_guidance** — the recorded fixed version, the upgrade path,
  and isolation steps for when upgrading is not yet possible. Where
  no fixed version is recorded, the gap is explicit
  (`no_fixed_version_recorded`) rather than filled.

Head-cohort records also carry `static_consistency`: a static
cross-check that affected, ranges, the fixed field, fix_status, and
the mitigation block agree (for example, a range `fixed` event must
appear in the fixed field). Verdicts are `consistent`,
`consistent_with_gaps` (ranges missing, range without a fixed event,
or a no-fix instruction in the fixed field), or `inconsistent`.
Consistent head records are marked
`verification_level: static_consistent`; this is field agreement
only and never changes `executed: false` / `status: inconclusive`.

Structured `ranges` are parsed only from explicit version bounds in
the curated affected/fixed text (before/and-earlier phrasing, bracket
and dash intervals, integer-major intervals, and CNA `lessThan` /
`lessThanOrEqual` bounds transcribed into the affected text with a
`CNA` marker after checking the CNA record). A bare version mention,
a bulletin name (for example an MS number), or a bulletin revision
number never becomes a range; where the vendor publishes no version
bound, `ranges` stays empty and the gap is explicit.

The slice is regenerated from `catalog.json` by
`tools/build_slices.py` on every catalog regeneration, so it cannot
drift from the catalog. It is experimental and not a basis for
automatic determination.

## Known limitations

- **Reproduction coverage is incomplete.** Historical snapshot
  2026-12-16: 1,894 of 2,329 entries (81%) were `Pending`; 113 were
  `Full`, 186 `Partial`, 136 `No target`. Current coverage is in
  the live stats (https://coff0xc.github.io/cofflab/data/stats.json);
  do not cite the historical snapshot as current. Ingestion outpaces reproduction,
  and the verdict distribution in `catalog.json` is the honest
  state, updated as batches complete. An entry's presence means its
  material passed intake verification, not that it was executed.
- **No target is common for the highest-threat entries.** KEV and
  in-the-wild entries are often commercial appliances or
  advisory-only records with no public code and no buildable target;
  their verdict records that rather than claiming a reproduction.
- **Scores disagree.** CVSS scores come from several authorities
  (CNA, NVD, CISA-ADP, vendor) and can differ for one CVE. Every
  score carries its version, value, and source; none is invented,
  and entries without a scored source show `unknown`.
- **EPSS lags.** Entries the FIRST model has not scored yet carry
  `epss: null`. EPSS is refreshed weekly (`epss-refresh.yml`,
  Mondays 04:23 UTC), so a score can be up to a week behind the
  FIRST model; KEV flags sync daily (`kev-sync.yml`, 03:17 UTC).
  Read the `epss.date` on each record, not the catalog date.
- **Source concentration.** A large share of PoC sources point at a
  small number of upstream PoC collections. Every such source is
  hash-sealed, but the concentration is a limitation, not a feature.
- **Single-curator judgment.** Inclusion, rejection, and verdicts
  are one maintainer's calls against the rules above. The rules and
  the recorded reasons are public so the calls can be checked;
  corrections are welcome through CONTRIBUTING.md.

## Contributing and citation

Corrections, new sources, and new entries are welcome; see
`CONTRIBUTING.md` for the submission rules and `SECURITY.md` for
reporting a bad entry. To cite the dataset, use `CITATION.cff`
(Zenodo concept DOI 10.5281/zenodo.24580908; releases are versioned
by date, for example `2026.12.16`).

---

繁體摘要：cofflab 是面向所有人的漏洞追蹤與威脅追蹤策展庫。收錄門檻為
CVSS ≥8.5 且有公開 PoC；CISA KEV 在列與已確認在野利用者免分數門檻，
無公開 PoC 亦可由通告源入庫並註明；惡意包以 GHSA 通告源全收、獨立標記、
不收不跑程式碼。入庫驗證為唯讀核對，檢測模板、模擬器與 claim-mismatch
一律拒收並記錄理由。復現只在隔離環境進行，裁定分為 Full／Partial／
No target／Pending，`review_executed` 如實記錄。在野條目以 🔥 標記並附
patch／workaround／detection 三項緩解方案，無公開資料處明言缺項。
已知局限：復現覆蓋仍不完整（歷史快照見上文英文版，即時覆蓋見 stats.json）、EPSS 覆蓋不完整、單人策展，詳見上文英文版。
