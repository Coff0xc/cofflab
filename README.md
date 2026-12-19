**English** | [繁體中文](README.zh-TW.md)

# cofflab

![scope](https://img.shields.io/badge/scope-public%20PoC%20only-blue)

A curated collection of public PoCs for CVE and non-CVE vulnerabilities, maintained by Coff0xc. Each entry records the product, scores, and dates.

Only publicly available material is collected. For authorized security research and defense only.

The MIT license covers original curator documentation, metadata, templates, and tools. Third-party snapshots keep the licenses listed in NOTICE.

Ingestion threshold (2026-11-30): outside CISA KEV and confirmed in-the-wild exploitation, an entry needs a public PoC and CVSS 8.5 or above.

Entries marked 🔥 are confirmed exploited in the wild. Their entry pages carry patch, blocking, and detection guidance.

Entries marked 🦠 are malicious packages (embedded malicious code, CWE-506), tracked separately from vulnerabilities. No package code is collected or executed.

Entries marked 📄 carry advisory or report material only; no executable PoC code is collected for them. Unmarked entries include collected PoC code under their `sources/` directory.

Browse and filter the full catalog (category, CVSS, KEV, in-the-wild, malicious packages, PoC code availability, reproduction status): [coff0xc.github.io/cofflab](https://coff0xc.github.io/cofflab/)

---

<!-- ai-spotlight:start -->
## AI / Agent Security

206 curated entries cover LLM applications, MCP servers, and agent frameworks: prompt injection, tool poisoning, and agent exploitation surfaces, tracked as vulnerabilities and threats in their own right. Full list: [AI / LLM (206)](categories/ai.md).

Representative entries (confirmed in-the-wild and CISA KEV first):

- [CVE-2026-133968](entries/2026/130000/CVE-2026-133968) 🔥 — MONAI Label, 3.1 9.8 (MITRE)
- [CVE-2026-102895](entries/2026/100000/CVE-2026-102895) 🔥 — GPUStack, 3.1 9.8 (GHSA)
- [CVE-2026-42271](entries/2026/040000/CVE-2026-42271) 🔥 📄 — LiteLLM, 3.1 8.8 (GHSA); 4.0 8.7 (GHSA)
- [CVE-2026-40217](entries/2026/040000/CVE-2026-40217) 🔥 — BerriAI LiteLLM, 3.1 8.8 (upstream PoC README)
- [CVE-2026-144435](entries/2026/140000/CVE-2026-144435) 🔥 📄 — F5 AI Guardrails and F5 AI Red Team, 3.1 6.5 (F5); 4.0 8.5 (F5)
- [CVE-2026-77244](entries/2026/070000/CVE-2026-77244) 🔥 📄 — mcp-atlassian (HTTP transport), 3.1 10.0 (GHSA)
- [CVE-2026-41268](entries/2026/040000/CVE-2026-41268) 🔥 📄 — Flowise, 3.1 9.8 (NVD); 3.0 7.7 (GHSA)
- [CVE-2026-90898](entries/2026/090000/CVE-2026-90898) 🔥 📄 — Bifrost AI gateway, 3.1 9.8 (JFrog)
- [CVE-2023-43472](entries/2023/040000/CVE-2023-43472) 🔥 📄 — MLflow, 3.1 7.5 (NVD)
- [CVE-2024-2928](entries/2024/000000/CVE-2024-2928) 🔥 📄 — MLflow, 3.1 7.5 (NVD)
<!-- ai-spotlight:end -->

<!-- categories:start -->
## Categories

- [Web / CMS (762)](categories/web.md)
- [AI / LLM (206)](categories/ai.md)
- [Network & Security (653)](categories/net.md)
- [Runtime / Framework / Browser (669)](categories/runtime.md)
- [Database (67)](categories/db.md)
- [OS / System / DevOps (228)](categories/os.md)
<!-- categories:end -->

## Catalog

### Web / CMS (762)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-91618](entries/2026/090000/CVE-2026-91618) | Oracle Application Development Framework (ADF) | 3.1 9.1 (Oracle) | Oracle Application Development Framework (ADF) 12.2.1.4.0 | November 2026 Critical Patch Update |
| [CVE-2026-40128](entries/2026/040000/CVE-2026-40128) | SAP NetWeaver Application Server Java | 3.1 9.0 (SAP) | SAP NetWeaver Application Server Java (Web Container) | SAP Note 3727078 |
| [CVE-2026-61532](entries/2026/060000/CVE-2026-61532) | Chamilo LMS | 3.1 9.0 (GHSA) | Chamilo LMS <1.11.40 and <2.0.3 | 1.11.40 / 2.0.3 |
| [CVE-2026-123488](entries/2026/120000/CVE-2026-123488) | Craft CMS element search | 3.1 9.8 (GHSA / VulnCheck); 4.0 9.3 (GitHub Advisory Database) | 4.0.0–4.18.8 and 5.0.0–5.11.1 (MySQL/MariaDB, emulated PDO prepares) | 4.18.9 / 5.11.2 |
| [CVE-2026-129448](entries/2026/120000/CVE-2026-129448) 🔥 | Apache Roller XML-RPC | 3.1 9.8 (Apache) | Roller 4.0.0–6.1.4 (CVE-2026-82384 lists 6.1.5 only; same bug) | 6.1.6 |
| [CVE-2026-90817](entries/2026/090000/CVE-2026-90817) 🔥 | Vanderbilt REDCap | 3.1 9.8 (Securifera) | REDCap 13.3.0+ before 16.0.49 LTS / 17.3.10 LTS / 17.4.4 | 16.0.49 LTS / 17.3.10 LTS / 17.4.4 |
| [CVE-2026-123751](entries/2026/120000/CVE-2026-123751) | WP Duplicate | 3.1 9.8 (CISA-ADP) | WP Duplicate through 1.1.11 | unknown |
| [CVE-2026-126473](entries/2026/120000/CVE-2026-126473) | OpenEMR | 4.0 9.3 (VulnCheck); 3.1 9.1 (VulnCheck) | OpenEMR < 8.4.0 (8.3.0 tested) | 8.4.0 |
| [CVE-2026-111559](entries/2026/110000/CVE-2026-111559) 📄 | Batflat CMS | 4.0 9.3 (CERT.pl) | Batflat CMS 1.2.0–1.3.7 | none (project unmaintained) |
| [CVE-2026-126173](entries/2026/120000/CVE-2026-126173) | AutomatorWP Pro Webhooks | 3.1 9.8 (Wordfence) | AutomatorWP Pro Webhooks <= 1.4.4 | 1.4.5 |
| [CVE-2026-48356](entries/2026/040000/CVE-2026-48356) | Adobe Commerce / Magento | 3.1 9.3 (Adobe) | Adobe Commerce / Magento Open Source 2.4.4-2.4.9 | 2.4.9-p2 |
| [CVE-2026-119977](entries/2026/110000/CVE-2026-119977) 🔥 📄 | WordPress Core | 3.1 8.1 (Wordfence) | WordPress Core 4.7.0-7.1.3 | 7.1.4 |
| [CVE-2026-110447](entries/2026/110000/CVE-2026-110447) | Collabora Online CODE Server | 3.1 9.8 (NVD); 4.0 9.2 (MITRE) | Collabora Online Built-in CODE Server (richdocumentscode) before 26.4.303 | 26.4.303 |
| [CVE-2026-48907](entries/2026/040000/CVE-2026-48907) | Joomla! JCE | 3.1 9.8 (NVD); 4.0 10.0 (Joomla) | Joomla! JCE extension < 2.9.99.5 | 2.9.99.5 |
| [CVE-2026-125423](entries/2026/120000/CVE-2026-125423) | Gitea auto-init | 3.1 8.8 (NVD); 3.1 8.5 (GHSA) | Gitea before 28.4.0 (auto_init=true, Default README template) | 28.4.0 |
| [CVE-2026-63219](entries/2026/060000/CVE-2026-63219) | GeoNetwork | 3.1 8.6 (GHSA) | GeoNetwork before 4.4.12 / 4.2.17 | 4.4.12 / 4.2.17 |
| [CVE-2026-58400](entries/2026/050000/CVE-2026-58400) | GeoNetwork | 3.1 9.1 (GHSA) | GeoNetwork before 4.4.12 / 4.2.17 | 4.4.12 / 4.2.17 |
| [CVE-2026-128046](entries/2026/120000/CVE-2026-128046) | OpenMage LTS | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenMage magento-lts 20.17.0 before 20.18.2 and 21.0.0-beta1 before 21.0.0-beta3 | 20.18.2 / 21.0.0-beta3 |
| [CVE-2026-69157](entries/2026/060000/CVE-2026-69157) | atomic-server | 3.1 9.8 (GHSA) | atomic-server 0.29.0-0.40.1 (GHSA; NVD says to 0.40.2) |  |
| [CVE-2026-130648](entries/2026/130000/CVE-2026-130648) | WWBN AVideo | 3.1 8.7 (GHSA); 4.0 9.3 (NVD) | WWBN AVideo from 6.5 (GHSA; no fixed version listed) |  |
| [CVE-2026-69158](entries/2026/060000/CVE-2026-69158) | atomic-server | 3.1 8.6 (GHSA) | atomic-server <= 0.40.1 |  |
| [CVE-2026-69156](entries/2026/060000/CVE-2026-69156) | atomic-server | 3.1 8.1 (GHSA) | atomic-server 0.30.0-0.40.1 |  |
| [CVE-2026-100397](entries/2026/100000/CVE-2026-100397) | Rucio | 3.1 9.8 (GHSA) | Rucio server < 36.4.1 (per PoC; GHSA lists branch fixes 35.9.1 / 38.6.1 / 40.4.2 / 41.1.1) | 36.4.1 (per PoC); GHSA branches 35.9.1 / 38.6.1 / 40.4.2 / 41.1.1 |
| [CVE-2026-126967](entries/2026/120000/CVE-2026-126967) | SmarterMail | 3.0 8.8 (GHSA) | SmarterMail all builds < 9735 | Build 9735 |
| [CVE-2026-71481](entries/2026/070000/CVE-2026-71481) | altcha | 3.1 7.5 (GHSA) | altcha-org/altcha (Composer) >= 2.0.0, < 2.0.3 (GHSA; PoC claims altcha-lib <= 0.5.x) | 2.0.3 (GHSA); v0.6.0 (per PoC) |
| [CVE-2026-1492](entries/2026/000000/CVE-2026-1492) | User Registration & Membership | 3.1 9.8 (Wordfence) | User Registration & Membership ≤ 5.1.2 | 5.1.3 |
| [CVE-2026-129493](entries/2026/120000/CVE-2026-129493) | Bolo (bolo-solo) | 4.0 8.7 (VulnCheck) | Bolo (bolo-solo) 1.7–2.6.4 | none (unfixed upstream) |
| [CVE-2026-129494](entries/2026/120000/CVE-2026-129494) | CloudPaste | 4.0 8.7 (VulnCheck) | CloudPaste 1.1.0–1.9.1 | none (unfixed upstream) |
| [CVE-2026-129492](entries/2026/120000/CVE-2026-129492) | Bolo (bolo-solo) | 4.0 5.3 (VulnCheck) | Bolo (bolo-solo) 1.7–2.6.4 | none (unfixed upstream) |
| [CVE-2026-129491](entries/2026/120000/CVE-2026-129491) | forum-java | 4.0 5.1 (VulnCheck) | forum-java 20f7e68–63152c4 | none (unfixed upstream) |
| [CVE-2026-130354](entries/2026/130000/CVE-2026-130354) | phpMyFAQ | 4.0 6.9 (VulnCheck) | phpMyFAQ 4.1.0–4.1.11 | 4.1.12 |
| [CVE-2026-130347](entries/2026/130000/CVE-2026-130347) | phpMyFAQ | 4.0 6.3 (VulnCheck) | phpMyFAQ before 4.1.12 (4.2.0-alpha before 4.2.0-RC.2) | 4.1.12 / 4.2.0-RC.2 |
| [CVE-2026-110960](entries/2026/110000/CVE-2026-110960) | Auth Armor | 3.1 9.8 (GHSA) | Auth Armor ≤ 1.0.3 | unknown |
| [CVE-2026-126269](entries/2026/120000/CVE-2026-126269) | NocoDB | 4.0 9.3 (VulnCheck); 3.1 8.7 (VulnCheck) | NocoDB < 2026.09.0 | 2026.09.0 |
| [CVE-2026-126274](entries/2026/120000/CVE-2026-126274) | NocoDB | 4.0 9.3 (VulnCheck); 3.1 8.7 (VulnCheck) | NocoDB < 2026.08.1 | 2026.08.1 |
| [CVE-2026-126273](entries/2026/120000/CVE-2026-126273) | NocoDB | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | NocoDB < 2026.09.0 | 2026.09.0 |
| [CVE-2026-126937](entries/2026/120000/CVE-2026-126937) | Zipline | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | Zipline ≤ 4.6.4 | 4.6.5 |
| [CVE-2026-124020](entries/2026/120000/CVE-2026-124020) | Control Web Panel | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | CWP < 1.30.6 (CWP and CWPpro) | 1.30.6 |
| [CVE-2026-119258](entries/2026/110000/CVE-2026-119258) | Swipe WordPress plugin | 3.1 8.1 (GHSA) | Swipe WordPress plugin <= 1.4 | no vendor patch at disclosure |
| [CVE-2026-100105](entries/2026/100000/CVE-2026-100105) | Grafana | 3.1 7.7 (GHSA) | Grafana 12.4.0–12.4.13, 13.0.0–13.0.11, 13.1.0–13.1.8, 13.2.0–13.2.4 | 12.4.14 / 13.0.12 / 13.1.9 / 13.2.5 |
| [CVE-2026-129357](entries/2026/120000/CVE-2026-129357) | Magma NMS | 4.0 2.1 (VulnDB); 3.1 6.3 (VulnDB) | Magma <= 1.9.0 | no upstream fix (synthetic remediation in lab) |
| [CVE-2026-131850](entries/2026/130000/CVE-2026-131850) | ILIAS | 4.0 8.6 (VulnCheck) | ILIAS 11.0 - 11.5.x | 11.6 |
| [CVE-2026-13447](entries/2026/010000/CVE-2026-13447) | MStore API | 3.1 9.8 (Wordfence) | MStore API <= 4.20.0 (lab 4.18.4) | 4.21.1 |
| [CVE-2026-13355](entries/2026/010000/CVE-2026-13355) 🔥 | Meta Box AIO | 3.1 9.8 (Wordfence) | Meta Box AIO <= 3.11.0; MB Frontend Submission <= 4.6.0; MB User Profile <= 2.6.0（須同時運行後兩者，含經 Meta Box AIO 捆綁） | Meta Box AIO 3.12.0; MB Frontend Submission 4.6.1; MB User Profile 2.7.0 |
| [CVE-2026-1357](entries/2026/000000/CVE-2026-1357) | WPvivid Backup & Migration | 3.1 9.8 (Wordfence) | WPvivid Backup & Migration <= 0.9.123 | 0.9.124 |
| [CVE-2026-133117](entries/2026/130000/CVE-2026-133117) | Product Feed for WooCommerce | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | WebToffee Product Feed before 2.4.4 | 2.4.4 |
| [CVE-2026-133092](entries/2026/130000/CVE-2026-133092) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133086](entries/2026/130000/CVE-2026-133086) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133087](entries/2026/130000/CVE-2026-133087) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133172](entries/2026/130000/CVE-2026-133172) | cozy-stack | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | cozy-stack before 1.6.69 | 1.6.69 |
| [CVE-2026-133234](entries/2026/130000/CVE-2026-133234) | stoatchat | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | stoatchat before 0.16.5 | 0.16.5 |
| [CVE-2026-133235](entries/2026/130000/CVE-2026-133235) | Tandoor Recipes | 4.0 8.3 (VulnCheck); 3.1 7.7 (VulnCheck) | Tandoor Recipes before 2.7.4 | 2.7.4 |
| [CVE-2026-133173](entries/2026/130000/CVE-2026-133173) | WatchAlert | 4.0 7.1 (VulnCheck); 3.1 6.5 (VulnCheck) | WatchAlert 2.0.0 through 3.9.20 | 3.9.21 |
| [CVE-2026-133113](entries/2026/130000/CVE-2026-133113) | Gogs | 4.0 7.1 (VulnCheck); 3.1 6.5 (VulnCheck) | Gogs through 0.14.4 | 0.14.5 |
| [CVE-2026-133114](entries/2026/130000/CVE-2026-133114) | WooCommerce Side Cart | 4.0 5.3 (VulnCheck); 3.1 4.3 (VulnCheck) | Caddy WooCommerce Side Cart 3.0.0 before 3.2.1 | 3.2.1 |
| [CVE-2026-133080](entries/2026/130000/CVE-2026-133080) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133015](entries/2026/130000/CVE-2026-133015) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-133016](entries/2026/130000/CVE-2026-133016) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-133018](entries/2026/130000/CVE-2026-133018) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-133019](entries/2026/130000/CVE-2026-133019) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-133027](entries/2026/130000/CVE-2026-133027) | TeamCity | 3.1 8.8 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-133089](entries/2026/130000/CVE-2026-133089) | TeamCity | 3.1 8.1 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-22309](entries/2026/020000/CVE-2026-22309) | JTL-Shop | 3.1 9.3 (JTL); 4.0 8.6 (JTL) | JTL-Shop 5.6.0-5.8.3 | 5.8.4 / 5.7.6 / 5.6.6 (2026-11-12) |
| [CVE-2026-91115](entries/2026/090000/CVE-2026-91115) | silverstripe-framework | 3.1 8.8 (GHSA) | Silverstripe Framework 6.0.0-6.2.12 | 6.2.13 |
| [CVE-2026-133095](entries/2026/130000/CVE-2026-133095) | TeamCity | 3.1 8.1 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133017](entries/2026/130000/CVE-2026-133017) | TeamCity | 3.1 8.0 (JetBrains) | JetBrains TeamCity before 2026.2.1, 2026.1.5 | 2026.2.1 / 2026.1.5 |
| [CVE-2026-72898](entries/2026/070000/CVE-2026-72898) | Metabase | 3.1 10.0 (GHSA); 4.0 10.0 (GHSA) | Metabase 58.0-<58.24, 59.0-<59.21, 60.0-<60.17, 61.0-<61.11, 62.0-<62.9, 63.0-<63.5 | 58.24 / 59.21 / 60.17 / 61.11 / 62.9 / 63.5 |
| [CVE-2026-21962](entries/2026/020000/CVE-2026-21962) | Oracle HTTP Server | 3.1 10.0 (Oracle) | Oracle HTTP Server 12.2.1.4.0, 14.1.1.0.0, 14.1.2.0.0 | Oracle Critical Patch Update January 2026 |
| [CVE-2026-105899](entries/2026/100000/CVE-2026-105899) | ColdFusion | 3.1 10.0 (Adobe) | Adobe ColdFusion 2025 before Update 14, 2023 before Update 26 | 2025 Update 14 / 2023 Update 26 (APSB26-144) |
| [CVE-2026-133083](entries/2026/130000/CVE-2026-133083) | TeamCity | 3.1 8.0 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-133091](entries/2026/130000/CVE-2026-133091) | TeamCity | 3.1 8.0 (JetBrains) | JetBrains TeamCity before 2026.2.2, 2026.1.6 | 2026.2.2 / 2026.1.6 |
| [CVE-2026-22310](entries/2026/020000/CVE-2026-22310) | JTL-Shop | 3.1 8.0 (JTL); 4.0 7.6 (JTL) | JTL-Shop 5.5.0-5.8.3 | 5.8.4 / 5.7.6 / 5.6.6 / 5.5.5 (2026-11-11) |
| [CVE-2026-106622](entries/2026/100000/CVE-2026-106622) | ColdFusion | 3.1 10.0 (Adobe) | Adobe ColdFusion 2025 before Update 14, 2023 before Update 26 | 2025 Update 14 / 2023 Update 26 (APSB26-144) |
| [CVE-2026-106624](entries/2026/100000/CVE-2026-106624) | ColdFusion | 3.1 10.0 (Adobe) | Adobe ColdFusion 2025 before Update 14, 2023 before Update 26 | 2025 Update 14 / 2023 Update 26 (APSB26-144) |
| [CVE-2026-22308](entries/2026/020000/CVE-2026-22308) | JTL-Shop | 3.1 9.3 (ENISA); 4.0 8.6 (ENISA) | JTL-Shop 5.0.0-5.8.3 | 5.8.4 / 5.7.6 / 5.6.6 / 5.5.5 (JTL advisory 2026-11-12) |
| [CVE-2026-130158](entries/2026/130000/CVE-2026-130158) | RepoManager | 3.1 9.0 (GitHub) | RepoManager <5.13.3 | 5.13.3 |
| [CVE-2026-130236](entries/2026/130000/CVE-2026-130236) | Auth0 Authorization Extension | 3.1 8.5 (Okta) | Auth0 Authorization Extension <2.13 | 2.13 |
| [CVE-2026-129048](entries/2026/120000/CVE-2026-129048) | WP Photo Album Plus | 3.1 9.9 (Patchstack) | WP Photo Album Plus <=9.3.06.003 | 9.3.07.001 |
| [CVE-2026-14492](entries/2026/010000/CVE-2026-14492) | WP Duplicate – WordPress Migration Plugin | 3.1 9.8 (Wordfence) | WP Duplicate <=1.1.11 | No known patch |
| [CVE-2026-130754](entries/2026/130000/CVE-2026-130754) | LaraDashboard | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | LaraDashboard <=1.5.4 | No fix released (latest 1.5.4) |
| [CVE-2023-54422](entries/2023/050000/CVE-2023-54422) | iDocView | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | iDocView <13.10.1_20231115 | 13.10.1_20231115 |
| [CVE-2023-54419](entries/2023/050000/CVE-2023-54419) | nginxWebUI | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | nginxWebUI 3.0.0-3.5.7 | 3.5.8 |
| [CVE-2022-51027](entries/2022/050000/CVE-2022-51027) | MeterSphere | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | MeterSphere 1.13.0-1.14.6 / 1.15.0-1.16.3 | 1.14.7 / 1.16.4 |
| [CVE-2021-48025](entries/2021/040000/CVE-2021-48025) | OpenSNS | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | OpenSNS 3.2.1 | No known patch |
| [CVE-2021-48023](entries/2021/040000/CVE-2021-48023) | Weaver E-cology | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Weaver E-cology 9.0 | No known patch |
| [CVE-2018-25443](entries/2018/020000/CVE-2018-25443) | Baidu UEditor | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Baidu UEditor 1.4.0-1.4.3.3 | No known patch |
| [CVE-2026-114516](entries/2026/110000/CVE-2026-114516) | Etherpad | 3.1 9.8 (GHSA) | Etherpad 1.8.14-3.3.2 | 3.3.3 |
| [CVE-2026-77369](entries/2026/070000/CVE-2026-77369) | Daptin | 3.1 9.6 (GHSA) | Daptin 0.11.4-0.12.29 | 0.12.30 |
| [CVE-2026-71499](entries/2026/070000/CVE-2026-71499) | cf-manager | 3.1 10 (GHSA) | cf-manager <1.1.2 | 1.1.2 |
| [CVE-2026-77367](entries/2026/070000/CVE-2026-77367) | Daptin | 3.1 9.4 (GHSA) | Daptin <0.12.30 | 0.12.30 |
| [CVE-2026-123058](entries/2026/120000/CVE-2026-123058) | JTL-Shop | 4.0 9.2 (ENISA); 3.1 9 (ENISA) | JTL-Shop 5.5.0-5.5.4 / 5.6.0-5.6.5 / 5.7.0-5.7.5 / 5.8.0-5.8.3 | 5.5.5 / 5.6.6 / 5.7.6 / 5.8.4 |
| [CVE-2026-110009](entries/2026/110000/CVE-2026-110009) | Unzer Payments | 3.1 9.8 (Wordfence) | Unzer Payments <=2.2.1 | 無已知補丁（Wordfence 2026-11-18：Patched? No） |
| [CVE-2026-110811](entries/2026/110000/CVE-2026-110811) | Trust Payments Gateway for WooCommerce (JavaScript Library) | 3.1 9.8 (Wordfence) | Trust Payments Gateway for WooCommerce (JavaScript Library) <=1.3.8 | 無已知補丁（Wordfence 2026-11-18：Patched? No） |
| [CVE-2026-124990](entries/2026/120000/CVE-2026-124990) | Masteriyo LMS – LMS Course Builder, Quizzes & Certificates | 3.1 9.8 (Wordfence) | Masteriyo LMS <=3.5.1 | 3.5.2 |
| [CVE-2026-130735](entries/2026/130000/CVE-2026-130735) | Grav | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Grav 2.0.0 to <2.2.18 | 2.2.18 |
| [CVE-2026-55506](entries/2026/050000/CVE-2026-55506) | Wavelog | 3.1 9.6 (GHSA) | Wavelog <2.5 | 2.5 |
| [CVE-2026-130156](entries/2026/130000/CVE-2026-130156) | Bazarr | 3.1 9.4 (GHSA) | Bazarr <1.6.3-beta.11 | 1.6.3-beta.11 |
| [CVE-2026-55508](entries/2026/050000/CVE-2026-55508) | Wavelog | 3.1 9.4 (GHSA) | Wavelog <2.5 | 2.5 |
| [CVE-2026-130160](entries/2026/130000/CVE-2026-130160) | RepoManager | 3.1 8.8 (GHSA) | RepoManager <5.13.3 | 5.13.3 |
| [CVE-2026-132906](entries/2026/130000/CVE-2026-132906) | TeamCity | 3.1 8.8 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-132909](entries/2026/130000/CVE-2026-132909) | TeamCity | 3.1 8.8 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-132917](entries/2026/130000/CVE-2026-132917) | TeamCity | 3.1 8.8 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-133476](entries/2026/130000/CVE-2026-133476) | Dolibarr | 3.1 8.8 (MITRE) | Dolibarr <24.0.3 | 24.0.3 |
| [CVE-2026-125061](entries/2026/120000/CVE-2026-125061) | JTL PayPal Checkout plugin | 4.0 8.5 (JTL); 3.1 8.7 (JTL) | JTL PayPal Checkout plugin 1.2.0–2.3.1 | 2.3.2 / 2.2.2 |
| [CVE-2026-122676](entries/2026/120000/CVE-2026-122676) | PublishPress Authors | 3.1 8.5 (Patchstack) | PublishPress Authors <=4.18.0 | 4.20.0 |
| [CVE-2026-132913](entries/2026/130000/CVE-2026-132913) | TeamCity | 3.1 8.4 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-103035](entries/2026/100000/CVE-2026-103035) | TeamPass | 3.1 8.3 (GHSA) | TeamPass <3.2.1.2 | 3.2.1.2 |
| [CVE-2026-125060](entries/2026/120000/CVE-2026-125060) | JTL-Shop | 4.0 8.8 (JTL); 3.1 8.2 (JTL) | JTL-Shop 5.2.0–5.8.3 | 5.8.4 / 5.7.6 / 5.6.6 / 5.5.5 |
| [CVE-2026-59988](entries/2026/050000/CVE-2026-59988) | django-docutils | 3.1 8.2 (GHSA) | django-docutils <0.30.0 | 0.30.0 |
| [CVE-2026-103026](entries/2026/100000/CVE-2026-103026) | Paymenter | 3.1 8.1 (GHSA) | Paymenter <1.5.7 | 1.5.7 |
| [CVE-2026-132892](entries/2026/130000/CVE-2026-132892) | TeamCity | 3.1 8.1 (JetBrains) | TeamCity <2026.2 | 2026.2 |
| [CVE-2026-132907](entries/2026/130000/CVE-2026-132907) | TeamCity | 3.1 8.1 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-129056](entries/2026/120000/CVE-2026-129056) | Authorizer | 3.1 9.8 (Patchstack) | Authorizer <3.17.2 | 3.17.2 |
| [CVE-2026-89095](entries/2026/080000/CVE-2026-89095) | Shortcodes and extra features for Phlox theme | 3.1 8.1 (Wordfence) | Shortcodes and extra features for Phlox theme <=2.17.22 | 2.17.24 |
| [CVE-2026-120556](entries/2026/120000/CVE-2026-120556) | Toocheke Companion | 3.1 8.1 (Wordfence) | Toocheke Companion <=2.38 | 2.39 |
| [CVE-2026-131795](entries/2026/130000/CVE-2026-131795) | Aora | 3.1 8.1 (Patchstack) | Aora <=1.3.5 | 1.3.24 |
| [CVE-2026-132903](entries/2026/130000/CVE-2026-132903) | TeamCity | 3.1 8.1 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-109555](entries/2026/100000/CVE-2026-109555) | WP STAGING / WP STAGING Pro | 3.1 8.0 (Wordfence) | WP STAGING <=4.17.0 / WP STAGING Pro <=6.17.0 | 4.18.0 / 6.18.0 |
| [CVE-2026-132914](entries/2026/130000/CVE-2026-132914) | TeamCity | 3.1 8.0 (JetBrains) | TeamCity <2026.2 / <2026.1.4 / <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-133500](entries/2026/130000/CVE-2026-133500) | Gladys Assistant | 4.0 8.5 (VulDB); 3.1 9.1 (VulDB) | Gladys Assistant <=4.71.0 | 4.72.0 |
| [CVE-2026-133501](entries/2026/130000/CVE-2026-133501) | Gladys Assistant | 4.0 8.5 (VulDB); 3.1 9.0 (VulDB) | Gladys Assistant <=4.71.0 | 4.72.0 |
| [CVE-2026-128915](entries/2026/120000/CVE-2026-128915) | InstaWP Connect | 3.1 8.5 (Patchstack) | InstaWP Connect <=0.1.4.4 | 0.1.4.5 |
| [CVE-2026-130010](entries/2026/130000/CVE-2026-130010) | Chatterbug Forms | 3.1 8.1 (Wordfence) | Chatterbug Forms <=1.1 | 1.2 |
| [CVE-2026-120681](entries/2026/120000/CVE-2026-120681) | Mang Board | 3.1 9.1 (Wordfence) | Mang Board <=2.4.7 | 2.4.8 |
| [CVE-2026-125085](entries/2026/120000/CVE-2026-125085) | Nexter Extension | 3.1 8.8 (Wordfence) | Nexter Extension <=4.9.0 | 4.9.1 |
| [CVE-2026-118522](entries/2026/110000/CVE-2026-118522) | Video & Photo Gallery for Ultimate Member | 3.1 8.1 (Wordfence) | Video & Photo Gallery for Ultimate Member <=1.1.4 | 1.1.5 |
| [CVE-2026-126716](entries/2026/120000/CVE-2026-126716) | Mega Forms | 3.1 8.1 (Wordfence) | Mega Forms <=1.7.9 | 1.8.0 |
| [CVE-2026-129073](entries/2026/120000/CVE-2026-129073) | miniorange-otp-verification | 3.1 9.8 (Patchstack) | miniorange-otp-verification <=5.6.1 | 5.6.2 |
| [CVE-2026-15826](entries/2026/010000/CVE-2026-15826) | User Profile Builder | 3.1 9.8 (Wordfence) | User Profile Builder <=3.16.4 | 3.16.5 |
| [CVE-2026-129039](entries/2026/120000/CVE-2026-129039) | Newsletters | 3.1 9.8 (Patchstack) | Newsletters <= 4.18.2 | 4.18.3 |
| [CVE-2026-129043](entries/2026/120000/CVE-2026-129043) | Newsletters | 3.1 9.3 (Patchstack) | Newsletters <= 4.18.2 | 4.18.3 |
| [CVE-2026-14914](entries/2026/010000/CVE-2026-14914) | Tegsoft Contact Center | 3.1 10.0 (USOM) | Tegsoft Contact Center before latest-202611161510 | latest-202611161510 |
| [CVE-2026-80188](entries/2026/080000/CVE-2026-80188) | BuddyBoss Addons | 3.1 9.8 (Wordfence) | BuddyBoss Addons <= 1.2.1 | 1.2.2 |
| [CVE-2025-42884](entries/2025/040000/CVE-2025-42884) 🔥 📄 | SAP NetWeaver Enterprise Portal | 3.1 6.5 (SAP) | SAP NetWeaver Enterprise Portal EP-BASIS 7.50 / EP-RUNTIME 7.50 | Per SAP Note 3660969 |
| [CVE-2026-128049](entries/2026/120000/CVE-2026-128049) | OpenMage Magento LTS | 4.0 9.4 (VulnCheck); 3.1 9.0 (VulnCheck) | OpenMage Magento LTS before 20.18.2; 21.0.0-beta1 before 21.0.0-beta3 | 20.18.2 / 21.0.0-beta3 |
| [CVE-2026-126380](entries/2026/120000/CVE-2026-126380) | Vvveb CMS | 4.0 9.4 (VulnCheck); 3.1 9.1 (VulnCheck) | Vvveb before 1.0.9.0 | 1.0.9.0 |
| [CVE-2026-94565](entries/2026/090000/CVE-2026-94565) | NukeViet CMS | 3.1 9.3 (GHSA) | NukeViet CMS 3.x through 4.6.01 (Contact module) | 4.6.01 |
| [CVE-2026-94567](entries/2026/090000/CVE-2026-94567) | NukeViet CMS | 3.1 9.3 (GHSA) | NukeViet CMS before 4.5.12 and 4.6.02 (SVG upload) | 4.5.12 / 4.6.02 |
| [CVE-2026-94598](entries/2026/090000/CVE-2026-94598) | NukeViet CMS | 3.1 8.2 (GHSA) | NukeViet CMS 4.5.08 through 4.5.12 and 4.6.02 (iframe srcdoc) | 4.5.12 / 4.6.02 |
| [CVE-2026-54064](entries/2026/050000/CVE-2026-54064) | NukeViet CMS | 3.1 8.7 (GHSA) | NukeViet CMS before 4.5.09 (news posting) | 4.5.09 |
| [CVE-2026-54065](entries/2026/050000/CVE-2026-54065) | NukeViet CMS | 3.1 8.7 (GHSA) | NukeViet CMS before 4.5.09 (comment admin edit) | 4.5.09 |
| [CVE-2026-77326](entries/2026/070000/CVE-2026-77326) | MapServer | 3.1 8.6 (GHSA) | MapServer 8.2.0 through 8.6.5 (WMS GetLegendGraphic) | 8.6.5 |
| [CVE-2026-94564](entries/2026/090000/CVE-2026-94564) | NukeViet CMS | 3.1 8.2 (GHSA) | NukeViet CMS before 4.6.01 (Contact module) | 4.6.01 |
| [CVE-2026-133874](entries/2026/130000/CVE-2026-133874) | Iceburg CRM | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Iceburg CRM through 5.0.0 | No known patch |
| [CVE-2026-120539](entries/2026/120000/CVE-2026-120539) | Restrictions for BuddyPress | 3.1 9.8 (NVD) | <= 1.5.4 (requires BuddyPress and Paid Memberships Pro both active) | 1.5.5 |
| [CVE-2026-3300](entries/2026/000000/CVE-2026-3300) | Everest Forms Pro | 3.1 9.8 (NVD) | <= 1.9.12 (requires Calculation Addon / Complex Calculation enabled) |  |
| [CVE-2026-131754](entries/2026/130000/CVE-2026-131754) | APCu Manager | 3.1 9.8 (NVD) | APCu Manager through 4.6.1 |  |
| [CVE-2026-131782](entries/2026/130000/CVE-2026-131782) | Simple Shopping Cart | 3.1 9.8 (NVD) | Simple Shopping Cart through 5.3.3 |  |
| [CVE-2026-129175](entries/2026/120000/CVE-2026-129175) | Unstable Slope Management Program | 3.1 9.8 (CISA); 4.0 9.3 (CISA) | Unstable Slope Management Program (version not specified in NVD/GHSA) | Fixed on or around 2026-10-19 (per NVD) |
| [CVE-2026-132165](entries/2026/130000/CVE-2026-132165) 🔥 | Drupal core | 3.1 9.8 (NVD) | Drupal core <10.6.22, 11.0.0-11.3.21, 11.4.0-11.4.12 | 10.6.22 / 11.3.22 / 11.4.13 |
| [CVE-2026-125294](entries/2026/120000/CVE-2026-125294) | Nexter Blocks Pro | 3.1 9.8 (Wordfence) | Nexter Blocks Pro up to and including 5.0.10 |  |
| [CVE-2026-134433](entries/2026/130000/CVE-2026-134433) | Frappe ERPNext | 4.0 8.4 (VulnCheck); 3.1 8.5 (VulnCheck) | ERPNext before 15.124.2 and 16.x before 16.53.0 | 15.124.2 / 16.53.0 |
| [CVE-2026-134448](entries/2026/130000/CVE-2026-134448) | Dockhand | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Dockhand 1.0.7 before 1.0.57 | 1.0.57 |
| [CVE-2026-134451](entries/2026/130000/CVE-2026-134451) | Dockhand | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Dockhand before 1.0.57 | 1.0.57 |
| [CVE-2026-134452](entries/2026/130000/CVE-2026-134452) | Dockhand | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Dockhand before 1.0.57 | 1.0.57 |
| [CVE-2026-134258](entries/2026/130000/CVE-2026-134258) | Admidio | 4.0 9.3 (VulnCheck); 3.1 8.7 (VulnCheck) | Admidio 5.0.0 before 5.0.18 | 5.0.18 |
| [CVE-2026-134262](entries/2026/130000/CVE-2026-134262) | Admidio | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Admidio 5.0.0 before 5.0.18 | 5.0.18 |
| [CVE-2026-134250](entries/2026/130000/CVE-2026-134250) | Grav Form plugin | 4.0 8.8 (VulnCheck); 3.1 8.0 (VulnCheck) | Grav Form plugin 1.1.0 before 9.1.40 | 9.1.40 |
| [CVE-2026-134253](entries/2026/130000/CVE-2026-134253) | Grav API plugin | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Grav API plugin 1.0.0 before 1.1.4 | 1.1.4 |
| [CVE-2026-134282](entries/2026/130000/CVE-2026-134282) | Vikunja | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Vikunja 0.14.0 before 2.8.0 | 2.8.0 |
| [CVE-2026-134316](entries/2026/130000/CVE-2026-134316) | @better-auth/electron | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 1.5.0-beta.12 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 | 1.7.16 / 1.8.0-beta.5 |
| [CVE-2026-134322](entries/2026/130000/CVE-2026-134322) | better-auth | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 0.4.12-beta.7 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 | 1.7.16 / 1.8.0-beta.5 |
| [CVE-2026-134654](entries/2026/130000/CVE-2026-134654) | Mailflare | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Mailflare before 48957fb | 48957fb |
| [CVE-2026-129024](entries/2026/120000/CVE-2026-129024) | Everest Forms | 3.1 8.6 (Patchstack) | Everest Forms through 3.6.4 |  |
| [CVE-2026-131701](entries/2026/130000/CVE-2026-131701) | WP Media Folder | 3.1 8.5 (Patchstack) | WP Media Folder through 6.2.8 |  |
| [CVE-2026-131705](entries/2026/130000/CVE-2026-131705) | ProfileGrid | 3.1 8.5 (Patchstack) | ProfileGrid through 6.0.0.6 |  |
| [CVE-2026-131707](entries/2026/130000/CVE-2026-131707) | ProfileGrid | 3.1 8.8 (Patchstack) | ProfileGrid through 6.0.0.6 |  |
| [CVE-2026-131750](entries/2026/130000/CVE-2026-131750) | Everest Forms | 3.1 8.6 (Patchstack) | Everest Forms through 3.6.4 |  |
| [CVE-2026-134804](entries/2026/130000/CVE-2026-134804) | Portainer | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | Portainer 2.39.0 before 2.39.9, 2.40.0 before 2.45.4, 3.0.0 before 3.1.0 | 2.39.9 / 2.45.4 / 3.1.0 |
| [CVE-2026-134836](entries/2026/130000/CVE-2026-134836) | Dashy | 3.1 8.1 (VulnCheck); 4.0 8.6 (VulnCheck) | Dashy 4.0.0 before 4.9.12 | 4.9.12 |
| [CVE-2026-135157](entries/2026/130000/CVE-2026-135157) | Future AGI | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Future AGI before 1.51.0 | 1.51.0 |
| [CVE-2026-135161](entries/2026/130000/CVE-2026-135161) | Interstellar | 4.0 9.2 (VulnCheck); 3.1 8.6 (VulnCheck) | Interstellar before 6.3.0 | 6.3.0 |
| [CVE-2026-135164](entries/2026/130000/CVE-2026-135164) | Formance Ledger | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Formance Ledger 2.2.0-beta.3 before 2.4.18 | 2.4.18 |
| [CVE-2026-135208](entries/2026/130000/CVE-2026-135208) | Kerberos Agent | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Kerberos Agent before 3.14.4 | 3.14.4 |
| [CVE-2026-135174](entries/2026/130000/CVE-2026-135174) | Softaculous Virtualizor | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Softaculous Virtualizor before 3.2.9 | 3.2.9 |
| [CVE-2026-133469](entries/2026/130000/CVE-2026-133469) | Xen Orchestra | 3.1 9.8 (GHSA) | Xen Orchestra before 6.9.2 / 6.10.1 | 6.9.2 / 6.10.1 |
| [CVE-2026-135429](entries/2026/130000/CVE-2026-135429) | Tabbycat | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | Tabbycat 2.9.0 through 2.12.1 |  |
| [CVE-2026-135436](entries/2026/130000/CVE-2026-135436) | KindleEar | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | KindleEar 3.0.0 through 3.5.3 |  |
| [CVE-2026-95793](entries/2026/090000/CVE-2026-95793) | HPE Morpheus Manager | 3.1 8.8 (HPE) | HPE Morpheus Software 9.1.0-2 and earlier, 9.0.2-3 and earlier, 8.1.2-2 and earlier | 9.1.0-3 / 9.0.2-4 / 8.1.2-3 |
| [CVE-2026-41940](entries/2026/040000/CVE-2026-41940) | cPanel & WHM | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | cPanel & WHM < 11.136.0.5 | 11.136.0.5 |
| [CVE-2026-60137](entries/2026/060000/CVE-2026-60137) | WordPress | 3.1 5.9 (WPScan) | WordPress 6.8.0-6.8.5 (SQL injection); 6.9.x / 7.0.x reachable unauthenticated only via CVE-2026-63030 | 6.8.6 / 6.9.5 / 7.0.2 |
| [CVE-2026-63030](entries/2026/060000/CVE-2026-63030) | WordPress | 3.1 9.8 (WPScan) | WordPress 6.9.0-6.9.4 and 7.0.0-7.0.1 | 6.9.5 / 7.0.2 |
| [CVE-2026-109490](entries/2026/100000/CVE-2026-109490) | Authentication Methods Portal Extension | 3.1 9.3 (Microsoft) | Authentication Methods Portal Extension |  |
| [CVE-2026-113824](entries/2026/110000/CVE-2026-113824) | Microsoft Clarity | 3.1 9.1 (Microsoft) | Microsoft Clarity |  |
| [CVE-2026-135202](entries/2026/130000/CVE-2026-135202) 🦠 | WP connect WordPress plugins | 3.1 9.8 (Wordfence) | WP connect 插件所列版本：Orders Sync to Airtable for WooCommerce、Add-On for Contact Form 7 to Notion、WP Sync for Notion、Add-On for Contact Form 7 to Airtable、Add-on Brevo for Gravity Forms、Air WP Sync |  |
| [CVE-2026-70193](entries/2026/070000/CVE-2026-70193) | Microsoft Office SharePoint | 3.1 9.9 (Microsoft) | Microsoft Office SharePoint |  |
| [CVE-2026-70305](entries/2026/070000/CVE-2026-70305) | Azure Portal | 3.1 9.6 (Microsoft) | Azure Portal |  |
| [CVE-2026-93700](entries/2026/090000/CVE-2026-93700) | WHMCS | 3.1 9.0 (HackerOne) | WHMCS 8.0.0 and later: 9.1.x before 9.1.2; 9.0.x before 9.0.10; 8.x.x before 8.13.8 | 9.1.2 / 9.0.10 / 8.13.8 |
| [CVE-2026-83542](entries/2026/080000/CVE-2026-83542) | Apache OFBiz | 3.1 9.8 (CISA-ADP) | Apache OFBiz 24.09 before 24.09.08 | 24.09.08 |
| [CVE-2026-131914](entries/2026/130000/CVE-2026-131914) 🔥 | Idunno.AntiCsrf | 4.0 9.3 (Mandiant) | Idunno.AntiCsrf through 0.9.1 Beta (0.9.1.0) on ASP.NET WebForms | No fix; remove Idunno.AntiCsrf.dll and replace with a supported anti-CSRF mechanism |
| [CVE-2026-129514](entries/2026/120000/CVE-2026-129514) 🔥 📄 | hexpm | 4.0 10.0 (EEF) | hexpm/hexpm from ab1bbcef7cc8395d1056d3b1aa6a174353492d59 before 379b0a29bcc95164249f38ad7d772a37a8ff9533 (hex.pm service affected from 2016-02-23) | 379b0a29bcc95164249f38ad7d772a37a8ff9533 (deployed to hex.pm 2026-11-23 18:30-18:31 UTC) |
| [CVE-2026-87902](entries/2026/080000/CVE-2026-87902) 📄 | WordPress Core | 3.1 8.1 (WordPress) | WordPress 7.1.1 and earlier (all branches) | 7.1.2; fix backported to all branches back to 4.7 |
| [CVE-2026-132224](entries/2026/130000/CVE-2026-132224) 🔥 📄 | Web Experimentation | 4.0 7.1 (MITRE) | Optimizely Web Experimentation before 2026-11-17 | 2026-11-17 (vendor-side fix; no customer patch to install) |
| [CVE-2026-129242](entries/2026/120000/CVE-2026-129242) 🔥 📄 | GeoServer | 4.0 8.6 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-109384](entries/2026/100000/CVE-2026-109384) 📄 | IvyForms WordPress plugin | 3.1 8.8 (Wordfence) | IvyForms <= 1.5.1 | 1.5.2 |
| [CVE-2026-122247](entries/2026/120000/CVE-2026-122247) 📄 | Budibase | 3.1 8.2 (GHSA) | Budibase < 3.50.0 | 3.50.0 (and 4.0.0) |
| [CVE-2026-107904](entries/2026/100000/CVE-2026-107904) 📄 | Easy File Uploader (Joomla extension) | 3.1 9.8 (CISA-ADP) | Easy File Uploader < 2.9.7 | 2.9.7 |
| [CVE-2026-128981](entries/2026/120000/CVE-2026-128981) 📄 | Apache SeaTunnel Web | 3.1 9.8 (CISA-ADP) | Apache SeaTunnel Web 1.0.2 | None — component unsupported / unmaintained |
| [CVE-2026-135175](entries/2026/130000/CVE-2026-135175) 📄 | ZITADEL | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | ZITADEL 4.19.5–4.20.2 | 4.20.3 |
| [CVE-2026-133335](entries/2026/130000/CVE-2026-133335) 📄 | VirtueMart | 4.0 9.2 (Joomla) | VirtueMart extension 4.0.0-4.8.7 | 4.8.8 |
| [CVE-2026-129968](entries/2026/120000/CVE-2026-129968) 🔥 📄 | LiteSpeed Cache Plugin for PrestaShop | 4.0 9.3 (CERT Polska) | LiteSpeed Cache Plugin for PrestaShop (litespeedcache module) before 1.6.2 | 1.6.2 (released 2026-10-30) |
| [CVE-2026-35273](entries/2026/030000/CVE-2026-35273) 🔥 📄 | Oracle PeopleSoft Enterprise PeopleTools | 3.1 9.8 (Oracle) | PeopleSoft Enterprise PeopleTools 8.61, 8.62 | Oracle Security Alert 補丁（2026-06-10） |
| [CVE-2026-123214](entries/2026/120000/CVE-2026-123214) 📄 | Joomla! CMS | 4.0 9.2 (Joomla) | Joomla! CMS 4.0.0–5.4.10, 6.0.0–6.2.0 | 5.4.11 / 6.2.1 |
| [CVE-2026-134838](entries/2026/130000/CVE-2026-134838) 📄 | Weblate | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | Weblate before 2026.11 | 2026.11 |
| [CVE-2026-135163](entries/2026/130000/CVE-2026-135163) 📄 | Okou | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | Okou API before 1.762.0 | 1.762.0 |
| [CVE-2026-21589](entries/2026/020000/CVE-2026-21589) 📄 | Atlassian Data Center | 4.0 9.3 (Atlassian); 3.1 7.5 (NVD) | All versions of Bitbucket Data Center, Confluence Data Center, Jira Software Data Center, Jira Service Management Data Center, Bamboo Data Center, Crowd Data Center, Crucible, Fisheye (before the fixed versions) | Bitbucket 9.4.26 / 10.2.8 / 10.5.1; Confluence 9.2.26 / 10.2.19; Jira Software 9.12.40 / 10.3.26 / 11.3.12; Jira Service Management 5.12.40 / 10.3.26 / 11.3.12; Bamboo 10.2.24 / 12.1.12; Crowd 6.3.7 / 7.0.3 / 7.1.7 / 7.2.4; Crucible 4.9.15; Fisheye 4.9.15 |
| [CVE-2026-49952](entries/2026/040000/CVE-2026-49952) 📄 | Discuz! X5.0 | 4.0 9.3 (VulnCheck); 3.1 9.1 (VulnCheck) | Discuz! X5.0 >= 20260320, <= 20260501 |  |
| [CVE-2026-75650](entries/2026/070000/CVE-2026-75650) 📄 | Adobe Commerce / Magento Open Source | 3.1 10.0 (Adobe) | Adobe Commerce 2.4.4-2.4.9 (2026-aug and earlier); Adobe Commerce B2B 1.3.3-1.5.3 (2026-aug and earlier); Magento Open Source 2.4.6-2.4.9 (2026-aug and earlier) | Hotfix VULN-39341 (APSB26-146) |
| [CVE-2026-136716](entries/2026/130000/CVE-2026-136716) 📄 | Drupal core | 3.1 9.8 (Drupal) | Drupal core <10.6.23, 11.0.0-11.3.22, 11.4.0-11.4.13 | 10.6.23 / 11.3.23 / 11.4.14 |
| [CVE-2024-27923](entries/2024/020000/CVE-2024-27923) | Grav CMS | 3.1 8.8 (GHSA) | Grav < 1.7.43 | 1.7.43 |
| [CVE-2026-117593](entries/2026/110000/CVE-2026-117593) 📄 | ITG vSRM | 3.1 9.1 (TR-CERT) | vSRM v14.08.3 至 v14.08.5 之前版本 | v14.08.5 |
| [CVE-2026-119582](entries/2026/110000/CVE-2026-119582) 📄 | ITG vSRM | 3.1 9.8 (TR-CERT) | vSRM v14.08.3 至 v14.08.5 之前版本 | v14.08.5 |
| [CVE-2026-125812](entries/2026/120000/CVE-2026-125812) 🔥 | WP Rocket | 3.1 9.8 (Patchstack) | WP Rocket < 3.24.2（LazyLoad CSS 背景圖或 Host Fonts Locally 開啟時） | 3.24.2 |
| [CVE-2026-73373](entries/2026/070000/CVE-2026-73373) 📄 | Joomla! CMS | 3.1 9.8 (NVD); 4.0 8.9 (Joomla) | Joomla! CMS 1.0.0–5.4.7、6.0.0–6.1.2 | 5.4.8 / 6.1.3 |
| [CVE-2026-82329](entries/2026/080000/CVE-2026-82329) 🔥 📄 | JFrog Artifactory | 3.1 9.8 (JFrog) | Artifactory 7.111.4–7.111.20 / 7.117.0–7.117.27 / 7.125.0–7.125.19 / 7.133.0–7.133.28 / 7.146.0–7.146.36 / 7.161.0–7.161.19（自託管；Cloud 不受影響） | 7.111.21 / 7.117.28 / 7.125.20 / 7.133.29 / 7.146.38 / 7.161.20 |
| [CVE-2016-3081](entries/2016/000000/CVE-2016-3081) 📄 | Apache Struts | 3.1 8.1 (CISA-ADP) | Struts 2.3.19–2.3.20.2、2.3.21–2.3.24.1、2.3.25–2.3.28（啟用 Dynamic Method Invocation 時） | 2.3.20.3 / 2.3.24.3 / 2.3.28.1 |
| [CVE-2021-3199](entries/2021/000000/CVE-2021-3199) 📄 | ONLYOFFICE Document Server | 3.1 9.8 (CISA-ADP) | ONLYOFFICE Document Server 5.6.3 之前（啟用 JWT 時，/upload 經圖片上傳參數） | 5.6.3 |
| [CVE-2023-22894](entries/2023/020000/CVE-2023-22894) 📄 | Strapi | 3.1 7.2 (CISA-ADP); 3.1 4.9 (NVD) | Strapi 3.2.1–4.5.5（原始描述；NVD CPE 範圍為 3.2.1 至 4.8.0 之前） | 4.8.0 |
| [CVE-2026-102489](entries/2026/100000/CVE-2026-102489) 📄 | Zammad | 4.0 9.4 (DIVD); 3.1 9.8 (NVD) | Zammad 6.3.0–6.5.4（7.0.0–7.1.2 含缺陷但因框架變更不可利用；廠商稱 7.0 及以上不受影響） | 無修復版本（6.5 及更早版本已停止支援、不再接收安全更新；7.0 及以上不受影響；7.2.0 含額外加固） |
| [GHSA-7wwv-x6mc-pxqx](entries/ghsa/GHSA-7wwv-x6mc-pxqx) 📄 | TastyIgniter | 3.1 9.1 (GHSA) | tastyigniter/tastyigniter <= v4.2.4 | v4.3.1 |
| [CVE-2026-137305](entries/2026/130000/CVE-2026-137305) 📄 | Grav Form plugin | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | Grav Form plugin <= 9.2.3 (before 9.2.4) | 9.2.4 |
| [GHSA-743w-g9pf-8p94](entries/ghsa/GHSA-743w-g9pf-8p94) 📄 | TastyIgniter | 3.1 9.1 (GHSA) | tastyigniter/tastyigniter <= v4.2.4 | v4.3.1 |
| [CVE-2026-64670](entries/2026/060000/CVE-2026-64670) 📄 | @waline/client | 3.1 9.3 (GHSA) | @waline/client <= 3.15.2 | No fixed release yet |
| [GHSA-hc35-pcqw-5xjq](entries/ghsa/GHSA-hc35-pcqw-5xjq) 📄 | Gogs | 3.1 9.9 (GHSA) | Gogs <= 0.14.3 | No fixed release yet |
| [GHSA-rj59-9f77-mvg5](entries/ghsa/GHSA-rj59-9f77-mvg5) 📄 | TastyIgniter | 3.1 7.6 (GHSA) | tastyigniter/tastyigniter < 4.3.1 | v4.3.1 |
| [CVE-2026-133336](entries/2026/130000/CVE-2026-133336) 📄 | ChronoForms | 4.0 9.5 (Joomla) | ChronoForms 8.0.0–8.0.53 | 8.0.54 |
| [CVE-2026-63305](entries/2026/060000/CVE-2026-63305) 📄 | AVideo | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | AVideo < 29.1.0 | 29.1.0 |
| [CVE-2026-64855](entries/2026/060000/CVE-2026-64855) 📄 | soapbar | 3.1 8.2 (GHSA) | soapbar < 0.13.0 | 0.13.0 |
| [CVE-2026-65971](entries/2026/060000/CVE-2026-65971) 📄 | livewire-powergrid | 3.1 7.6 (GHSA) | power-components/livewire-powergrid >= 6.0.0, < 6.10.4 | 6.10.4 |
| [CVE-2026-77806](entries/2026/070000/CVE-2026-77806) 🔥 📄 | SPIP | 3.1 9.8 (NVD) | SPIP < 4.4.21 | 4.4.21 |
| [CVE-2026-59191](entries/2026/050000/CVE-2026-59191) 📄 | TwigView | 4.0 6.9 (GHSA) | twig-view < 1.3.3；2.0.0–2.1.1 | 1.3.3 / 2.1.2 |
| [CVE-2026-61500](entries/2026/060000/CVE-2026-61500) 🔥 📄 | Rejetto HFS | 3.1 9.8 (GHSA) | HFS 3.0.0–3.2.0 | 3.2.1 |
| [CVE-2026-115770](entries/2026/110000/CVE-2026-115770) 📄 | Pocket ID | 3.1 9.6 (GHSA) | Pocket ID >= 2.2.0, < 2.12.0 | 2.12.0 |
| [CVE-2026-137306](entries/2026/130000/CVE-2026-137306) 📄 | Grav Admin plugin | 4.0 7.6 (VulnCheck); 3.1 6.8 (VulnCheck) | Grav Admin plugin before 1.10.65 | 1.10.65 |
| [CVE-2026-129110](entries/2026/120000/CVE-2026-129110) | sysPass | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | sysPass 3.0.1 through 3.2.11 | 未發布（修復 PR #360 已合併，尚未發版） |
| [CVE-2026-109601](entries/2026/100000/CVE-2026-109601) 📄 | Frappe Framework | 4.0 8.2 (VulnCheck); 3.1 7.5 (VulnCheck) | Frappe Framework < 15.117.0；16.x < 16.30.0 | 15.117.0 / 16.30.0 |
| [CVE-2026-119145](entries/2026/110000/CVE-2026-119145) 📄 | Frappe Framework | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Frappe < 15.121.0；16.x < 16.34.0 | 15.121.0 / 16.34.0 |
| [CVE-2026-58443](entries/2026/050000/CVE-2026-58443) 📄 | Gitea | 3.1 9.6 (GHSA); 3.1 9.1 (NVD) | Gitea ≤ 1.26.4 | 1.27.0 |
| [GHSA-5rq2-4mjm-m7q2](entries/ghsa/GHSA-5rq2-4mjm-m7q2) 📄 | Budibase | 3.1 9.1 (GHSA) | @budibase/server < 4.0.0 | 4.0.0 |
| [GHSA-g9x9-q7qj-6mv5](entries/ghsa/GHSA-g9x9-q7qj-6mv5) 📄 | AVideo | 3.1 8.1 (GHSA) | AVideo ≤ 29.0 |  |
| [GHSA-r2q3-7m4h-63qg](entries/ghsa/GHSA-r2q3-7m4h-63qg) 📄 | Budibase | 3.1 7.7 (GHSA) | @budibase/server < 4.0.0 | 3.50.0 / 4.0.0 |
| [GHSA-vwqr-4mjv-ffrm](entries/ghsa/GHSA-vwqr-4mjv-ffrm) 🔥 📄 | Frappe Framework | 3.1 8.5 (GHSA) | Frappe Framework < 15.127.1；16.0.0–< 16.60.1 | 15.127.1 / 16.60.1 |
| [CVE-2026-135279](entries/2026/130000/CVE-2026-135279) 📄 | @fastify/express | 3.1 9.1 (GHSA) | @fastify/express < 4.0.14 | 4.0.14 |
| [CVE-2026-63304](entries/2026/060000/CVE-2026-63304) | AVideo | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | AVideo < 29.1.0 | 29.1.0 |
| [CVE-2026-120704](entries/2026/120000/CVE-2026-120704) 📄 | GeoServer | 3.1 7.2 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-120705](entries/2026/120000/CVE-2026-120705) 🔥 📄 | GeoServer | 3.1 8.6 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-129243](entries/2026/120000/CVE-2026-129243) 🔥 📄 | GeoServer | 4.0 8.8 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-129244](entries/2026/120000/CVE-2026-129244) 🔥 📄 | GeoServer | 4.0 6.9 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-129245](entries/2026/120000/CVE-2026-129245) 🔥 📄 | GeoServer | 4.0 9.2 (GHSA) | GeoServer <= 2.27.6, 2.28.0-2.28.5, 3.0.0-3.0.1 | 2.27.7, 2.28.6, 3.0.2 |
| [CVE-2026-76904](entries/2026/070000/CVE-2026-76904) 🔥 📄 | GeoServer | 3.1 9.8 (NVD) | GeoServer <= 2.27.5, 2.28.0-2.28.4, 3.0.0（PostGIS 12+ 圖層） | 2.27.6, 2.28.5, 3.0.1 |
| [CVE-2026-134639](entries/2026/130000/CVE-2026-134639) | Webmin | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Webmin through 2.670 (Windows setup.bat) | 無修復版本（截至 2026-11-26，2.670 仍為最新版） |
| [CVE-2026-134447](entries/2026/130000/CVE-2026-134447) 🔥 📄 | Webmin | 4.0 5.3 (VulnCheck); 3.1 6.1 (GHSA) | Webmin through 2.670 | 未發佈（修復提交 b8e0462，僅在 master） |
| [CVE-2026-134643](entries/2026/130000/CVE-2026-134643) 🔥 📄 | Webmin | 4.0 8.3 (VulnCheck); 3.1 6.5 (GHSA) | Webmin through 2.670 | 未發佈（修復僅在 master，2.670 仍為最新版） |
| [CVE-2026-73695](entries/2026/070000/CVE-2026-73695) 🔥 📄 | Control Web Panel (CWP) | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck); 3.1 9.8 (GHSA) | Control Web Panel < 1.16 | 1.16 |
| [CVE-2026-115867](entries/2026/110000/CVE-2026-115867) | Database for Contact Form 7 (WPForms, Elementor form plugin) | 3.1 9.8 (Wordfence) | Database for Contact Form 7 ≤ 1.5.5 | 1.5.6 |
| [CVE-2026-137706](entries/2026/130000/CVE-2026-137706) | Smart Portal | 4.0 9.4 (TWCERT); 3.1 9.9 (TWCERT) | Smart Portal（Administrative Information Portal），版本未明 | 無修復版本（截至 2026-11-27，TWCERT 僅建議聯繫廠商處理） |
| [CVE-2026-137491](entries/2026/130000/CVE-2026-137491) 📄 | Budibase | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Budibase < 4.0.0 | 4.0.0 |
| [CVE-2026-137492](entries/2026/130000/CVE-2026-137492) 📄 | Budibase | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Budibase < 4.0.0 | 4.0.0 |
| [CVE-2026-137493](entries/2026/130000/CVE-2026-137493) 📄 | Budibase | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Budibase Server 3.0.0 – < 4.0.0 | 4.0.0 |
| [CVE-2026-137494](entries/2026/130000/CVE-2026-137494) | Budibase | 4.0 8.5 (VulnCheck); 3.1 9.9 (VulnCheck) | Budibase < 4.0.0 | 4.0.0 |
| [CVE-2026-137498](entries/2026/130000/CVE-2026-137498) 📄 | Budibase | 4.0 9.9 (VulnCheck); 3.1 10.0 (VulnCheck) | Budibase Server 3.39.18 – < 4.0.0 | 4.0.0 |
| [CVE-2026-137499](entries/2026/130000/CVE-2026-137499) 📄 | Budibase | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Budibase 3.41.0 – < 4.0.0 | 4.0.0 |
| [CVE-2026-106125](entries/2026/100000/CVE-2026-106125) | Sneeit Framework | 3.1 9.8 (Wordfence) | Sneeit Framework ≤ 8.7 | 8.8 |
| [CVE-2026-137544](entries/2026/130000/CVE-2026-137544) | LaraDashboard | 4.0 9.4 (VulnCheck); 3.1 9.1 (VulnCheck) | LaraDashboard < 1.5.0 | 1.5.0 |
| [CVE-2026-137536](entries/2026/130000/CVE-2026-137536) 📄 | ToolJet | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | ToolJet < 3.21.94-beta | 3.21.94-beta |
| [CVE-2026-122244](entries/2026/120000/CVE-2026-122244) 📄 | Budibase | 3.1 7.7 (GHSA) | Budibase < 3.50.0 | 3.50.0 / 4.0.0 |
| [CVE-2026-77309](entries/2026/070000/CVE-2026-77309) 📄 | AIT-GUI | 3.1 8.8 (GHSA) | AIT-GUI 1.0.0–2.5.0 | 2.5.1 |
| [CVE-2026-133938](entries/2026/130000/CVE-2026-133938) 📄 | JTL-Shop | 4.0 8.6 (JTL); 3.1 9.3 (JTL) | JTL-Shop 5.2.3–5.8.4（5.2.3–5.4.x 已停更、無修補；5.0.0–5.2.2 不受影響） | 5.8.5；5.7.7；5.6.7；5.5.6 |
| [CVE-2026-133939](entries/2026/130000/CVE-2026-133939) 📄 | JTL-Shop | 4.0 8.6 (JTL); 3.1 9.3 (JTL) | JTL-Shop 5.0.0–5.8.4（5.0.x–5.4.x 已停更、無修補） | 5.8.5；5.7.7；5.6.7；5.5.6 |
| [CVE-2026-133941](entries/2026/130000/CVE-2026-133941) 📄 | JTL-Shop | 4.0 8.6 (JTL); 3.1 9.3 (JTL) | JTL-Shop 5.6.0–5.8.4（5.5.x 及更早不受影響） | 5.8.5；5.7.7；5.6.7 |
| [CVE-2026-59103](entries/2026/050000/CVE-2026-59103) 📄 | MONEO ERP | 4.0 9.3 (OffSeq); 3.1 9.8 (OffSeq) | MONEO ERP ≤ 1.8.45.6（於 1.8.45.6 確認） | 2026-08-03 發布版 |
| [CVE-2026-126984](entries/2026/120000/CVE-2026-126984) | pulp_python | 3.1 10.0 (GHSA) | pulp_python 啟用 pull-through caching 的 Python distribution（有 remote 者） |  |
| [cacti-core-2026-unauthenticated-rce](entries/misc/cacti-core-2026-unauthenticated-rce) 🔥 📄 | Cacti | 3.1 8.8 (GHSA) | Cacti Core 1.2.31（guest 帳號啟用時） | 1.2.32（未發佈；修復已合入 1.2.31 分支，commit 8910e2a，2026-11-28） |
| [CVE-2026-114607](entries/2026/110000/CVE-2026-114607) 📄 | better-auth | 3.1 9.1 (GHSA) | better-auth 1.4.0-beta.18 起，1.7.7 之前（須啟用 Magic Link 與 social 或 Generic OAuth 登入） | 1.7.7 |
| [CVE-2026-134963](entries/2026/130000/CVE-2026-134963) 📄 | WPMasterToolKit | 3.1 9.9 (Patchstack) | WPMasterToolKit through 2.26.1 | 2.26.2 |
| [CVE-2026-135930](entries/2026/130000/CVE-2026-135930) | Amelia | 3.1 9.1 (Patchstack) | Amelia through 2.4.14 | 2.4.15 |
| [CVE-2026-135933](entries/2026/130000/CVE-2026-135933) | WebinarIgnition | 3.1 9.8 (Patchstack) | WebinarIgnition through 4.28.1 | 4.28.10 |
| [CVE-2026-134987](entries/2026/130000/CVE-2026-134987) 📄 | WordPress File Upload | 3.1 8.6 (Patchstack) | WordPress File Upload ≤ 5.3.1 | 5.3.2 |
| [CVE-2026-134994](entries/2026/130000/CVE-2026-134994) | Revertix | 3.1 9.8 (Patchstack) | Revertix ≤ 1.0.3 | 1.0.4 |
| [CVE-2026-135009](entries/2026/130000/CVE-2026-135009) | Media Library Assistant | 3.1 9.3 (Patchstack) | Media Library Assistant ≤ 3.43 | 3.44 |
| [CVE-2026-135048](entries/2026/130000/CVE-2026-135048) 📄 | WP ERP | 3.1 8.8 (Patchstack) | WP ERP ≤ 2.0.0 | 2.0.1 |
| [CVE-2026-124981](entries/2026/120000/CVE-2026-124981) 📄 | Mendix OIDC Provider | 4.0 9.4 (Siemens); 3.1 8.7 (Siemens) | Mendix OIDC Provider < V4.3.0 (Mendix 9) / < V6.0.0 (Mendix 10/11) | V4.3.0 (Mendix 9) / V6.0.0 (Mendix 10/11) |
| [CVE-2026-137957](entries/2026/130000/CVE-2026-137957) 📄 | n8n | 4.0 5.3 (VulnCheck); 3.1 8.2 (VulnCheck) | n8n < 1.123.96 / < 2.47.6 / < 2.48.3 / < 3.2.2 | 1.123.96 / 2.47.6 / 2.48.3 / 3.2.2 |
| [CVE-2026-137959](entries/2026/130000/CVE-2026-137959) 📄 | n8n | 4.0 5.3 (VulnCheck); 3.1 8.2 (VulnCheck) | n8n < 1.123.96 / < 2.47.6 / < 2.48.3 / < 3.2.2 | 1.123.96 / 2.47.6 / 2.48.3 / 3.2.2 |
| [CVE-2026-137964](entries/2026/130000/CVE-2026-137964) 📄 | ToolJet | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | ToolJet < 3.21.96-LTS | 3.21.96-LTS |
| [CVE-2026-135968](entries/2026/130000/CVE-2026-135968) | theMarketer | 3.1 8.6 (Patchstack) | theMarketer <= 1.5.9 | 1.6.0 |
| [CVE-2026-136113](entries/2026/130000/CVE-2026-136113) | Hello Clever Gateway for WooCommerce | 3.1 9.3 (Patchstack) | Hello Clever Gateway for WooCommerce ≤ 1.8.4 |  |
| [CVE-2026-136115](entries/2026/130000/CVE-2026-136115) | MemberPress Discord Addon | 3.1 9.8 (Patchstack) | MemberPress Discord Addon ≤ 1.1.5 |  |
| [CVE-2026-136692](entries/2026/130000/CVE-2026-136692) 📄 | XunRuiCMS | 3.1 7.3 (VulDB); 4.0 5.5 (VulDB) | XunRuiCMS ≤ 4.7.4 |  |
| [CVE-2026-113774](entries/2026/110000/CVE-2026-113774) | Schema & Structured Data for WP & AMP | 3.1 8.8 (Wordfence) | Schema & Structured Data for WP & AMP ≤ 1.68 | 1.69 |
| [CVE-2026-119071](entries/2026/110000/CVE-2026-119071) | W3 Total Cache | 3.1 8.1 (Wordfence) | W3 Total Cache ≤ 2.11.0 | 2.11.1 |
| [CVE-2026-101499](entries/2026/100000/CVE-2026-101499) 📄 | WebCenter Sites | 3.1 9.8 (Oracle) | Oracle WebCenter Sites 12.2.1.4.0、14.1.2.0.0 | October 2026 Critical Patch Update |
| [CVE-2026-101521](entries/2026/100000/CVE-2026-101521) 📄 | APEX | 3.1 9.8 (Oracle) | Oracle APEX 24.1.0–24.1.21、24.2.0–24.2.20、26.1.0–26.1.4 | October 2026 Critical Patch Update |
| [CVE-2026-101767](entries/2026/100000/CVE-2026-101767) 📄 | Application Object Library | 3.1 9.8 (Oracle) | Oracle E-Business Suite 12.2.3–12.2.15（Application Object Library，Core 元件） | October 2026 Critical Patch Update |
| [CVE-2026-101808](entries/2026/100000/CVE-2026-101808) 📄 | Product Workbench | 3.1 9.1 (Oracle) | Oracle E-Business Suite 12.2.3–12.2.15（Product Workbench，WebUI 元件） | October 2026 Critical Patch Update |
| [CVE-2026-102435](entries/2026/100000/CVE-2026-102435) 📄 | Ultra Addons for Contact Form 7 | 3.1 9.8 (Wordfence) | Ultra Addons for Contact Form 7 ≤3.5.54（需啟用 PDF Generator 附加元件與 Contact Form 7 表單） | 廠商已發佈修復（3.5.54 之後版本） |
| [CVE-2026-103039](entries/2026/100000/CVE-2026-103039) 📄 | Gravity Forms | 3.1 9.8 (Wordfence) | Gravity Forms ≤3.1.2 | 廠商已發佈修復（3.1.2 之後版本） |
| [CVE-2026-104014](entries/2026/100000/CVE-2026-104014) 📄 | Naimur Email OTP Verification for WooCommerce | 3.1 9.8 (Wordfence) | Naimur Email OTP Verification for WooCommerce ≤2.1.0 | 廠商已發佈修復（2.1.0 之後版本） |
| [CVE-2026-104351](entries/2026/100000/CVE-2026-104351) 📄 | Adobe Campaign Classic | 3.1 9.9 (Adobe) | Adobe Campaign Classic ≤7.4.4 build 9402 | 7.4.4 build 9403 |
| [CVE-2026-104467](entries/2026/100000/CVE-2026-104467) 📄 | YesWiki | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | YesWiki <4.6.7（啟用公開 API 模式時） | 4.6.7 |
| [CVE-2026-104798](entries/2026/100000/CVE-2026-104798) 📄 | My Calendar | 3.1 9.8 (Wordfence) | My Calendar ≤3.8.7 | 廠商已發佈修復（3.8.7 之後版本） |
| [CVE-2026-105780](entries/2026/100000/CVE-2026-105780) 📄 | Adobe Campaign Classic | 3.1 9.9 (Adobe) | Adobe Campaign Classic ≤7.4.4 build 9402 | 7.4.4 build 9403 |
| [CVE-2026-105859](entries/2026/100000/CVE-2026-105859) 📄 | Payload CMS | 3.1 9.8 (GHSA) | Payload CMS <3.90.0、canary ≥4.0.0-canary.0 且 <4.0.0-canary.34 | 3.90.0、4.0.0-canary.34 |
| [CVE-2026-106013](entries/2026/100000/CVE-2026-106013) 📄 | Jupiter X Core | 3.1 9.8 (Wordfence) | Jupiter X Core ≤4.61.0 | 4.62.0（WordPress.org changelog 核實，v4.62.0 記「Fixed Security issue」） |
| [CVE-2026-109220](entries/2026/100000/CVE-2026-109220) 📄 | PDF Invoice for WooCommerce + Drag and Drop Template Builder | 3.1 9.8 (Wordfence) | PDF Invoice for WooCommerce ≤ 7.1.1 | 7.2.0 |
| [CVE-2026-109516](entries/2026/100000/CVE-2026-109516) 📄 | Bot for Telegram on WooCommerce | 3.1 9.8 (Wordfence) | Bot for Telegram on WooCommerce ≤ 1.3.0 | unknown |
| [CVE-2026-110863](entries/2026/110000/CVE-2026-110863) 📄 | Better Auth @better-auth/sso | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | @better-auth/sso 1.7.0-rc.2 to <1.7.3 | 1.7.3 |
| [CVE-2026-113580](entries/2026/110000/CVE-2026-113580) 📄 | Adobe Experience Manager | 3.1 9.9 (Adobe) | Adobe Experience Manager Cloud Service ≤ 2026.10.29023、AEM 6.5 Service Pack 25 及更早版本、AEM 6.5 LTS Service Pack 3 及更早版本 | Cloud Service 2026.10.29251；AEM 6.5 / 6.5 LTS：Cumulative Hotfix for GRANITE-75052 |
| [CVE-2026-114371](entries/2026/110000/CVE-2026-114371) 📄 | Adobe Experience Manager | 3.1 9.9 (Adobe) | Adobe Experience Manager Cloud Service ≤ 2026.10.29023、AEM 6.5 Service Pack 25 及更早版本、AEM 6.5 LTS Service Pack 3 及更早版本 | Cloud Service 2026.10.29251；AEM 6.5 / 6.5 LTS：Cumulative Hotfix for GRANITE-75052 |
| [CVE-2026-119017](entries/2026/110000/CVE-2026-119017) 📄 | Adobe Experience Manager | 3.1 9.9 (Adobe) | Adobe Experience Manager 6.5 Service Pack 25 及更早版本（Cloud Service 與 6.5 LTS 不受影響） | AEM 6.5：Cumulative Hotfix for GRANITE-75052 |
| [CVE-2026-116386](entries/2026/110000/CVE-2026-116386) 📄 | SMS Alert Order Notifications | 3.1 9.8 (GHSA) | SMS Alert Order Notifications <= 4.0.2 | 4.0.3 |
| [CVE-2026-116852](entries/2026/110000/CVE-2026-116852) 📄 | Widget Options | 3.1 9.1 (Patchstack) | Widget Options ≤ 4.2.5 | 4.2.6 |
| [CVE-2026-118235](entries/2026/110000/CVE-2026-118235) 📄 | SimpleForm | 3.1 9.8 (Wordfence) | SimpleForm ≤ 3.10.2 | unknown |
| [CVE-2026-118762](entries/2026/110000/CVE-2026-118762) 📄 | Monkeytype | 3.1 9.3 (GHSA) | Monkeytype < 26.43.0 | 26.43.0 |
| [CVE-2026-119075](entries/2026/110000/CVE-2026-119075) 📄 | Registration Form for WooCommerce | 3.1 9.8 (Wordfence) | Registration Form for WooCommerce ≤ 1.1.4 | 1.1.5 |
| [CVE-2026-119506](entries/2026/110000/CVE-2026-119506) 📄 | Frontend Admin by DynamiApps | 3.1 9.1 (Patchstack) | Frontend Admin by DynamiApps ≤ 3.30.1 | 3.30.2 |
| [CVE-2026-120844](entries/2026/120000/CVE-2026-120844) 📄 | miniOrange OAuth Single Sign On – SSO (OAuth Client) | 3.1 9.8 (Patchstack) | miniOrange OAuth Single Sign On – SSO (OAuth Client) ≤ 7.1.3 | unknown |
| [CVE-2026-121889](entries/2026/120000/CVE-2026-121889) | Adobe Connect | 3.1 10.0 (Adobe) | Adobe Connect 12.12 及更早版本（Windows） | 12.12.a / 12.11.i / 12.10.f / 12.9.a / 12.8.a |
| [CVE-2026-121892](entries/2026/120000/CVE-2026-121892) | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及更早版本（Windows） | 12.12.a / 12.11.i / 12.10.f / 12.9.a / 12.8.a |
| [CVE-2026-123280](entries/2026/120000/CVE-2026-123280) | JetBrains Datalore | 3.1 9.8 (NVD); 3.1 8.1 (JetBrains) | JetBrains Datalore 2026.2.4 之前版本 | 2026.2.4 |
| [CVE-2026-123340](entries/2026/120000/CVE-2026-123340) | XWEB Pro | 4.0 8.5 (CISA-ADP); 3.1 9.6 (CISA-ADP) | Copeland XWEB Pro 1.16.1 之前版本 | 1.16.1 |
| [CVE-2026-123800](entries/2026/120000/CVE-2026-123800) | SuperTokens Core | 3.1 9.9 (GHSA) | SuperTokens Core 6.0.0 至 12.3.1（多租戶部署，各分支修復版之前） | 6.0.24 / 7.0.23 / 8.0.7 / 9.0.6 / 9.1.6 / 9.2.7 / 9.3.5 / 10.0.8 / 10.1.9 / 11.0.9 / 11.1.4 / 11.2.4 / 11.3.8 / 11.4.8 / 12.0.11 / 12.1.2 / 12.2.1 / 12.3.1 |
| [CVE-2026-124284](entries/2026/120000/CVE-2026-124284) | Genetec Security Center | 3.1 9.8 (Genetec) | Genetec Security Center 5.10–5.14（特定認證方式：OIDC / SAML 2.0 / AD FS WS-Trust / WS-Federation） | 5.12.2 / 5.13.3 / 5.14.1（各分支修復版） |
| [CVE-2026-138119](entries/2026/130000/CVE-2026-138119) 📄 | Kestra | 3.1 8.8 (GHSA); 4.0 8.7 (NVD) | Kestra before 1.3.36 | 1.3.36 |
| [CVE-2026-12591](entries/2026/010000/CVE-2026-12591) 📄 | ManageEngine M365 Manager Plus | 3.1 9.9 (GHSA) | M365 Manager Plus below 4818 | 4818 |
| [CVE-2026-125160](entries/2026/120000/CVE-2026-125160) 🔥 📄 | TYPO3 CMS | 4.0 6.3 (TYPO3) | TYPO3 CMS 10.0.0-10.4.62, 11.0.0-11.5.56, 12.0.0-12.4.51, 13.0.0-13.4.39, 14.0.0-14.3.11 | 10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS |
| [CVE-2026-135402](entries/2026/130000/CVE-2026-135402) 📄 | Ever Gauzy | 3.1 8.6 (GHSA) | Ever Gauzy < 111.42.13（GitHub 整合 webhook 未驗證 x-hub-signature-256） | 111.42.13 |
| [CVE-2026-15266](entries/2026/010000/CVE-2026-15266) | IBM Concert | 3.1 9.8 (IBM) | IBM Concert 1.0–3.0.1.1 | IBM Concert Software 3.1.0 |
| [CVE-2026-17032](entries/2026/010000/CVE-2026-17032) 📄 | Supsystic Pro plugins | 3.1 9.8 (WPScan) | Supsystic Pro 外掛（經受損更新伺服器散佈的含惡意代碼版本） | unknown |
| [CVE-2026-18438](entries/2026/010000/CVE-2026-18438) 📄 | Templately (WordPress plugin) | 3.1 8.8 (Wordfence) | Templately WordPress 外掛 3.7.1 及之前版本 | 3.7.2 |
| [CVE-2026-18452](entries/2026/010000/CVE-2026-18452) 📄 | DMS+ (Non-Mobile) | 3.1 10.0 (TWCERT); 4.0 10.0 (TWCERT) | DMS+（Non-Mobile），版本未註明 | unknown |
| [CVE-2026-18949](entries/2026/010000/CVE-2026-18949) 📄 | odh-dashboard (Open Data Hub) | 3.1 8.8 (Red Hat) | odh-dashboard（Open Data Hub） | unknown |
| [CVE-2018-11776](entries/2018/010000/CVE-2018-11776) | Apache Struts | 3.1 8.1 (NVD) | Apache Struts 2.3–2.3.34、2.5–2.5.16 | Struts 2.3.35、2.5.17 |
| [CVE-2018-15133](entries/2018/010000/CVE-2018-15133) | Laravel Framework | 3.1 8.1 (NVD) | Laravel Framework 5.5.40 之前、5.6.x–5.6.29 | Laravel 5.5.41、5.6.30 |
| [CVE-2019-11581](entries/2019/010000/CVE-2019-11581) | Jira Server and Data Center | 3.1 9.8 (NVD) | Jira Server／Data Center 4.4.0–7.6.13、7.7.0–7.13.4、8.0.0–8.0.2、8.1.0–8.1.1、8.2.0–8.2.2 | 7.6.14、7.13.5、8.0.3、8.1.2、8.2.3 |
| [CVE-2022-41082](entries/2022/040000/CVE-2022-41082) | Microsoft Exchange Server | 3.1 8.0 (Microsoft) | Microsoft Exchange Server 2013 CU23、2016 CU22／CU23、2019 CU11／CU12 |  |
| [CVE-2024-56145](entries/2024/050000/CVE-2024-56145) | Craft CMS | 4.0 9.3 (GitHub); 3.1 9.8 (NVD) | Craft CMS 3.0.0–3.9.13、4.0.0-RC1–4.13.1、5.0.0-RC1–5.5.1（php.ini 開啟 register_argc_argv 時） | 3.9.14、4.13.2、5.5.2 |
| [CVE-2025-23209](entries/2025/020000/CVE-2025-23209) | Craft CMS | 3.1 8.1 (GitHub) | Craft CMS 4.0.0-RC1–4.13.7、5.0.0-RC1–5.5.4（安全金鑰已外洩時） | 4.13.8、5.5.5 |
| [CVE-2025-52691](entries/2025/050000/CVE-2025-52691) | SmarterMail | 3.1 10.0 (CSA) | SmarterMail Build 9406 及更早版本 |  |
| [CVE-2025-54236](entries/2025/050000/CVE-2025-54236) | Adobe Commerce | 3.1 9.1 (Adobe) | Adobe Commerce 2.4.9-alpha2、2.4.8-p2、2.4.7-p7、2.4.6-p12、2.4.5-p14、2.4.4-p15 及更早版本 |  |
| [CVE-2026-124450](entries/2026/120000/CVE-2026-124450) 🔥 | OpenEMR | 4.0 9.3 (VulnCheck); 3.1 9.9 (VulnCheck) | OpenEMR 8.3.0 之前 | 8.3.0 |
| [CVE-2026-132877](entries/2026/130000/CVE-2026-132877) | Adobe Experience Manager | 3.1 9.9 (Adobe) | AEM as a Cloud Service ≤2026.10.29251、AEM 6.5 ≤SP26、AEM 6.5 LTS ≤SP3 | Cloud 2026.11.29643、6.5／6.5 LTS GRANITE-76751 hotfix |
| [CVE-2026-136434](entries/2026/130000/CVE-2026-136434) | Super Magic PHPSandbox | 3.0 9.8 (ZDI) | Super Magic（受影響版本未列明，CNA 填 NA） |  |
| [CVE-2026-14512](entries/2026/010000/CVE-2026-14512) | IBM WebSphere Application Server | 3.1 9.8 (IBM) | WebSphere Application Server 8.5.0.0–8.5.5.31 之前、9.0.0.0–9.0.5.29 之前 | 8.5.5.31／9.0.5.29 |
| [CVE-2026-15014](entries/2026/010000/CVE-2026-15014) | SMS Alert | 3.1 9.8 (Wordfence) | SMS Alert ≤3.9.7 |  |
| [CVE-2026-27544](entries/2026/020000/CVE-2026-27544) | QA Analytics | 3.1 10.0 (Patchstack) | QA Analytics ≤5.2.0.0 | 5.2.0.1 |
| [CVE-2026-44986](entries/2026/040000/CVE-2026-44986) | Penpot | 3.1 9.9 (GHSA) | Penpot 2.14.5 之前 | 2.14.5 |
| [CVE-2026-108390](entries/2026/100000/CVE-2026-108390) 📄 | Hestia Control Panel | 3.1 9.9 (GitHub_M) | Hestia Control Panel 1.9.7 至 1.10.4 |  |
| [CVE-2026-109218](entries/2026/100000/CVE-2026-109218) 📄 | Contact Manager | 3.1 9.8 (Wordfence) | Contact Manager ≤ 9.1.2 | 9.1.3 |
| [CVE-2026-110002](entries/2026/110000/CVE-2026-110002) 📄 | Snazzy Social Media Feed | 3.1 9.8 (Wordfence) | Snazzy Social Media Feed ≤ 2.5 |  |
| [CVE-2026-110392](entries/2026/110000/CVE-2026-110392) 📄 | QA-Board | 3.1 9.8 (samsung.tv_appliance) | QA-Board（影響版本見通告） |  |
| [CVE-2026-121349](entries/2026/120000/CVE-2026-121349) 📄 | Adobe Connect | 3.1 9.6 (adobe) | Adobe Connect 12.8 / 12.9 / 12.10 / 12.11 / 12.12（各分支上限見通告） | 12.8.a / 12.9.a / 12.10.f / 12.11.i / 12.12.a |
| [CVE-2026-124490](entries/2026/120000/CVE-2026-124490) 🔥 📄 | OpenEMR | 4.0 9.4 (VulnCheck); 3.1 9.1 (VulnCheck) | OpenEMR < 8.3.0 | 8.3.0 |
| [CVE-2026-126800](entries/2026/120000/CVE-2026-126800) 📄 | @hydrooj/ui-default | 4.0 9.3 (VulnCheck); 3.1 8.7 (VulnCheck) | @hydrooj/ui-default < 4.59.1 | 4.59.1 |
| [CVE-2026-32558](entries/2026/030000/CVE-2026-32558) 📄 | Affiliate Pro - Affiliate Program for WooCommerce & WordPress | 3.1 9.8 (Patchstack) | Affiliate Pro ≤ 8.9.1 |  |
| [CVE-2026-32563](entries/2026/030000/CVE-2026-32563) 📄 | ACPT (Pro) - Custom Post Types Plugin for WordPress | 3.1 9.8 (Patchstack) | ACPT (Pro) ≤ 2.0.63 |  |
| [CVE-2026-41939](entries/2026/040000/CVE-2026-41939) 📄 | Care Everywhere Gateway | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Care Everywhere Gateway 14.3.10 |  |
| [CVE-2026-54384](entries/2026/050000/CVE-2026-54384) 📄 | VitaFit | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | VitaFit 雲端 API（2026-10-30 之前） | 2026-10-30 之後已修復（雲端） |
| [CVE-2026-54856](entries/2026/050000/CVE-2026-54856) 📄 | RexCoin | 3.1 9.8 (Patchstack) | RexCoin ≤ 1.2.6 |  |
| [CVE-2026-106621](entries/2026/100000/CVE-2026-106621) 📄 | Adobe ColdFusion | 3.1 9.1 (Adobe) | Adobe ColdFusion（APSB26-144） | unknown |
| [CVE-2026-13716](entries/2026/010000/CVE-2026-13716) 📄 | Crafty Controller | 3.1 9.1 (GitLab) | Crafty Controller | unknown |
| [CVE-2026-129167](entries/2026/120000/CVE-2026-129167) | SeaDoc converter | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | SeaDoc converter 2.0.4 before 2.0.11, 3.0.0 before 3.0.8 | 2.0.11 / 3.0.8 |
| [CVE-2026-130747](entries/2026/130000/CVE-2026-130747) | Grav | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | Grav before 1.7.53.7, 2.x before 2.2.18 | 1.7.53.7 / 2.2.18 |
| [CVE-2026-134173](entries/2026/130000/CVE-2026-134173) | File Upload plugin | 3.1 9.1 (Wordfence) | WordPress File Upload plugin up to 5.3.1 | unknown |
| [CVE-2023-51409](entries/2023/050000/CVE-2023-51409) | AI Engine: ChatGPT Chatbot | 3.1 10.0 (Patchstack); 3.1 9.8 (NVD) | AI Engine ≤ 1.9.98 | unknown |
| [CVE-2024-50498](entries/2024/050000/CVE-2024-50498) 📄 | WP Query Console | 3.1 10.0 (Patchstack); 3.1 9.8 (NVD) | WP Query Console ≤ 1.0 | unknown |
| [CVE-2024-50526](entries/2024/050000/CVE-2024-50526) | Multi Purpose Mail Form | 3.1 10.0 (Patchstack); 3.1 9.8 (NVD) | Multi Purpose Mail Form ≤ 1.0.2 | unknown |
| [CVE-2024-51791](entries/2024/050000/CVE-2024-51791) | Forms | 3.1 10.0 (Patchstack) | Forms ≤ 2.8.0 | unknown |
| [CVE-2024-51793](entries/2024/050000/CVE-2024-51793) | RepairBuddy | 3.1 10.0 (Patchstack); 3.1 9.8 (NVD) | RepairBuddy ≤ 3.8115 | unknown |
| [CVE-2026-14804](entries/2026/010000/CVE-2026-14804) | HUMANIST Digital Human Resources | 3.1 9.1 (USOM) | HUMANIST Digital Human Resources 26.0 至 26.1 之前 | 26.1 |
| [CVE-2026-55681](entries/2026/050000/CVE-2026-55681) | WeGIA | 3.1 8.8 (GitHub_M) | WeGIA < 3.8.6 | 3.8.6 |
| [CVE-2026-138445](entries/2026/130000/CVE-2026-138445) | Umami | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Umami ≤ 3.5.0 | 3.5.0 之後（修復提交 98937e71） |
| [CVE-2024-53822](entries/2024/050000/CVE-2024-53822) | Pie Register Premium | 3.1 10.0 (Patchstack) | Pie Register Premium < 3.8.3.3 | 3.8.3.3 |
| [CVE-2024-54261](entries/2024/050000/CVE-2024-54261) | TAX SERVICE Electronic HDM | 3.1 10.0 (Patchstack) | TAX SERVICE Electronic HDM ≤ 1.2.2 | unknown |
| [CVE-2025-6327](entries/2025/000000/CVE-2025-6327) | King Addons for Elementor | 3.1 10.0 (Patchstack) | King Addons for Elementor ≤ 51.1.36 | unknown |
| [CVE-2025-32660](entries/2025/030000/CVE-2025-32660) | JS Job Manager | 3.1 10.0 (Patchstack); 3.1 9.8 (NVD) | JS Job Manager ≤ 2.0.2 | unknown |
| [CVE-2025-48106](entries/2025/040000/CVE-2025-48106) | Clanora | 3.1 10.0 (Patchstack) | Clanora < 1.3.1 | 1.3.1 |
| [CVE-2025-49060](entries/2025/040000/CVE-2025-49060) | Wastia | 3.1 10.0 (Patchstack) | Wastia < 1.1.3 | 1.1.3 |
| [CVE-2025-49372](entries/2025/040000/CVE-2025-49372) | HAPPY | 3.1 10.0 (Patchstack) | HAPPY ≤ 1.0.7 | unknown |
| [CVE-2025-53283](entries/2025/050000/CVE-2025-53283) | Drop Uploader for CF7 | 3.1 10.0 (Patchstack) | Drop Uploader for CF7 ≤ 2.4.1 | unknown |
| [CVE-2025-60206](entries/2025/060000/CVE-2025-60206) | Alone | 3.1 10.0 (Patchstack) | Alone ≤ 7.8.3 | unknown |
| [CVE-2025-60207](entries/2025/060000/CVE-2025-60207) | Custom User Registration Fields for WooCommerce | 3.1 10.0 (Patchstack) | Custom User Registration Fields for WooCommerce ≤ 2.1.2 | unknown |
| [CVE-2025-60235](entries/2025/060000/CVE-2025-60235) | Support Ticket System for WooCommerce (Premium) | 3.1 10.0 (Patchstack) | Support Ticket System for WooCommerce (Premium) ≤ 2.0.7 | unknown |
| [CVE-2025-63314](entries/2025/060000/CVE-2025-63314) | Acora CMS | 3.1 10.0 (NVD) | Acora CMS v10.7.1 | unknown |
| [CVE-2025-69828](entries/2025/060000/CVE-2025-69828) | TMS Management Console | 3.1 10.0 (NVD) | TMS Management Console v6.3.7.27386.20250818 | unknown |
| [CVE-2026-67206](entries/2026/060000/CVE-2026-67206) | Wolf CMS | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Wolf CMS ≤ 0.8.3.1 | unknown |
| [CVE-2026-67208](entries/2026/060000/CVE-2026-67208) | Juggle | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Juggle ≤ 1.6.0 | unknown |
| [CVE-2026-67351](entries/2026/060000/CVE-2026-67351) | Serendipity | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Serendipity < 2.6.1 | 2.6.1 |
| [CVE-2026-67595](entries/2026/060000/CVE-2026-67595) 🦠 | VaahCMS | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | VaahCMS 2.0.0–2.3.4 | unknown |
| [CVE-2026-67611](entries/2026/060000/CVE-2026-67611) | OpenEMR | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenEMR ≤ 8.2.0 | unknown |
| [CVE-2026-68587](entries/2026/060000/CVE-2026-68587) 📄 | SiYuan | 4.0 9.2 (VulnCheck); 3.1 8.6 (VulnCheck) | SiYuan < v3.7.3 | v3.7.3 |
| [CVE-2026-69102](entries/2026/060000/CVE-2026-69102) 📄 | MaxKey | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | MaxKey | commit 6cda394 |
| [CVE-2026-71067](entries/2026/070000/CVE-2026-71067) 📄 | Oracle Agile PLM MCAD Connector | 3.1 8.8 (Oracle) | Oracle Agile PLM MCAD Connector 3.6 | unknown |
| [CVE-2026-71150](entries/2026/070000/CVE-2026-71150) 📄 | Oracle Hyperion Financial Management | 3.1 8.8 (Oracle) | Oracle Hyperion Financial Management 11.2.25.0.000 | unknown |
| [CVE-2026-71271](entries/2026/070000/CVE-2026-71271) 📄 | memos | 3.1 8.5 (TuranSec) | usememos memos | unknown |
| [CVE-2026-72856](entries/2026/070000/CVE-2026-72856) 📄 | Budibase | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Budibase < 3.40.0（自託管實例） | 3.40.0 |
| [CVE-2026-73532](entries/2026/070000/CVE-2026-73532) 🔥 🦠 📄 | Fluent Forms Pro | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Fluent Forms Pro 6.2.7（受篡改構建） | 6.2.8+ |
| [CVE-2026-73533](entries/2026/070000/CVE-2026-73533) 🔥 🦠 📄 | Ninja Tables Pro | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Ninja Tables Pro 5.2.11（受篡改構建） | 5.2.13+ |
| [CVE-2026-73680](entries/2026/070000/CVE-2026-73680) | Cockpit CMS | 3.1 8.8 (NVD) | Cockpit CMS ≤ 2.14.0 |  |
| [CVE-2026-76010](entries/2026/070000/CVE-2026-76010) 📄 | NextGEN Gallery | 3.1 8.8 (Wordfence) | NextGEN Gallery ≤ 4.4.1 | 4.5.0 |
| [CVE-2026-76913](entries/2026/070000/CVE-2026-76913) 📄 | NotrinosERP | 3.1 8.8 (GitHub_M) | NotrinosERP 1.0.0 至 1.1.0 之前版本 | 1.1.0 |
| [CVE-2026-76981](entries/2026/070000/CVE-2026-76981) 📄 | ManageEngine ADAudit Plus | 3.1 8.8 (Zohocorp) | ADAudit Plus 8711 之前版本 | 8711 |
| [CVE-2026-77931](entries/2026/070000/CVE-2026-77931) 📄 | MoviePilot | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | MoviePilot 至 3.1.5 | unknown |
| [CVE-2026-78262](entries/2026/070000/CVE-2026-78262) 📄 | WP Project Manager (WordPress plugin) | 3.1 9.8 (Patchstack) | WP Project Manager ≤ 4.0.6 | unknown |
| [CVE-2026-79774](entries/2026/070000/CVE-2026-79774) 📄 | Winter CMS | 4.0 9.3 (VulnCheck); 3.1 8.4 (VulnCheck) | Winter CMS 1.2.13 之前版本 | 1.2.13 |
| [CVE-2026-81534](entries/2026/080000/CVE-2026-81534) 📄 | Email Customizer for WooCommerce (Pro) | 3.1 8.8 (Wordfence) | Email Customizer for WooCommerce (Pro) ≤ 3.9.5 | unknown |
| [CVE-2026-82026](entries/2026/080000/CVE-2026-82026) 📄 | Radar | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Radar 1.12.2 之前版本 | 1.12.2 |
| [CVE-2026-83363](entries/2026/080000/CVE-2026-83363) 📄 | Oracle Contract Lifecycle Management for Public Sector | 3.1 8.8 (Oracle) | Oracle E-Business Suite 12.2.3–12.2.15（Award/PO 元件） | unknown |
| [CVE-2026-83393](entries/2026/080000/CVE-2026-83393) 📄 | Oracle Product Hub | 3.1 8.5 (Oracle) | Oracle Product Hub 12.2.3–12.2.15（Internal Operations 元件） | unknown |
| [CVE-2026-83402](entries/2026/080000/CVE-2026-83402) 📄 | Oracle Identity Manager | 3.1 8.8 (Oracle) | Oracle Identity Manager 12.2.1.4.0、14.1.2.1.0（OIM Legacy UI 元件） | unknown |
| [CVE-2026-85295](entries/2026/080000/CVE-2026-85295) 📄 | Chartbrew | 3.1 9.8 (GitHub) | Chartbrew 5.2.3 之前版本 | 5.2.3 |
| [CVE-2026-85632](entries/2026/080000/CVE-2026-85632) 📄 | WooCommerce Virtual POS Module | 3.1 9.1 (USOM) | Sipay WooCommerce Virtual POS Module 26.8.3 至 26.9.1 之前版本 | 26.9.1 |
| [CVE-2026-85659](entries/2026/080000/CVE-2026-85659) 📄 | PilotPress (WordPress plugin) | 3.1 8.8 (Wordfence) | PilotPress WordPress 外掛 2.0.43 及之前版本 | unknown |
| [CVE-2026-85714](entries/2026/080000/CVE-2026-85714) 📄 | Stirling-PDF | 3.1 9.1 (GitHub) | Stirling-PDF 2.13.2 之前版本（預設 H2 資料庫與安全模式） | 2.13.2 |
| [CVE-2026-87251](entries/2026/080000/CVE-2026-87251) 📄 | Oracle Access Manager | 3.1 9.8 (Oracle) | Oracle Access Manager 12.2.1.4.0、14.1.2.1.0（Authentication Engine） | unknown |
| [CVE-2026-87263](entries/2026/080000/CVE-2026-87263) 📄 | Oracle Business Intelligence Enterprise Edition | 3.1 8.8 (Oracle) | Oracle Business Intelligence Enterprise Edition 8.2.0.0.0、26.01.0.0.0（Analytics Server） | unknown |
| [CVE-2023-54424](entries/2023/050000/CVE-2023-54424) 📄 | JIESHUN JieLink+ Intelligent Terminal Operation Platform | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | JieLink+ Intelligent Terminal Operation Platform（影響版本未註明） | unknown |
| [CVE-2023-54425](entries/2023/050000/CVE-2023-54425) 🔥 📄 | Kedacom Phoenix Surveillance Platform | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Kedacom Phoenix surveillance platform streaming media server through 1R2SP8Fix5L | unknown |
| [CVE-2026-69178](entries/2026/060000/CVE-2026-69178) 📄 | TastyIgniter | 3.1 9.1 (GHSA) | tastyigniter/tastyigniter < 4.3.1 | 4.3.1 |
| [CVE-2026-69179](entries/2026/060000/CVE-2026-69179) 📄 | TastyIgniter | 3.1 9.1 (GHSA) | tastyigniter/tastyigniter < 4.3.1 | 4.3.1 |
| [CVE-2026-91241](entries/2026/090000/CVE-2026-91241) 📄 | Oracle Business Intelligence Enterprise Edition | 3.1 9.1 (Oracle) | Oracle Business Intelligence Enterprise Edition 8.2.0.0.0、12.2.1.4.0、26.01.0.0.0（Analytics Web Administration） | unknown |
| [CVE-2026-139990](entries/2026/130000/CVE-2026-139990) 📄 | GLPI | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | GLPI 11.0.0–11.0.8 | 11.0.9 |
| [CVE-2026-89435](entries/2026/080000/CVE-2026-89435) 📄 | Formidable Forms (WordPress plugin) | 3.1 8.8 (Wordfence) | Formidable Forms 6.35 及之前版本（僅免費版，未安裝 Formidable Pro 的網站） | unknown |
| [CVE-2026-9273](entries/2026/000000/CVE-2026-9273) 📄 | Kadence Memberships | 3.1 9.3 (Wordfence) | Kadence Memberships（WordPress）4.0.0 及之前版本 | 4.0.1 |
| [CVE-2026-93584](entries/2026/090000/CVE-2026-93584) 📄 | OTRS | 3.1 8.6 (OTRS) | OTRS 2024.3.1–2026.8.1（Survey 元件） | unknown |
| [CVE-2026-96408](entries/2026/090000/CVE-2026-96408) 📄 | Movable Type | 4.0 9.3 (JPCERT); 3.0 9.4 (JPCERT) | Movable Type（升級腳本） | unknown |
| [CVE-2026-97291](entries/2026/090000/CVE-2026-97291) | Schema & Structured Data for WP & AMP | 3.1 8.8 (Patchstack) | Schema & Structured Data for WP & AMP ≤ 1.66 | unknown |
| [CVE-2026-97657](entries/2026/090000/CVE-2026-97657) | Abandoned Cart Pro for WooCommerce | 3.1 9.8 (Wordfence) | Abandoned Cart Pro for WooCommerce ≤ 10.8.0 | unknown |
| [CVE-2026-30956](entries/2026/030000/CVE-2026-30956) 📄 | OneUptime | 3.1 9.9 (GHSA) | OneUptime 10.0.21 之前版本 | 10.0.21 |
| [CVE-2026-125855](entries/2026/120000/CVE-2026-125855) 📄 | ELEX WordPress HelpDesk & Customer Ticketing System | 3.1 9.8 (Patchstack) | ELEX WordPress HelpDesk & Customer Ticketing System ≤ 3.3.9 | 3.4.0 |
| [CVE-2026-125615](entries/2026/120000/CVE-2026-125615) 🔥 📄 | Movable Type | 3.0 9.8 (JPCERT/CC); 4.0 9.3 (JPCERT/CC) | Movable Type / Movable Type Advanced 9.3.1 及之前（9.3 系）、9.0.11 及之前（9.0 系）、8.8.7 及之前（8.8 系）；Movable Type Premium / Premium Advanced Edition 同系版本；EOL 版本 3.3 起全部 | 9.3.2、9.0.12、8.8.8；Movable Type Premium 9.3.2、9.0.12、2.20 |
| [CVE-2026-133349](entries/2026/130000/CVE-2026-133349) 🔥 📄 | EDocman | 4.0 8.7 (Joomla) | EDocman 4.3 之前版本（Joomla 擴充套件 com_edocman） | 4.3 |
| [CVE-2026-91622](entries/2026/090000/CVE-2026-91622) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 9.3 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4 | unknown |
| [CVE-2026-101594](entries/2026/100000/CVE-2026-101594) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 8.8 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4 | unknown |
| [CVE-2026-101596](entries/2026/100000/CVE-2026-101596) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 8.8 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4 | unknown |
| [CVE-2026-121351](entries/2026/120000/CVE-2026-121351) 📄 | Adobe Connect | 3.1 10.0 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121352](entries/2026/120000/CVE-2026-121352) 📄 | Adobe Connect | 3.1 10.0 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121353](entries/2026/120000/CVE-2026-121353) 📄 | Adobe Connect | 3.1 10.0 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121354](entries/2026/120000/CVE-2026-121354) 📄 | Adobe Connect | 3.1 9.9 (Adobe); 3.1 7.7 (NVD) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121355](entries/2026/120000/CVE-2026-121355) 📄 | Adobe Connect | 3.1 9.1 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121356](entries/2026/120000/CVE-2026-121356) 📄 | Adobe Connect | 3.1 10.0 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121887](entries/2026/120000/CVE-2026-121887) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121894](entries/2026/120000/CVE-2026-121894) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121896](entries/2026/120000/CVE-2026-121896) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121898](entries/2026/120000/CVE-2026-121898) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121902](entries/2026/120000/CVE-2026-121902) 📄 | Adobe Connect | 3.1 9.4 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121904](entries/2026/120000/CVE-2026-121904) 📄 | Adobe Connect | 3.1 9.6 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121906](entries/2026/120000/CVE-2026-121906) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121908](entries/2026/120000/CVE-2026-121908) 📄 | Adobe Connect | 3.1 9.9 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-121913](entries/2026/120000/CVE-2026-121913) 📄 | Adobe Connect | 3.1 8.8 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-122102](entries/2026/120000/CVE-2026-122102) 📄 | Adobe Connect | 3.1 8.7 (Adobe) | Adobe Connect 12.12 及之前版本 | unknown |
| [CVE-2026-135399](entries/2026/130000/CVE-2026-135399) 📄 | Ever Gauzy | 3.1 8.8 (GHSA) | Ever Gauzy 111.42.10 之前版本 | 111.42.10 |
| [CVE-2026-76075](entries/2026/070000/CVE-2026-76075) 📄 | Warehouse Cargo | 3.1 8.8 (Wordfence) | Warehouse Cargo ≤2.7.4 | 2.7.5 |
| [CVE-2026-82490](entries/2026/080000/CVE-2026-82490) 📄 | openIMIS | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | openIMIS before 2026-10 | 2026-10 |
| [CVE-2026-82491](entries/2026/080000/CVE-2026-82491) 📄 | openIMIS | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | openIMIS before 2026-10 | 2026-10 |
| [CVE-2026-82492](entries/2026/080000/CVE-2026-82492) 📄 | openIMIS | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | openIMIS before 2026-10 | 2026-10 |
| [CVE-2026-137467](entries/2026/130000/CVE-2026-137467) 📄 | SiYuan | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | SiYuan <3.8.11 | 3.8.11 |
| [CVE-2026-91579](entries/2026/090000/CVE-2026-91579) 📄 | Oracle BI Publisher | 3.1 8.8 (Oracle) | Oracle BI Publisher 8.2.0.0.0, 12.2.1.4.0, 26.01.0.0.0 |  |
| [CVE-2026-137585](entries/2026/130000/CVE-2026-137585) 📄 | Bazarr | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | Bazarr 1.4.4–<1.6.1-beta.29 (Windows) | v1.6.1-beta.29 |
| [CVE-2026-115935](entries/2026/110000/CVE-2026-115935) 📄 | Craft CMS | 4.0 8.7 (GHSA); 3.1 8.8 (GHSA) | Craft CMS 4.0.0–4.18.8、5.0.0–5.11.1 | 4.18.9 / 5.11.2 |
| [CVE-2026-133525](entries/2026/130000/CVE-2026-133525) 📄 | Fusion Builder | 3.1 8.8 (Patchstack) | Fusion Builder <3.17.1 | 3.17.1 |
| [CVE-2026-134705](entries/2026/130000/CVE-2026-134705) | miniOrange OTP Verification | 3.1 8.8 (Patchstack) | miniorange-otp-verification ≤5.6.2 |  |
| [CVE-2026-134708](entries/2026/130000/CVE-2026-134708) | Video Share VOD | 3.1 8.6 (Patchstack) | Video Share VOD ≤3.15.1 |  |
| [CVE-2026-134716](entries/2026/130000/CVE-2026-134716) | Ninja Charts | 3.1 8.8 (Patchstack) | Ninja Charts ≤3.5.0 |  |
| [CVE-2026-134986](entries/2026/130000/CVE-2026-134986) | SureCart | 3.1 8.8 (Patchstack) | SureCart ≤4.13.1 |  |
| [CVE-2026-136240](entries/2026/130000/CVE-2026-136240) | PDF Invoice for WooCommerce + Drag and Drop Template Builder | 3.1 9.1 (Wordfence) | PDF Invoice for WooCommerce ≤7.2.0 | 7.2.1 |
| [CVE-2026-137526](entries/2026/130000/CVE-2026-137526) | ToolJet | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | ToolJet <3.21.96-LTS | 3.21.96-LTS |
| [moxa-mgate-5121-2026-arping-command-injection](entries/misc/moxa-mgate-5121-2026-arping-command-injection) 📄 | Moxa MGate 5121 | 3.1 9.8 (0day Rubbish) | Moxa MGate 5121 series，firmware MGate-5121-series-firmware-v2.0（MGate 5123 同一 sysman、MGate 5192 同根因亦受影響） | 無修復 |
| [moxa-mgate-5121-2026-diff-command-injection](entries/misc/moxa-mgate-5121-2026-diff-command-injection) 📄 | Moxa MGate 5121 | 3.1 9.8 (0day Rubbish) | Moxa MGate 5121 series，firmware MGate-5121-series-firmware-v2.0（MGate 5123 同一 sysman、MGate 5192 同根因亦受影響） | 無修復 |
| [CVE-2026-140385](entries/2026/140000/CVE-2026-140385) 📄 | phpMyFAQ | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | phpMyFAQ 4.1.7 before 4.1.12 | 4.1.12 |
| [CVE-2026-124997](entries/2026/120000/CVE-2026-124997) 📄 | WP Remote Users Sync | 3.1 9.8 (Wordfence) | WP Remote Users Sync ≤ 2.3.0 | 2.4.0 |
| [CVE-2026-141599](entries/2026/140000/CVE-2026-141599) 📄 | Trigger.dev | 4.0 8.7 (VulnCheck); 3.1 8.3 (GHSA) | Trigger.dev 4.5.1–4.8.9 | 4.8.10 |
| [CVE-2026-119067](entries/2026/110000/CVE-2026-119067) 📄 | Uploadcare File Uploader and Adaptive Delivery | 3.1 8.8 (Wordfence) | Uploadcare File Uploader and Adaptive Delivery <=3.1.0 | unknown |
| [CVE-2026-119231](entries/2026/110000/CVE-2026-119231) 📄 | 3D Print Pricing Calculator | 3.1 9.1 (Wordfence) | 3D Print Pricing Calculator <=1.4.8.9 | 1.4.9.0 |
| [CVE-2026-141590](entries/2026/140000/CVE-2026-141590) 📄 | LimeSurvey | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | LimeSurvey 6.16.0 至 7.10.0 之前版本 | 7.10.0 |
| [CVE-2026-125670](entries/2026/120000/CVE-2026-125670) | ManageEngine ADManager Plus | 3.1 8.8 (Zohocorp) | ADManager Plus 8050 之前版本 | 8050 |
| [CVE-2026-125682](entries/2026/120000/CVE-2026-125682) | ManageEngine ADManager Plus | 3.1 8.8 (Zohocorp) | ADManager Plus 8043 之前版本 | 8043 |
| [CVE-2026-125684](entries/2026/120000/CVE-2026-125684) | ManageEngine ADManager Plus | 3.1 8.8 (Zohocorp) | ADManager Plus 8043 之前版本 | 8043 |
| [CVE-2026-125692](entries/2026/120000/CVE-2026-125692) | ManageEngine ADManager Plus | 3.1 8.5 (Zohocorp) | ADManager Plus 8043 之前版本 | 8043 |
| [CVE-2026-142005](entries/2026/140000/CVE-2026-142005) | Wren:AM | 3.1 9.8 (GHSA) | Wren:AM 15.3.0 及之前版本 | 15.3.1 |
| [CVE-2026-136043](entries/2026/130000/CVE-2026-136043) | ShopApper Mobile App for WooCommerce | 3.1 9.8 (Patchstack) | Mobile App for WooCommerce ≤ 0.5.1 | 0.5.2 |
| [CVE-2026-142098](entries/2026/140000/CVE-2026-142098) | Datenstrom Yellow | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Datenstrom Yellow 0.8.6 至 1.0.7 之前版本 | 1.0.7 |
| [CVE-2026-77612](entries/2026/070000/CVE-2026-77612) 📄 | TastyIgniter | 3.1 9.1 (GHSA) | TastyIgniter 4.0.0–<4.3.1 | 4.3.1 |
| [CVE-2026-104695](entries/2026/100000/CVE-2026-104695) | Smart Mite Web Konsol | 3.1 9.8 (USOM) | Smart Mite Web Konsol < v1.1.0 | v1.1.0 |
| [CVE-2026-140389](entries/2026/140000/CVE-2026-140389) 📄 | phpMyFAQ | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | phpMyFAQ 4.1.11 | 4.1.12 |
| [CVE-2026-69180](entries/2026/060000/CVE-2026-69180) | TastyIgniter | 3.1 8.6 (GHSA) | TastyIgniter 4.0.0 to < 4.3.1 | 4.3.1 |
| [CVE-2026-85253](entries/2026/080000/CVE-2026-85253) | SailPoint IdentityIQ | 3.1 8.8 (SailPoint) | IdentityIQ all versions |  |
| [CVE-2026-137330](entries/2026/130000/CVE-2026-137330) 🔥 | vBulletin | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | vBulletin 6.2.2 / 6.2.3 / 6.2.4 之前（未打 Patch Level 1） | 6.2.2 Patch Level 1、6.2.3 Patch Level 1、6.2.4 Patch Level 1 |
| [CVE-2026-142239](entries/2026/140000/CVE-2026-142239) 📄 | SimpleSAMLphp SAML2 | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | SimpleSAMLphp SAML2 library before 5.0.14, 6.1.11, 6.2.9, 6.3.5, 7.0.0-rc6 | 5.0.14 / 6.1.11 / 6.2.9 / 6.3.5 / 7.0.0-rc6 |
| [CVE-2026-142241](entries/2026/140000/CVE-2026-142241) 📄 | Mljar Mercury | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | Mercury 3.0.1 before 3.2.12（> 3.0, <= 3.2.11） | 3.2.12 |
| [CVE-2026-142489](entries/2026/140000/CVE-2026-142489) | Weborf | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Weborf < 1.8 | 1.8 |
| [CVE-2026-122067](entries/2026/120000/CVE-2026-122067) 📄 | Drupal REST & JSON API Authentication | 3.1 8.6 (Drupal) | REST & JSON API Authentication through 3.2.1 | unknown |
| [CVE-2026-133342](entries/2026/130000/CVE-2026-133342) 🔥 📄 | Events Booking (Joomla extension) | 4.0 8.7 (Joomla) | Events Booking < 5.12.0（5.x）；< 4.9.7（Joomla 3，4.x） | 5.12.0 / 4.9.7 |
| [CVE-2026-142275](entries/2026/140000/CVE-2026-142275) | Filestash | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Filestash before commit a634722 | commit a634722 |
| [CVE-2026-142278](entries/2026/140000/CVE-2026-142278) | Papermerge Core | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Papermerge Core 3.6.0a5 through 3.6.0a16 | unknown |
| [CVE-2026-142319](entries/2026/140000/CVE-2026-142319) | Palmr | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Palmr through 3.3.2-beta | unknown |
| [CVE-2026-142488](entries/2026/140000/CVE-2026-142488) | Weborf | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | Weborf before 1.8 | 1.8 |
| [CVE-2026-48738](entries/2026/040000/CVE-2026-48738) 📄 | Coolify | 3.1 8.5 (GHSA) | Coolify >= 4.0.0, < 4.1.1 | 4.1.1 |
| [CVE-2026-48739](entries/2026/040000/CVE-2026-48739) 📄 | Coolify | 3.1 9.9 (GHSA) | Coolify >= 4.0.0, < 4.1.1 | 4.1.1 |
| [CVE-2026-48742](entries/2026/040000/CVE-2026-48742) 📄 | Coolify | 3.1 8.8 (GHSA); 3.1 9.9 (NVD) | Coolify >= 4.0.0, < 4.1.1 | 4.1.1 |
| [CVE-2026-59737](entries/2026/050000/CVE-2026-59737) 📄 | Coolify | 3.1 9.9 (GHSA) | Coolify >= 4.0.0-beta.436, < 4.2.0 | 4.2.0 |
| [CVE-2026-123210](entries/2026/120000/CVE-2026-123210) 📄 | Joomla | 4.0 8.9 (Joomla) | Joomla 4.0.0–5.4.10 / 6.0.0–6.2.0 | 5.4.11 / 6.2.1 |
| [CVE-2026-133339](entries/2026/130000/CVE-2026-133339) 📄 | Joomla Visforms | 4.0 8.6 (Joomla) | Visforms 1.0.0–5.6.5 / 6.0.0–6.2.2 | 5.6.6 / 6.2.3 |
| [CVE-2026-142150](entries/2026/140000/CVE-2026-142150) | CodeIgniter4 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | CodeIgniter4 before 4.7.6 | 4.7.6 |
| [CVE-2026-142209](entries/2026/140000/CVE-2026-142209) | sabre/dav | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | sabre/dav through 4.7.1 |  |
| [CVE-2026-32760](entries/2026/030000/CVE-2026-32760) | File Browser | 4.0 10.0 (security-advisories@github.com); 3.1 9.8 (nvd@nist.gov) | File Browser <= 2.61.2（signup = true 且預設 perm.admin = true） | 2.62.0 |
| [CVE-2026-49259](entries/2026/040000/CVE-2026-49259) | NukeViet CMS | 3.1 8.7 (security-advisories@github.com) | NukeViet CMS 4.x–< 4.5.09 | 4.5.09 |
| [CVE-2026-92122](entries/2026/090000/CVE-2026-92122) | Jenkins Script Security Plugin | 3.1 8.8 (134c704f-9b21-4f2e-91b3-4a467353bcc0) | Script Security Plugin <= 1415.v9a_f9b_3a_c253d | 1422.v06869826dd9b_ |
| [CVE-2026-101813](entries/2026/100000/CVE-2026-101813) | Oracle E-Business Suite | 3.1 8.8 (secalert_us@oracle.com) | Oracle E-Business Suite 12.2.3–12.2.15（Engineering／Change Management） |  |
| [CVE-2026-126756](entries/2026/120000/CVE-2026-126756) | Listdom (WordPress plugin) | 3.1 9.8 (security@wordfence.com) | Listdom <= 6.4.0 | 6.5.0 |
| [CVE-2026-138114](entries/2026/130000/CVE-2026-138114) | Devolutions Server | 4.0 9.1 (Devolutions); 3.1 9.1 (security-advisories@github.com) | Devolutions Server 2026.3.15.0 and earlier (2026.2.25.0 and earlier) | 2026.3.16.0 or higher (2026.2.26.0 or higher for 2026.2 line) |
| [CVE-2026-136612](entries/2026/130000/CVE-2026-136612) | Kiali | 3.1 8.8 (secalert@redhat.com) | Kiali（NVD／GHSA 未載明受影響版本範圍） | 修復版見 RHSA-2026:107028–107033（本輪未直讀核實） |
| [CVE-2026-142693](entries/2026/140000/CVE-2026-142693) | walt.id Wallet API | 3.1 8.6 (disclosure@vulncheck.com); 4.0 7.7 (disclosure@vulncheck.com) | walt.id Wallet API v2 < 1.2.1 | 1.2.1 |
| [CVE-2026-142691](entries/2026/140000/CVE-2026-142691) | Dolibarr ERP CRM | 4.0 9.2 (disclosure@vulncheck.com); 3.1 8.1 (disclosure@vulncheck.com) | Dolibarr ERP CRM 8.0.0–24.0.4 | PR |
| [CVE-2026-85027](entries/2026/080000/CVE-2026-85027) | IBM InfoSphere Information Server | 3.1 8.8 (psirt@us.ibm.com) | 11.7.0.0–11.7.1.6 | 11.7.1.6 Service Pack 4（IBM 通告 node/7297549） |
| [CVE-2026-119356](entries/2026/110000/CVE-2026-119356) | IBM Concert | 3.1 9.1 (psirt@us.ibm.com) | IBM Concert 1.0–3.0.1.1 | 未載明（IBM 通告 node/7297667） |
| [CVE-2026-59543](entries/2026/050000/CVE-2026-59543) | Advanced Views | 3.1 9.9 (audit@patchstack.com) | Advanced Views ≤3.8.11 | 未載明（見 Patchstack 通告） |
| [CVE-2026-60112](entries/2026/060000/CVE-2026-60112) | AMMOS Instrument Toolkit (AIT) GUI | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | AMMOS Instrument Toolkit (AIT) GUI 2.5.1 之前版本 | 2.5.1 |
| [CVE-2026-61511](entries/2026/060000/CVE-2026-61511) | vBulletin | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | vBulletin 5.x–5.7.5、6.x–6.2.1 | 6.2.2（5.x 見 vBulletin 安全補丁通告） |
| [CVE-2026-61564](entries/2026/060000/CVE-2026-61564) | AVideo | 3.1 10.0 (security-advisories@github.com) | AVideo 8.1.0 之前版本 | v8.1.0 |
| [CVE-2026-61567](entries/2026/060000/CVE-2026-61567) | AVideo | 3.1 10.0 (security-advisories@github.com) | AVideo 8.1.0 之前版本 | v8.1.0 |
| [CVE-2026-61991](entries/2026/060000/CVE-2026-61991) | AjaxLoadMore Cache | 3.1 10.0 (audit@patchstack.com) | AjaxLoadMore Cache ≤3.1.1 | 未載明（見 Patchstack 通告） |
| [CVE-2026-61998](entries/2026/060000/CVE-2026-61998) | Le Truffe | 3.1 9.8 (audit@patchstack.com) | Le Truffe ≤1.1.7 | 未載明（見 Patchstack 通告） |
| [CVE-2026-62011](entries/2026/060000/CVE-2026-62011) | Bonbon | 3.1 9.8 (audit@patchstack.com) | Bonbon ≤1.11 | 未載明（見 Patchstack 通告） |
| [CVE-2026-62013](entries/2026/060000/CVE-2026-62013) | Edge Decor | 3.1 9.8 (audit@patchstack.com) | Edge Decor ≤2.9 | 未載明（見 Patchstack 通告） |
| [CVE-2026-62014](entries/2026/060000/CVE-2026-62014) | EmojiNation | 3.1 9.8 (audit@patchstack.com) | EmojiNation ≤1.0.12 | 未載明（見 Patchstack 通告） |
| [CVE-2026-62017](entries/2026/060000/CVE-2026-62017) | Good Homes | 3.1 9.8 (audit@patchstack.com) | Good Homes ≤1.3.13 | 未載明（見 Patchstack 通告） |
| [CVE-2026-65548](entries/2026/060000/CVE-2026-65548) | Betheme | 3.1 9.9 (audit@patchstack.com) | Betheme ≤28.4.2 | 未載明（見 Patchstack 通告） |
| [CVE-2026-71550](entries/2026/070000/CVE-2026-71550) | SuiteCRM | 3.1 9.9 (security-advisories@github.com) | SuiteCRM 7.15.2 之前、8.10.2 之前版本 | 7.15.2、8.10.2 |
| [CVE-2026-18543](entries/2026/010000/CVE-2026-18543) 📄 | GoAnywhere MFT | 3.1 9.3 (df4dee71-de3a-4139-9588-11b62fe6c0ff) | GoAnywhere MFT（未載明版本範圍，見 Fortra FI-2026-021） | 未載明（見 Fortra FI-2026-021） |
| [CVE-2026-56660](entries/2026/050000/CVE-2026-56660) 📄 | GetSimple CMS CE | 3.1 9.1 (security-advisories@github.com) | GetSimple CMS CE 1.5 之前版本 | 1.5 |
| [CVE-2026-56828](entries/2026/050000/CVE-2026-56828) 📄 | Shopper | 3.1 8.8 (security-advisories@github.com) | Shopper 2.8.0–2.8.1 | 未載明（見 GHSA-j328-xmgp-j4q3） |
| [CVE-2026-58256](entries/2026/050000/CVE-2026-58256) 📄 | GRR | 3.1 9.1 (security-advisories@github.com) | GRR 4.5.0 之前版本 | 4.5.0 |
| [CVE-2026-59177](entries/2026/050000/CVE-2026-59177) 📄 | ESPHome Device Builder | 3.1 8.8 (security-advisories@github.com) | ESPHome Device Builder 1.0.10 之前版本 | 1.0.10 |
| [CVE-2026-62018](entries/2026/060000/CVE-2026-62018) 📄 | Gunslinger | 3.1 9.8 (audit@patchstack.com) | Gunslinger ≤1.11 | 未載明（見 Patchstack 通告） |
| [CVE-2026-63229](entries/2026/060000/CVE-2026-63229) 📄 | Koollab LMS | 3.1 9.1 (5f57b9bf-260d-4433-bf07-b6a79e9bb7d4) | Koollab LMS（未載明版本範圍，見 CSA AL-2026-094） | 未載明（見 CSA AL-2026-094） |
| [CVE-2026-65571](entries/2026/060000/CVE-2026-65571) 📄 | 69 Clothing | 3.1 9.8 (audit@patchstack.com) | 69 Clothing ≤1.2.11.1 | 未載明（見 Patchstack 通告） |
| [CVE-2026-65578](entries/2026/060000/CVE-2026-65578) 📄 | Agora | 3.1 9.8 (audit@patchstack.com) | Agora ≤1.9 | 未載明（見 Patchstack 通告） |
| [CVE-2026-65581](entries/2026/060000/CVE-2026-65581) 📄 | AI ANN | 3.1 9.8 (audit@patchstack.com) | AI ANN ≤1.29.0 | 未載明（見 Patchstack 通告） |
| [CVE-2026-66052](entries/2026/060000/CVE-2026-66052) 📄 | Comviva Revenue Plus | 3.1 8.8 (disclosure@vulncheck.com); 4.0 8.7 (disclosure@vulncheck.com) | Comviva Revenue Plus 3.0.0 | 未載明（產品已終止支援，見 Comviva 終止支援通知） |
| [CVE-2026-66613](entries/2026/060000/CVE-2026-66613) 📄 | JetEngine | 3.1 9.8 (audit@patchstack.com) | JetEngine ≤3.8.14 | 未載明（見 Patchstack 通告） |
| [CVE-2026-66682](entries/2026/060000/CVE-2026-66682) 📄 | Abandoned Cart Pro for WooCommerce | 3.1 9.8 (audit@patchstack.com) | Abandoned Cart Pro for WooCommerce ≤10.4.0 | 未載明（見 Patchstack 通告） |
| [CVE-2026-71965](entries/2026/070000/CVE-2026-71965) 📄 | CyberPanel | 3.1 8.8 (disclosure@vulncheck.com); 4.0 8.7 (disclosure@vulncheck.com) | CyberPanel 2.4.3 | 修復提交 eca0c3c |
| [CVE-2026-58072](entries/2026/050000/CVE-2026-58072) 🔥 📄 | Veeam Service Provider Console | 4.0 9.0 (support@hackerone.com) | Veeam Service Provider Console 9.2.1.33875 及之前全部 v9 構建 | 9.3.0.35057 |
| [CVE-2026-58073](entries/2026/050000/CVE-2026-58073) 🔥 📄 | Veeam Service Provider Console | 4.0 9.5 (support@hackerone.com) | Veeam Service Provider Console 9.2.1.33875 及之前全部 v9 構建 | 9.3.0.35057 |
| [CVE-2026-59185](entries/2026/050000/CVE-2026-59185) 📄 | identrail | 3.1 8.5 (security-advisories@github.com) | identrail 1.0.2 之前版本 | 1.0.2 |
| [CVE-2026-65895](entries/2026/060000/CVE-2026-65895) 📄 | Grav API Plugin | 3.1 8.5 (disclosure@vulncheck.com); 4.0 8.2 (disclosure@vulncheck.com) | Grav API Plugin 1.0.10 之前版本 | 1.0.10 |
| [CVE-2026-141455](entries/2026/140000/CVE-2026-141455) | WP Event Aggregator | 3.1 9.8 (security@wordfence.com) | WP Event Aggregator ≤ 1.9.5 | 1.9.6 |
| [CVE-2026-93644](entries/2026/090000/CVE-2026-93644) 📄 | Zimbra Collaboration Suite | 3.1 8.6 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.16–10.1.22 |  |
| [CVE-2026-93646](entries/2026/090000/CVE-2026-93646) 📄 | Zimbra Collaboration Suite | 3.1 9.8 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.16–10.1.20（OnlyOffice／Document Editing 啟用） | 10.1.21（僅封堵公開 DocBuilder 路徑，未改底層授權邏輯） |
| [CVE-2026-93648](entries/2026/090000/CVE-2026-93648) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22 |  |
| [CVE-2026-137834](entries/2026/130000/CVE-2026-137834) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Classic Web Client） |  |
| [CVE-2026-137835](entries/2026/130000/CVE-2026-137835) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Attach Mail Zimlet 啟用） |  |
| [CVE-2026-137836](entries/2026/130000/CVE-2026-137836) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22 |  |
| [CVE-2026-137837](entries/2026/130000/CVE-2026-137837) | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22 |  |
| [CVE-2026-137838](entries/2026/130000/CVE-2026-137838) 📄 | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Standard HTML client） |  |
| [CVE-2026-137839](entries/2026/130000/CVE-2026-137839) | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Standard HTML client） |  |
| [CVE-2026-137840](entries/2026/130000/CVE-2026-137840) | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22 |  |
| [CVE-2026-137841](entries/2026/130000/CVE-2026-137841) | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Classic Web Client） |  |
| [CVE-2026-10632](entries/2026/010000/CVE-2026-10632) 📄 | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.16 已確認 | 10.1.17 |
| [CVE-2026-93639](entries/2026/090000/CVE-2026-93639) 📄 | Zimbra Collaboration Suite | 3.1 8.7 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0、10.1.16 已確認；10.1.20–10.1.22 仍有缺陷 | 無公開修復 |
| [CVE-2026-93641](entries/2026/090000/CVE-2026-93641) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.21 之前版本 | 10.1.21 |
| [CVE-2026-93642](entries/2026/090000/CVE-2026-93642) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.21 之前版本 | 10.1.21 |
| [CVE-2026-93643](entries/2026/090000/CVE-2026-93643) 📄 | Zimbra Collaboration Suite | 3.1 9.8 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.16–10.1.22（OnlyOffice／Document Editing 啟用） | 無完整確認修復 |
| [CVE-2026-93647](entries/2026/090000/CVE-2026-93647) 📄 | Zimbra Collaboration Suite | 3.1 9.3 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.21 之前版本 | 10.1.21 |
| [CVE-2026-137848](entries/2026/130000/CVE-2026-137848) 📄 | Zimbra Collaboration Suite | 3.1 8.8 (cve@rapid7.com) | Zimbra Collaboration Suite 10.1.0–10.1.22（Archiving and Discovery 啟用） | 無確認修復 |
| [CVE-2026-10054](entries/2026/010000/CVE-2026-10054) 📄 | Eclipse Theia | 3.1 8.8 (emo@eclipse.org) | @theia/core / @theia/terminal 1.8.1–1.72.x | 1.73.0 |
| [CVE-2026-10055](entries/2026/010000/CVE-2026-10055) 📄 | Eclipse Theia | 3.1 8.5 (emo@eclipse.org) | @theia/core / @theia/request 1.26.0–1.72.x | 1.73.0 |
| [CVE-2026-57862](entries/2026/050000/CVE-2026-57862) | Kanboard | 3.1 8.5 (disclosure@vulncheck.com); 4.0 8.4 (disclosure@vulncheck.com) | Kanboard 1.2.52 and prior |  |
| [CVE-2026-143966](entries/2026/140000/CVE-2026-143966) | Nik Voice Ticketing AI (WordPress plugin) | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | Nik Voice Ticketing AI before 1.2.5 | 1.2.5 |
| [CVE-2026-77291](entries/2026/070000/CVE-2026-77291) | Janssen Project | 3.1 9.3 (security-advisories@github.com) | Janssen Project < 2.2.0 | 2.2.0 |
| [CVE-2026-96433](entries/2026/090000/CVE-2026-96433) | Grafana Snowflake datasource plugin | 3.1 8.7 (security@grafana.com) | Grafana Snowflake datasource plugin < 1.17.0 | 1.17.0 |
| [CVE-2026-144268](entries/2026/140000/CVE-2026-144268) | Zealot | 4.0 8.7 (disclosure@vulncheck.com); 3.1 8.8 (disclosure@vulncheck.com) | Zealot 5.3.0 - 6.2.2 | 未發版（修復提交 07d3bf5d，已合併 2026-12-02） |
| [CVE-2026-18155](entries/2026/010000/CVE-2026-18155) | Financial Transaction Manager (FTM) | 3.1 9.6 (psirt@us.ibm.com) | IBM FTM 4.0.6.0 - 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, 4.0.11.0 - 4.0.11.1 | 未公佈 |
| [CVE-2026-18168](entries/2026/010000/CVE-2026-18168) | Financial Transaction Manager (FTM) | 3.1 9.8 (psirt@us.ibm.com) | IBM FTM 4.0.6.0 - 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, 4.0.11.0 - 4.0.11.1 | 未公佈 |
| [CVE-2026-101863](entries/2026/100000/CVE-2026-101863) 📄 | EUSurvey | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | EUSurvey 1.5.5–1.6 | commit d5295d5 |
| [CVE-2026-102092](entries/2026/100000/CVE-2026-102092) 📄 | Kiteworks Core | 3.1 8.7 (GHSA) | Kiteworks Core < 9.5.0 | 9.5.0 |
| [CVE-2026-102100](entries/2026/100000/CVE-2026-102100) 📄 | Kiteworks Core | 3.1 8.7 (GHSA) | Kiteworks Core < 9.5.0 | 9.5.0 |
| [CVE-2026-102115](entries/2026/100000/CVE-2026-102115) 📄 | Kiteworks Core | 3.1 9.8 (GHSA) | Kiteworks Core < 9.5.0 | 9.5.0 |
| [CVE-2026-102120](entries/2026/100000/CVE-2026-102120) 📄 | Kiteworks Core | 3.1 8.8 (GHSA) | Kiteworks Core < 9.5.1 | 9.5.1 |
| [CVE-2026-102121](entries/2026/100000/CVE-2026-102121) 📄 | Kiteworks Secure Data Forms | 3.1 8.6 (GHSA) | Kiteworks Secure Data Forms < 9.5.1 | 9.5.1 |
| [CVE-2026-102125](entries/2026/100000/CVE-2026-102125) 📄 | Kiteworks Core | 3.1 8.8 (GHSA) | Kiteworks Core < 9.5.0 | 9.5.0 |
| [CVE-2026-102147](entries/2026/100000/CVE-2026-102147) 📄 | Kiteworks Core | 3.1 9.3 (GHSA) | Kiteworks Core < 9.5.1 | 9.5.1 |
| [CVE-2026-143961](entries/2026/140000/CVE-2026-143961) 📄 | Foodle Add-on for Democracy Poll | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | Foodle Add-on for Democracy Poll < 2.6.1.3 | 2.6.1.3 |
| [CVE-2026-144501](entries/2026/140000/CVE-2026-144501) 📄 | Hermine | 3.1 8.8 (GitLab) | Hermine < 0.7.1 | 0.7.1 |
| [CVE-2026-133300](entries/2026/130000/CVE-2026-133300) 📄 | Azure Center for SAP Solutions | 3.1 10.0 (Microsoft) | Azure Center for SAP Solutions | 服務端修復（見 MSRC） |
| [CVE-2026-3854](entries/2026/000000/CVE-2026-3854) 📄 | GitHub Enterprise Server | 4.0 8.7 (GitHub); 3.1 8.8 (NVD) | GitHub Enterprise Server ≤ 3.19.1 | 3.14.24、3.15.19、3.16.15、3.17.12、3.18.6、3.19.3 |
| [CVE-2026-82384](entries/2026/080000/CVE-2026-82384) 📄 | Apache Roller | 3.1 9.8 (Apache) | Apache Roller 6.1.5 | 6.1.6+（PR #171） |
| [CVE-2026-101864](entries/2026/100000/CVE-2026-101864) 📄 | EUSurvey | 4.0 9.2 (VulnCheck); 3.1 7.7 (VulnCheck) | EUSurvey 1.6 及之前版本 | commit a4161a9 |
| [CVE-2026-123266](entries/2026/120000/CVE-2026-123266) 📄 | Adobe Experience Manager | 3.1 9.9 (Adobe) | Adobe Experience Manager | 見 APSB26-104 |
| [CVE-2026-137556](entries/2026/130000/CVE-2026-137556) 📄 | Dockhand | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Dockhand 1.0.57 之前版本 | 1.0.57 |
| [CVE-2026-144598](entries/2026/140000/CVE-2026-144598) 📄 | Homebox | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Homebox 0.22.0-rc.2–0.27.1 | 見 VulnCheck 通告 |
| [CVE-2026-121827](entries/2026/120000/CVE-2026-121827) | ManageEngine Applications Manager | 3.1 9.8 (GHSA) | ≤ 182800 | 182900 及以上（另見 182006–182009） |
| [CVE-2026-130609](entries/2026/130000/CVE-2026-130609) | DİA ERP | 3.1 9.8 (GHSA) | DİA ERP e300928f495bdcd09298d641f008d713584a024a 之前 | e300928f495bdcd09298d641f008d713584a024a（commit） |
| [CVE-2026-144467](entries/2026/140000/CVE-2026-144467) | Dolibarr ERP CRM | 4.0 8.6 (NVD); 3.1 8.1 (GHSA) | Dolibarr ERP CRM 6.0.0–24.0.0 之前 | 24.0.0 |
| [CVE-2026-24849](entries/2026/020000/CVE-2026-24849) 🔥 📄 | OpenEMR | 3.1 9.9 (GHSA) | OpenEMR 7.0.4 之前 | 7.0.4 |
| [CVE-2026-32238](entries/2026/030000/CVE-2026-32238) 🔥 📄 | OpenEMR | 3.1 9.1 (GHSA) | OpenEMR 8.0.0.2 之前 | 8.0.0.2 |
| [CVE-2026-124446](entries/2026/120000/CVE-2026-124446) 🔥 📄 | OpenEMR | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | OpenEMR 8.3.0 之前 | 8.3.0 |
| [CVE-2026-124469](entries/2026/120000/CVE-2026-124469) 🔥 📄 | OpenEMR | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | OpenEMR 8.3.0 之前 | 8.3.0 |
| [CVE-2026-124488](entries/2026/120000/CVE-2026-124488) 🔥 📄 | OpenEMR | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenEMR 8.3.0 之前 | 8.3.0 |
| [CVE-2026-126443](entries/2026/120000/CVE-2026-126443) 🔥 📄 | OpenEMR | 4.0 7.1 (VulnCheck); 3.1 6.5 (VulnCheck) | OpenEMR 8.5.0 之前 | 8.5.0 |
| [CVE-2026-45262](entries/2026/040000/CVE-2026-45262) 📄 | FacturaScripts | 3.1 9.9 (GHSA) | 2026.2 之前 | 2026.2 |
| [CVE-2026-47677](entries/2026/040000/CVE-2026-47677) 📄 | FacturaScripts | 4.0 9.3 (GHSA) | 2026.3 之前 | 2026.3 |
| [CVE-2026-77432](entries/2026/070000/CVE-2026-77432) 📄 | activity_notification | 4.0 9.3 (GHSA) | 2.7.0 之前 | 2.7.0 |
| [CVE-2026-145039](entries/2026/140000/CVE-2026-145039) 📄 | SiYuan | 4.0 9.4 (VulnCheck); 3.1 9.0 (VulnCheck) | 3.8.11 之前 | 3.8.11 |
| [CVE-2026-145051](entries/2026/140000/CVE-2026-145051) 📄 | AVideo | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | 29.9.0 之前 | 29.9.0 |
| [CVE-2026-145061](entries/2026/140000/CVE-2026-145061) 🔥 📄 | Frappe | 4.0 8.4 (VulnCheck); 3.1 8.5 (VulnCheck) | 15.127.1 之前；16.0.0 至 16.60.1 之前 | 15.127.1；16.60.1 |
| [CVE-2026-145062](entries/2026/140000/CVE-2026-145062) 📄 | SiYuan | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | 3.8.10 | 3.8.11 |
| [CVE-2026-77526](entries/2026/070000/CVE-2026-77526) 📄 | FacturaScripts | 3.1 9.9 (GHSA) | 2025 至 2026.3 之前 | 2026.3 |
| [CVE-2026-144410](entries/2026/140000/CVE-2026-144410) 📄 | Emby Server | 3.1 8.8 (GHSA) | 4.10.2.0 之前；beta 4.11.0.9 之前 | 4.10.2.0；4.11.0.9（beta） |
| [CVE-2026-68548](entries/2026/060000/CVE-2026-68548) 📄 | Algernon | 3.1 9.4 (GHSA) | Algernon v1.17.9 及之前 | v1.17.10 |
| [GHSA-qjwx-wccq-qmj5](entries/ghsa/GHSA-qjwx-wccq-qmj5) 🔥 📄 | OpenMage LTS | 3.1 6.6 (GHSA) | OpenMage LTS ≤ 20.18.5、20.19.0–20.19.3、21.0.0-beta1–21.0.0-beta6 | 20.19.4 / 20.18.6 / 21.0.0-beta7 |
| [CVE-2026-119427](entries/2026/110000/CVE-2026-119427) | phpMyAdmin | 3.1 8.8 (NVD); 4.0 6.0 (VulnCheck); 3.1 5.9 (VulnCheck) | phpMyAdmin through 5.2.3 (RELEASE_5_2_3) | 6.x |
| [GHSA-86w8-pwv3-4vph](entries/ghsa/GHSA-86w8-pwv3-4vph) 🔥 📄 | CubeCart | unknown | CubeCart 6.6.0–6.8.6 | 6.8.7 |
| [CVE-2026-142640](entries/2026/140000/CVE-2026-142640) | FireBox – WooCommerce Popup Builder | 3.1 9.8 (Wordfence) | FireBox ≤ 3.1.17 | 3.1.18 |
| [CVE-2026-142685](entries/2026/140000/CVE-2026-142685) | Essential Widgets | 3.1 9.8 (Wordfence) | Essential Widgets ≤ 3.2.1 | 3.2.2 |
| [CVE-2026-138540](entries/2026/130000/CVE-2026-138540) 🔥 📄 | GP Populate Anything | 3.1 9.8 (Patchstack) | GP Populate Anything 2.1.40–2.1.83 | 2.1.84 |
| [CVE-2026-145556](entries/2026/140000/CVE-2026-145556) 📄 | SiYuan | 3.1 8.1 (VulnCheck); 4.0 8.6 (VulnCheck) | 3.9.0-alpha.14 之前 | 3.9.0-alpha.14 |
| [CVE-2026-145572](entries/2026/140000/CVE-2026-145572) 📄 | Verbb Formie | 3.1 8.2 (VulnCheck); 4.0 8.8 (VulnCheck) | 1.4.22 before 1.7.0、2.x before 2.2.34、3.x before 3.1.37 | 1.7.0、2.2.34、3.1.37（依分支） |
| [CVE-2022-3180](entries/2022/000000/CVE-2022-3180) 🔥 📄 | WPGateway | 3.1 9.8 (Wordfence) | 3.5 及之前 | 無修復版本（Wordfence 建議立即移除插件） |
| [CVE-2026-144337](entries/2026/140000/CVE-2026-144337) 📄 | osTicket | 3.1 9.3 (VulnCheck); 4.0 8.6 (VulnCheck) | 1.17.9 之前、1.18.0–1.18.4 | 1.17.9 / 1.18.5 |
| [CVE-2026-144944](entries/2026/140000/CVE-2026-144944) 📄 | Dolibarr ERP CRM | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 22.0.0–24.0.3 | 24.0.4 |
| [CVE-2026-145581](entries/2026/140000/CVE-2026-145581) 📄 | Dockhand | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | 1.0.43 之前 | 1.0.43 |
| [CVE-2026-145600](entries/2026/140000/CVE-2026-145600) 📄 | SiYuan | 3.1 8.0 (VulnCheck); 4.0 8.8 (VulnCheck) | 3.8.12 之前 | 3.8.12 |
| [CVE-2026-145620](entries/2026/140000/CVE-2026-145620) 📄 | Snipe-IT | 3.1 8.7 (VulnCheck); 4.0 9.3 (VulnCheck) | 8.8.0 之前 | 8.8.0 |
| [CVE-2026-145627](entries/2026/140000/CVE-2026-145627) 📄 | Snipe-IT | 3.1 8.7 (VulnCheck); 4.0 9.3 (VulnCheck) | 8.7.0–8.7.x | 8.8.0 |
| [CVE-2026-145831](entries/2026/140000/CVE-2026-145831) 📄 | Tbed | 3.1 9.1 (VulnCheck); 4.0 8.8 (VulnCheck) | 20240319 及之前 |  |
| [CVE-2026-145814](entries/2026/140000/CVE-2026-145814) | MeterSphere | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | 3.6.4-lts 至 3.6.10-lts | 無已發佈修復版；修復提交 aa51942b 僅在 v3.x 分支 |
| [CVE-2026-145693](entries/2026/140000/CVE-2026-145693) 🔥 📄 | Microsoft Exchange Server | 3.1 9.3 (Microsoft) | Subscription Edition (SE), all update levels; Exchange Server 2016 and 2019 permanently vulnerable; Exchange Online not affected | 尚無修復版，僅緊急緩解（EM Service／EOMT，沿用 CVE-2026-42897 CSP 緩解） |
| [CVE-2026-116512](entries/2026/110000/CVE-2026-116512) 📄 | Project Manager – AI Powered Project Management, Task Management, Kanban Board & Time Tracker | 3.1 9.8 (security@wordfence.com) | ≤ 4.1.1 | 4.1.2 |
| [CVE-2026-142118](entries/2026/140000/CVE-2026-142118) 📄 | ONLYOFFICE Workspace | 3.1 9.8 (Airbus CERT) | 12.8.0 及之前 | 12.9 |
| [CVE-2026-145669](entries/2026/140000/CVE-2026-145669) 📄 | JeecgBoot | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 3.9.6 之前 | 3.9.6 |
| [CVE-2026-146610](entries/2026/140000/CVE-2026-146610) 📄 | DooTask | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | 0.25.39 through 1.11.0 |  |
| [CVE-2026-146602](entries/2026/140000/CVE-2026-146602) 📄 | CRMEB | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | 5.2.0 through 6.0.0 |  |
| [CVE-2026-146603](entries/2026/140000/CVE-2026-146603) 📄 | CRMEB | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | 4.4.2 through 6.0.0 |  |
| [CVE-2026-146608](entries/2026/140000/CVE-2026-146608) 📄 | DooTask | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | 0.4.0 through 1.11.0 |  |
| [CVE-2026-146655](entries/2026/140000/CVE-2026-146655) 📄 | Gramps Web API | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | from 0.3.0 before 3.21.1 | 3.21.1 |
| [CVE-2026-146658](entries/2026/140000/CVE-2026-146658) 📄 | Banana Slides | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | through 0.4.0 |  |
| [CVE-2026-146750](entries/2026/140000/CVE-2026-146750) 📄 | GuppY | 3.1 9.4 (VulnCheck); 4.0 8.8 (VulnCheck) | GuppY before 6.00.23 | 6.00.23 |
| [CVE-2026-146751](entries/2026/140000/CVE-2026-146751) 📄 | GuppY | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | GuppY before 6.00.23 | 6.00.23 |
| [CVE-2026-88991](entries/2026/080000/CVE-2026-88991) 📄 | Silverstripe UserForms | 3.1 8.8 (GHSA) | Silverstripe UserForms before 6.4.10 and before 7.1.4 | 6.4.10 / 7.1.4 |
| [CVE-2026-97388](entries/2026/090000/CVE-2026-97388) 📄 | Sylius PayPal Plugin | 3.1 10.0 (GHSA) | Sylius PayPal Plugin before 1.7.9 and before 2.0.11 | 1.7.9 / 2.0.11 |
| [CVE-2026-82401](entries/2026/080000/CVE-2026-82401) 📄 | Gogs | 3.1 9.6 (GHSA) | Gogs 0.14.4-rc.1 之前 | 0.14.4 |
| [CVE-2026-104883](entries/2026/100000/CVE-2026-104883) 📄 | Contao | 3.1 8.8 (NVD) | Contao 5.0.0 至 5.3.49、5.7.0 至 5.7.11 | 5.3.50、5.7.12 |
| [CVE-2026-146634](entries/2026/140000/CVE-2026-146634) 📄 | supertokens-node | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 22.1.2、23.1.1 及 24.0.4 之前版本 | 22.1.2 / 23.1.1 / 24.0.4 |
| [CVE-2026-146635](entries/2026/140000/CVE-2026-146635) 📄 | supertokens-python | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 0.29.3、0.30.4 及 0.31.4 之前版本 | 0.29.3 / 0.30.4 / 0.31.4 |
| [CVE-2026-146636](entries/2026/140000/CVE-2026-146636) 📄 | supertokens-golang | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | 0.26.1 之前版本 | 0.26.1 |
| [CVE-2026-144465](entries/2026/140000/CVE-2026-144465) 📄 | Payload CMS | 3.1 8.3 (GHSA); 4.0 8.7 (GHSA) | 3.0.0 至 3.89.0 之前；4.0.0-canary.0 至 4.0.0-canary.29 之前 | 3.89.0、4.0.0-canary.29 |
| [CVE-2026-118423](entries/2026/110000/CVE-2026-118423) 📄 | WP Libre Form | 3.1 10.0 (contact@wpscan.com) | ≤ 1.5.0.1 |  |
| [CVE-2026-120171](entries/2026/120000/CVE-2026-120171) 📄 | SAP Commerce Cloud | 3.1 10.0 (SAP) | SAP Commerce Cloud（受影響部署；配置問題致 HAC 元件未授權外部可達，影響版本見 SAP Note 3847861） | unknown |
| [CVE-2026-142119](entries/2026/140000/CVE-2026-142119) 📄 | ONLYOFFICE Workspace | 3.1 9.8 (cert@airbus.com) | Workspace 1.0–12.8.0（Mono／Linux） | 12.9.0 |
| [CVE-2026-137167](entries/2026/130000/CVE-2026-137167) 📄 | JMA Standard Receipt Software WebORCA On-Premises Edition | 4.0 8.7 (JPCERT/CC); 3.0 8.8 (JPCERT/CC) | JMA Standard Receipt Software WebORCA On-Premises Edition |  |
| [CVE-2026-144158](entries/2026/140000/CVE-2026-144158) 📄 | Seriously Simple Podcasting | 3.1 8.8 (Patchstack) | Seriously Simple Podcasting: n/a 至 3.18.0 之前 | 3.18.0 |
| [CVE-2026-144487](entries/2026/140000/CVE-2026-144487) 📄 | Vendure | 4.0 8.6 (NVD); 3.1 8.1 (GHSA) | Vendure < 3.7.3 | 3.7.3（Admin API 不再返回 token；3.8.0 停止寫入 job data） |
| [CVE-2026-144014](entries/2026/140000/CVE-2026-144014) 📄 | Breeze | 3.1 8.8 (Patchstack) | Breeze < 2.6.6 | 2.6.6 |
| [CVE-2026-147017](entries/2026/140000/CVE-2026-147017) 📄 | MISP | 4.0 9.2 (NVD) | MISP < 2.5.54 | 2.5.54 |
| [CVE-2026-48282](entries/2026/040000/CVE-2026-48282) 🔥 📄 | ColdFusion | 3.1 10.0 (Adobe) | ColdFusion 2025 Update 9 and earlier, ColdFusion 2023 Update 20 and earlier | 2025 Update 10 / 2023 Update 21 (APSB26-68) |
| [GHSA-783c-g97w-mq7q](entries/ghsa/GHSA-783c-g97w-mq7q) 📄 | d9 | 3.1 8.6 (GHSA) | @wbce-d9/api < 12.5.11 | 12.5.11 |
| [CVE-2024-36401](entries/2024/030000/CVE-2024-36401) | GeoServer | 3.1 9.8 (GHSA) | GeoServer < 2.22.6、2.23.0–2.23.5、2.24.0–2.24.3、2.25.0–2.25.1 | 2.22.6 / 2.23.6 / 2.24.4 / 2.25.2 |
| [CVE-2026-32475](entries/2026/030000/CVE-2026-32475) | Elementor Pro | 3.1 9.0 (GHSA) | Elementor Pro ≤ 4.2.1 | 4.2.2 |
| [CVE-2026-33032](entries/2026/030000/CVE-2026-33032) 🔥 📄 | nginx-ui | 3.1 9.8 (GHSA) | nginx-ui ≤ 2.3.3（GHSA；NVD 記至 2.3.5） | 2.3.4 |
| [CVE-2026-34156](entries/2026/030000/CVE-2026-34156) | NocoBase | 3.1 9.9 (GHSA) | NocoBase < 2.0.28 | 2.0.28 |
| [CVE-2024-35233](entries/2024/030000/CVE-2024-35233) 📄 | GeoServer | 3.1 9.1 (NVD); 3.1 7.2 (GHSA) | < 2.27.6、< 2.28.5 | 2.27.6、2.28.5、3.0.0 |
| [CVE-2026-130526](entries/2026/130000/CVE-2026-130526) 📄 | Adobe ColdFusion | 3.1 10.0 (NVD) | ColdFusion 2025 ≤2025.14、ColdFusion 2023 ≤2023.26 | ColdFusion 2025 2025.15、ColdFusion 2023 2023.27 |
| [CVE-2026-77513](entries/2026/070000/CVE-2026-77513) 📄 | Taskosaur | 4.0 8.7 (GHSA) | Taskosaur <= 0.1.0 | 0.1.1 |
| [CVE-2026-92148](entries/2026/090000/CVE-2026-92148) 📄 | SkillTree | 3.1 8.8 (GHSA) | skills-service <= 4.6.0 | 4.6.1 |
| [CVE-2026-147484](entries/2026/140000/CVE-2026-147484) 📄 | Finsys Dockhand | 3.1 9.9 (VulnDB); 4.0 8.6 (VulnDB) | Finsys Dockhand <= 1.0.54 | 1.0.55 |
| [CVE-2026-147791](entries/2026/140000/CVE-2026-147791) 📄 | OpenL Studio | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | OpenL Studio 5.25.0 before 7.0.0 | 7.0.0 |
| [CVE-2026-147792](entries/2026/140000/CVE-2026-147792) 📄 | OpenL Studio | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | OpenL Studio 5.26.0 before 7.0.0 | 7.0.0 |
| [CVE-2026-147801](entries/2026/140000/CVE-2026-147801) 📄 | JumpServer | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | JumpServer >= 3.0.0, < 5.1.0 | 5.1.0 |
| [CVE-2026-147802](entries/2026/140000/CVE-2026-147802) 📄 | borg-ui | 3.1 8.8 (GHSA); 4.0 8.7 (VulnCheck) | borg-ui < 2.3.4 | 2.3.4 |
| [CVE-2026-149139](entries/2026/140000/CVE-2026-149139) 📄 | AlchemyCMS | 4.0 9.3 (VulnCheck); 3.1 8.7 (VulnCheck) | AlchemyCMS >= 8.4.0, < 8.4.8 | 8.4.8 |
| [CVE-2026-83804](entries/2026/080000/CVE-2026-83804) 📄 | MagnusBilling | 3.1 9.8 (GHSA) | MagnusBilling 7 through 7.3.0 and later source builds |  |
| [CVE-2026-83824](entries/2026/080000/CVE-2026-83824) 📄 | IXP Manager | 3.1 9.9 (GHSA) | IXP Manager 4.7.1–7.3.0 | 7.3.1 |
| [CVE-2026-84454](entries/2026/080000/CVE-2026-84454) 📄 | PicPeak | 3.1 9.9 (GHSA) | PicPeak prior to 3.45.1 and 3.89.0-beta.0 | 3.45.1 / 3.89.0-beta.0 |
| [CVE-2026-84468](entries/2026/080000/CVE-2026-84468) 📄 | PicPeak | 3.1 8.8 (GHSA) | PicPeak prior to 3.45.2 and 3.90.1-beta.0 | 3.45.2 / 3.90.1-beta.0 |
| [CVE-2026-21606](entries/2026/020000/CVE-2026-21606) 🔥 📄 | Jira Software Data Center / Jira Service Management Data Center | 4.0 8.7 (Atlassian) | Jira Software Data Center 10.3.26 / 11.3.12; Jira Service Management Data Center 10.3.26 / 11.3.12 | 10.3.27 / 11.3.13 |
| [CVE-2026-21607](entries/2026/020000/CVE-2026-21607) 🔥 📄 | Jira Software Data Center / Jira Service Management Data Center | 4.0 8.7 (Atlassian) | Jira Software Data Center 10.3.26 / 11.3.12; Jira Service Management Data Center 10.3.26 / 11.3.12 | 10.3.27 / 11.3.13 |
| [CVE-2026-19496](entries/2026/010000/CVE-2026-19496) 📄 | sources-api-go | 3.1 8.8 (Red Hat) | sources-api-go |  |
| [CVE-2026-77509](entries/2026/070000/CVE-2026-77509) 📄 | Taskosaur | 3.1 9.6 (GHSA) | Taskosaur 0.1.0 and earlier | 0.1.1 |
| [CVE-2026-149098](entries/2026/140000/CVE-2026-149098) 📄 | ButterBase | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | ButterBase through 0.2.0 |  |
| [CVE-2026-149203](entries/2026/140000/CVE-2026-149203) 📄 | Vendure | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Vendure 3.6.0 before 3.7.4 | 3.7.4 |
| [CVE-2026-149204](entries/2026/140000/CVE-2026-149204) 📄 | LaraPaper | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | LaraPaper before 0.46.0 | 0.46.0 |
| [CVE-2026-149212](entries/2026/140000/CVE-2026-149212) 📄 | Taskview Community | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Taskview Community before 1.57.0 | 1.57.0 |
| [CVE-2026-149064](entries/2026/140000/CVE-2026-149064) 📄 | Trudesk | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Trudesk through 1.2.11 |  |
| [CVE-2026-149068](entries/2026/140000/CVE-2026-149068) 📄 | Algernon | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | Algernon before 1.19.0 | 1.19.0 |
| [CVE-2025-71481](entries/2025/070000/CVE-2025-71481) 📄 | Shinobi | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Shinobi before commit faf94ed6 | commit faf94ed6 |
| [CVE-2026-142540](entries/2026/140000/CVE-2026-142540) 📄 | WP Database Backup | 3.1 9.1 (Wordfence) | WP Database Backup <= 7.16 (WordPress Multisite) | 7.17 |
| [CVE-2026-148925](entries/2026/140000/CVE-2026-148925) 📄 | OpenEMR | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenEMR before 8.6.0 | 8.6.0 |
| [CVE-2026-148929](entries/2026/140000/CVE-2026-148929) 📄 | OpenEMR | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenEMR before 8.6.0 | 8.6.0 |
| [CVE-2026-148923](entries/2026/140000/CVE-2026-148923) 📄 | OpenEMR | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | OpenEMR before 8.6.0 | 8.6.0 |
| [CVE-2026-148873](entries/2026/140000/CVE-2026-148873) 📄 | OpenEMR | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | OpenEMR before 8.6.0 | 8.6.0 |
| [CVE-2026-130636](entries/2026/130000/CVE-2026-130636) 📄 | Infocob CRM Forms | 3.1 9.8 (Wordfence) | Infocob CRM Forms <= 2.7.0 | unknown |
| [CVE-2026-137278](entries/2026/130000/CVE-2026-137278) 📄 | Ultimate Classified Listings – Classifieds, Directory & Marketplace | 3.1 8.8 (Wordfence) | Ultimate Classified Listings <= 2.5 | 2.6 |
| [CVE-2026-116625](entries/2026/110000/CVE-2026-116625) 📄 | LocateAndFilter | 3.1 9.8 (Wordfence) | LocateAndFilter <= 1.7.1 | unknown |
| [CVE-2026-130175](entries/2026/130000/CVE-2026-130175) 📄 | Snipe-IT | 3.1 8.5 (GHSA) | Snipe-IT 8.7.0 to 8.8.0 (strict FMCS deployments with null_company_is_floater set to false) | 8.8.0 |
| [CVE-2026-144060](entries/2026/140000/CVE-2026-144060) 📄 | Save as PDF | 3.1 9.9 (GHSA) | Save as PDF < 5.0.1 | 5.0.1 |
| [CVE-2026-104071](entries/2026/100000/CVE-2026-104071) | ACS plugin for SPIP | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ACS plugin for SPIP < 4.3.7, and 5.1.0 development release | 4.3.7 |
| [CVE-2026-146629](entries/2026/140000/CVE-2026-146629) 📄 | Nav Menu Manager | 3.1 9.8 (Wordfence) | Nav Menu Manager <= 3.2.7.1 (WordPress) | 3.2.7.2 |
| [CVE-2026-137827](entries/2026/130000/CVE-2026-137827) 📄 | Apache HTTP Server | 3.1 9.8 (GHSA) | Apache HTTP Server 2.4.17–2.4.71 with HTTP/2 enabled and a configuration that resolves the client's name (Require host / Allow from <host> / HostnameLookups On with a reader of the name / UseCanonicalName DNS) | 2.4.72 |
| [CVE-2026-149408](entries/2026/140000/CVE-2026-149408) 📄 | Dockhand | 3.1 8.5 (VulnCheck); 4.0 9.0 (VulnCheck) | Dockhand through 1.0.58 | No fixed release yet |
| [CVE-2026-149409](entries/2026/140000/CVE-2026-149409) 📄 | Dockhand | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | Dockhand through 1.0.58 | No fixed release yet |
| [CVE-2026-149410](entries/2026/140000/CVE-2026-149410) 📄 | Dockhand | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | Dockhand through 1.0.58 | No fixed release yet |
| [CVE-2026-149473](entries/2026/140000/CVE-2026-149473) 📄 | Admidio | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | Admidio before 5.0.19 | 5.0.19 |
| [CVE-2026-149483](entries/2026/140000/CVE-2026-149483) 📄 | Reposilite | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | Reposilite 3.0.0 - 3.6.6 | 3.6.7 |
| [CVE-2026-149491](entries/2026/140000/CVE-2026-149491) 📄 | OpenRemote | 3.1 9.0 (VulnCheck); 4.0 9.4 (VulnCheck) | OpenRemote core before 1.35.0 | 1.35.0 |
| [CVE-2026-149428](entries/2026/140000/CVE-2026-149428) 📄 | SiYuan | 3.1 8.1 (disclosure@vulncheck.com); 4.0 8.6 (disclosure@vulncheck.com) | SiYuan < 3.9.0 | 3.9.0 |
| [CVE-2026-105519](entries/2026/100000/CVE-2026-105519) 🔥 📄 | Microsoft Internet Information Services (IIS) | 3.1 8.1 (Microsoft) | IIS on supported Windows and Windows Server; exploitation requires an affected application using ASP.NET Forms authentication and configuration-based access restrictions on a protected endpoint | 帶外更新 2026-12-10（依 Windows／.NET Framework 版本安裝對應更新，見 MSRC 通告） |
| [microsoft-power-bi-report-server-2026-viewstate-rce](entries/misc/microsoft-power-bi-report-server-2026-viewstate-rce) 🔥 📄 | Microsoft Power BI Report Server | unknown | Power BI Report Server（受影響版本未公開；Zscaler 未披露目標組織與版本） | 無修復（截至 Zscaler 2026-12-10 更新，未見 Microsoft 通告或修補程式） |
| [CVE-2026-86004](entries/2026/080000/CVE-2026-86004) 📄 | ILDIS | 3.1 9.6 (GHSA) | ILDIS prior to 4.17.1 | 4.17.1 |
| [CVE-2026-96796](entries/2026/090000/CVE-2026-96796) 📄 | Horilla | 3.1 8.8 (GHSA) | Horilla 1.2.1 – 1.6.0 | 1.6.1 |
| [CVE-2026-149798](entries/2026/140000/CVE-2026-149798) 📄 | Sharry | 4.0 8.7 (VulnCheck); 3.1 8.3 (VulnCheck) | Sharry 1.9.0 through 1.17.0 |  |
| [CVE-2026-145783](entries/2026/140000/CVE-2026-145783) 📄 | pgAdmin 4 | 3.1 9.1 (GHSA); 4.0 9.3 (GHSA) | pgAdmin 4 server mode with Kerberos authentication enabled, 4.30 to before 9.20 | 9.20 |
| [CVE-2026-145785](entries/2026/140000/CVE-2026-145785) 📄 | pgAdmin 4 | 3.1 8.8 (GHSA); 4.0 8.7 (GHSA) | pgAdmin 4 server mode with MFA enabled, 6.3 to before 9.20 | 9.20 |
| [CVE-2026-149920](entries/2026/140000/CVE-2026-149920) 📄 | Craft CMS | 3.1 9.8 (Hackrate); 4.0 9.3 (Hackrate) | Craft CMS < 4.18.10, < 5.12.6, < 6.0.0-beta.4 with public GraphQL endpoint allowing anonymous queries | 4.18.10 / 5.12.6 / 6.0.0-beta.4 |
| [CVE-2026-63480](entries/2026/060000/CVE-2026-63480) 📄 | DevGuard | 3.1 8.8 (GHSA) | DevGuard < 1.8.0 | 1.8.0 |
| [CVE-2026-96785](entries/2026/090000/CVE-2026-96785) 📄 | MaxKey | 4.0 10.0 (GHSA) | MaxKey < 4.2.0 with LOGIN_MFA_ENABLED=false | 4.2.0 |
| [CVE-2026-127238](entries/2026/120000/CVE-2026-127238) 📄 | Web Help Desk | 3.1 9.8 (GHSA) | Web Help Desk ≤ 2026.2.1 | 2026.4 |
| [CVE-2026-149411](entries/2026/140000/CVE-2026-149411) 📄 | AVideo | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | AVideo 29.1.0–< 29.10.0 | 29.10.0 |
| [CVE-2026-3296](entries/2026/000000/CVE-2026-3296) 📄 | Everest Forms | 3.1 9.8 (Wordfence) | Everest Forms ≤ 3.4.3 | 3.4.4 |
| [CVE-2026-149399](entries/2026/140000/CVE-2026-149399) 📄 | PictShare | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | PictShare < 3.8.0 | 3.8.0 |
| [CVE-2026-149959](entries/2026/140000/CVE-2026-149959) 📄 | Kite | 4.0 9.0 (VulnCheck); 3.1 8.3 (VulnCheck) | Kite < 0.19.0 | 0.19.0 |
| [CVE-2026-149412](entries/2026/140000/CVE-2026-149412) 📄 | AVideo | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | AVideo before 29.10.0 | 29.10.0 |
| [CVE-2026-150304](entries/2026/150000/CVE-2026-150304) 📄 | AzuraCast | 3.1 8.8 (GHSA); 4.0 8.7 (VulnCheck) | AzuraCast <= 0.24.1 | unknown |
| [CVE-2026-84979](entries/2026/080000/CVE-2026-84979) 📄 | HestiaCP | 3.1 9.9 (GHSA) | HestiaCP <= 1.9.4 | 1.9.5 |
| [CVE-2026-84981](entries/2026/080000/CVE-2026-84981) 📄 | HestiaCP | 3.1 9.9 (GHSA) | HestiaCP <= 1.9.4 | 1.9.5 |
| [CVE-2026-84984](entries/2026/080000/CVE-2026-84984) 📄 | HestiaCP | 3.1 9.9 (GHSA) | HestiaCP <= 1.9.6 | 1.9.7 |
| [CVE-2026-137009](entries/2026/130000/CVE-2026-137009) 📄 | HestiaCP | 3.1 9.9 (GHSA) | HestiaCP >= 1.9.0, <= 1.9.7 | 1.9.8 |
| [GHSA-g5c8-w9fp-h5vm](entries/ghsa/GHSA-g5c8-w9fp-h5vm) 📄 | convex-helpers | 4.0 8.8 (GHSA) | convex-helpers >= 0.1.64, < 0.1.127 | 0.1.127 |
| [CVE-2026-102348](entries/2026/100000/CVE-2026-102348) 📄 | NextCRM | 3.1 9.1 (GHSA) | NextCRM < 0.18.0 | 0.18.0 |
| [CVE-2026-45659](entries/2026/040000/CVE-2026-45659) 📄 | Microsoft SharePoint Server | 3.1 8.8 (GHSA) | Microsoft SharePoint Server (on-premises, pre-2026-05 security update) | 2026-05 Microsoft security update |
| [CVE-2026-56164](entries/2026/050000/CVE-2026-56164) 🔥 📄 | Microsoft SharePoint Server | 3.1 5.3 (GHSA) | Microsoft SharePoint Server Subscription Edition < 16.0.19725.20434; SharePoint Server 2016; SharePoint Server 2019 | 2026-07 Microsoft security update |
| [CVE-2026-150504](entries/2026/150000/CVE-2026-150504) 📄 | Wizarr | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | Wizarr >= 2025.7.5, < 2026.12.0 | 2026.12.0 |
| [CVE-2026-150511](entries/2026/150000/CVE-2026-150511) 📄 | Wiki.js | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Wiki.js 3.0.0 - 3.3.0 | 3.3.1 |
| [CVE-2026-150515](entries/2026/150000/CVE-2026-150515) 📄 | hacdias WebDAV | 4.0 8.6 (VulnCheck); 3.1 8.1 (GHSA) | hacdias WebDAV < 5.14.2 | 5.14.2 |
| [CVE-2026-150516](entries/2026/150000/CVE-2026-150516) 📄 | hacdias WebDAV | 4.0 8.6 (VulnCheck); 3.1 8.1 (GHSA) | hacdias WebDAV >= 5.14.2, <= 5.15.0 | 5.15.1 |
| [CVE-2026-147652](entries/2026/140000/CVE-2026-147652) 📄 | Froxlor | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | Froxlor >= 2.2.0, <= 2.3.16 | 2.3.17 |
| [CVE-2026-147671](entries/2026/140000/CVE-2026-147671) 📄 | Kerberos.io Agent | 4.0 8.7 (VulnCheck); 3.1 7.5 (GHSA) | Kerberos.io Agent <= 3.14.3 | 3.14.4 |
| [GHSA-p8mc-r577-q897](entries/ghsa/GHSA-p8mc-r577-q897) 📄 | convex | 4.0 8.7 (GHSA) | convex >= 1.22.0, < 1.41.0 | 1.41.0 |
| [CVE-2026-150505](entries/2026/150000/CVE-2026-150505) 📄 | Cockpit CMS | 3.1 8.8 (GHSA); 4.0 8.7 (GHSA) | Cockpit CMS < 2.14.2 | 2.14.2 |
| [CVE-2026-9020](entries/2026/000000/CVE-2026-9020) 📄 | Simple User Registration | 3.1 8.8 (Wordfence) | Simple User Registration <= 6.8 |  |
| [CVE-2026-150640](entries/2026/150000/CVE-2026-150640) 📄 | Soul | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | soul-cli <= 0.14.2 | 0.14.3 |
| [CVE-2026-150644](entries/2026/150000/CVE-2026-150644) 📄 | Hanko | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Hanko backend <= 3.2.1 (deployments without secret_keys configured) | 3.2.2 |
| [CVE-2026-150705](entries/2026/150000/CVE-2026-150705) 📄 | goshs | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | goshs 2.1.1 through 2.1.9 | v2.2.0 |
| [CVE-2026-141170](entries/2026/140000/CVE-2026-141170) 🔥 📄 | Magnolia DX Core / CMS Community Edition | 3.1 9.8 (GHSA) | Magnolia 6.2 < 6.2.78-sp1, 6.3 < 6.3.28-sp1, 6.4 < 6.4.11-sp1 | 6.2.78-sp1 / 6.3.28-sp1 / 6.4.11-sp1 |
| [CVE-2026-144346](entries/2026/140000/CVE-2026-144346) 📄 | JetAppointment (jet-appointments-booking) | 3.1 9.8 (GHSA) | JetAppointment（jet-appointments-booking）≤ 2.5.3（須 JetEngine 啟用，經 JetFormBuilder 預約表單） | 2.5.4 |
| [CVE-2026-83529](entries/2026/080000/CVE-2026-83529) 📄 | Front End Users (WordPress plugin) | 3.1 9.8 (Wordfence) | Front End Users <= 3.2.35 | 3.2.36 |
| [CVE-2026-135648](entries/2026/130000/CVE-2026-135648) 📄 | User Frontend (WP User Frontend) WordPress plugin | 3.1 9.8 (Wordfence) | User Frontend <= 4.3.15 | 未載明（修復 changeset 3869524） |
| [CVE-2026-120017](entries/2026/120000/CVE-2026-120017) 🔥 📄 | SAP NetWeaver AS ABAP and ABAP Platform (SAML 2.0 Service Provider) | 3.1 10.0 (SAP) | SAP_BASIS 702, 731, 740, 750-758, 816, 920-922（SAML 2.0 Service Provider 已啟用之組態） | SAP Security Note 3849308（2026-11-10，correction instructions 或 support packages；FAQ 見 Note 3849602） |
| [CVE-2024-25608](entries/2024/020000/CVE-2024-25608) 🔥 📄 | Liferay Portal / DXP | 3.1 6.1 (GHSA) | Portal 7.2.0–7.4.3.18、DXP 7.4 update 19 前／7.3 update 4 前／7.2 fix pack 19 前 | Portal 7.4.3.19-ga19、DXP 7.4.13.u19／7.3.10.u4／7.2.10.fp19 |
| [CVE-2024-38474](entries/2024/030000/CVE-2024-38474) 🔥 📄 | Apache HTTP Server (mod_rewrite) | 3.1 9.8 (GHSA) | 2.4.59 及更早 | 2.4.60 |
| [CVE-2025-4123](entries/2025/000000/CVE-2025-4123) 🔥 📄 | Grafana | 3.1 7.6 (GHSA) | 修復 commit c7a690348df7 前版本 | 廠商修復版（見 Grafana 通告 CVE-2025-4123） |
| [CVE-2025-4388](entries/2025/000000/CVE-2025-4388) 🔥 📄 | Liferay Portal / DXP (marketplace-app-manager-web) | unknown | Portal 7.4.0–7.4.3.131、DXP 2024.Q4.0–2024.Q4.5 等（見通告） | com.liferay.marketplace.app.manager.web 5.0.50 |
| [CVE-2025-4576](entries/2025/000000/CVE-2025-4576) 🔥 📄 | Liferay Portal / DXP (blogs-web) | unknown | Portal 7.4.0–7.4.3.133、DXP 2025.Q1.0–2025.Q1.4 等（見通告） | com.liferay.blogs.web 6.0.139 |
| [CVE-2025-29927](entries/2025/020000/CVE-2025-29927) 🔥 📄 | Next.js (middleware) | 3.1 9.1 (GHSA) | 15.x <15.2.3、14.x <14.2.25、13.x <13.5.9、12.x <12.3.5 | 15.2.3、14.2.25、13.5.9、12.3.5 |
| [CVE-2025-54249](entries/2025/050000/CVE-2025-54249) 🔥 📄 | Adobe Experience Manager | 3.1 6.5 (GHSA) | 6.5.23.0 及更早 | 廠商修復版（APSB25-90） |
| [CVE-2026-86934](entries/2026/080000/CVE-2026-86934) 🔥 📄 | Claris FileMaker Server (Web Publishing Engine) | 3.1 9.1 (GHSA) | FileMaker Server 26.0.3 前 | 26.0.3 |
| [CVE-2026-120523](entries/2026/120000/CVE-2026-120523) | UserPro - Community and User Profile WordPress Plugin | 3.1 9.8 (Wordfence) | UserPro <= 5.1.17（Facebook Connect 啟用時） | 5.1.18（PoC README 載；GHSA/NVD 未載修復版） |
| [CVE-2026-25856](entries/2026/020000/CVE-2026-25856) 🔥 📄 | OpenBullet2 | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | OpenBullet2 <= 0.3.2 | 無修復版公開資料（GHSA 未載 first_patched_version） |
| [CVE-2026-154269](entries/2026/150000/CVE-2026-154269) 🔥 | Drupal core JSON:API module | unknown | Drupal core（JSON:API 模組啟用時）<10.6.24、>=11.0.0 <11.4.15、>=11.5.0 <11.5.1、>=12.0.0 <12.0.1 | 10.6.24／11.4.15／11.5.1／12.0.1（SA-CORE-2026-020） |
| [CVE-2026-154860](entries/2026/150000/CVE-2026-154860) 📄 | BiJetSoft BIOS Report | 3.1 10.0 (GHSA); 3.1 9.8 (researcher advisory BIJIE-C01-2026) | BIOS Report 6.1 B20240815 / 7.0 B20260212 | unknown（廠商未回應，無修復版本公開） |
| [GHSA-7375-c48v-92mx](entries/ghsa/GHSA-7375-c48v-92mx) 🦠 📄 | f0-content-parser (npm) | unknown | f0-content-parser >= 0 | 無修復版 |

### AI / LLM (206)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-85228](entries/2026/080000/CVE-2026-85228) | Amazon Deep Java Library (DJL) | 3.1 9.1 (AMZN); 4.0 8.8 (AMZN) | Amazon Deep Java Library (DJL) 0.13.0–0.36.0 | 0.37.0 |
| [CVE-2026-40217](entries/2026/040000/CVE-2026-40217) 🔥 | BerriAI LiteLLM | 3.1 8.8 (upstream PoC README) | LiteLLM before v1.83.11 (image digest pinning required; some rebuilt tags are not vulnerable) | v1.83.11+ (RestrictedPython) |
| [CVE-2026-130796](entries/2026/130000/CVE-2026-130796) | Flowise | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | 3.1.3-3.1.4 |  |
| [CVE-2026-102895](entries/2026/100000/CVE-2026-102895) 🔥 | GPUStack | 3.1 9.8 (GHSA) | < 2.2.0 | 2.2.0 |
| [CVE-2026-59726](entries/2026/050000/CVE-2026-59726) | Ruflo MCP Bridge | 3.1 10.0 (GHSA) | Ruflo < 3.16.3 (default docker-compose MCP bridge) | 3.16.3 |
| [CVE-2026-63129](entries/2026/060000/CVE-2026-63129) | mssql-mcp-core | 3.1 8.8 (GHSA) | mssql-mcp-core <= 0.5.0 (also reader <= 0.4.2, writer <= 0.4.2, server <= 0.5.2) | 0.6.0 |
| [CVE-2026-73678](entries/2026/070000/CVE-2026-73678) | Minds Platform | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | MindsDB Minds Platform 26.1.0 and earlier | No fixed release published in CVE record (2026-11-20) |
| [CVE-2026-77312](entries/2026/070000/CVE-2026-77312) | Flyto2 Core | 3.1 10.0 (GitHub) | Flyto2 Core <2.26.8 | 2.26.8 |
| [CVE-2026-77315](entries/2026/070000/CVE-2026-77315) | Flyto2 Core | 3.1 8.5 (GitHub) | Flyto2 Core <2.26.8 | 2.26.8 |
| [CVE-2026-63189](entries/2026/060000/CVE-2026-63189) | Dialoqbase | 3.1 9.8 (GHSA) | Dialoqbase <1.11.5 | 1.11.5 |
| [CVE-2026-76807](entries/2026/070000/CVE-2026-76807) | Todoist MCP Server | 3.1 9.3 (GHSA) | Todoist MCP Server <10.3.3 | 10.3.3 |
| [CVE-2026-130154](entries/2026/130000/CVE-2026-130154) | Zyrabit Platform | 3.1 9.1 (GHSA) | Zyrabit Platform <2.4.4 | 2.4.4 |
| [CVE-2026-77359](entries/2026/070000/CVE-2026-77359) | Jupyter MCP Server | 4.0 9.3 (GHSA) | Jupyter MCP Server <1.0.3 | 1.0.3 |
| [CVE-2026-131304](entries/2026/130000/CVE-2026-131304) | Splunk AI Assistant | 3.1 8.1 (Splunk) | Splunk AI Assistant <2.0.0 | 2.0.0 |
| [CVE-2026-131305](entries/2026/130000/CVE-2026-131305) | Splunk AI Assistant | 3.1 8.1 (Splunk) | Splunk AI Assistant <2.0.0 | 2.0.0 |
| [CVE-2026-93328](entries/2026/090000/CVE-2026-93328) | Google Cloud MCP Toolbox for Databases | 4.0 9.3 (GoogleCloud) | Google Cloud MCP Toolbox for Databases 1.2.0-1.4.0 | past 1.4.0 + allowlists (googleapis/mcp-toolbox#3454) |
| [CVE-2026-133968](entries/2026/130000/CVE-2026-133968) 🔥 | MONAI Label | 3.1 9.8 (MITRE) | MONAI Label through 0.8.5 | 0.8.6 (security release 2026-11-22; fix PR #1915) |
| [CVE-2026-48705](entries/2026/040000/CVE-2026-48705) | MONAI | 3.1 9.3 (GHSA) | MONAI before 1.6.1 (PydicomReader); MONAILabel deployments using it | MONAI 1.6.1 |
| [CVE-2026-118683](entries/2026/110000/CVE-2026-118683) | MONAI | 4.0 8.6 (VulnCheck) | MONAI 1.2.0 before 1.6.1 | MONAI 1.6.1 |
| [CVE-2026-54039](entries/2026/050000/CVE-2026-54039) | LibreChat | 3.1 8.1 (GHSA) | LibreChat 0.7.0 through 0.8.6 (local registration + social provider) | 0.8.6 |
| [CVE-2026-135211](entries/2026/130000/CVE-2026-135211) | BISHENG | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | BISHENG before 3.0.0 | 3.0.0 |
| [CVE-2026-130169](entries/2026/130000/CVE-2026-130169) | AutoGPT Platform | 3.1 10.0 (GHSA) | AutoGPT Platform 0.6.26 through 0.7.4 | 0.8.0 |
| [CVE-2026-118285](entries/2026/110000/CVE-2026-118285) | Azure Machine Learning | 3.1 9.6 (Microsoft) | Azure Machine Learning |  |
| [CVE-2026-50691](entries/2026/050000/CVE-2026-50691) | Microsoft 365 Copilot | 3.1 9.9 (Microsoft) | Microsoft 365 Copilot |  |
| [CVE-2026-64849](entries/2026/060000/CVE-2026-64849) | MLflow | 3.1 9.3 (GitHub) | MLflow < 3.15.0 | 3.15.0 |
| [CVE-2026-63766](entries/2026/060000/CVE-2026-63766) 📄 | GPT-SoVITS | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | GPT-SoVITS through 20250606v2pro | No known patch |
| [CVE-2026-59415](entries/2026/050000/CVE-2026-59415) 📄 | Spring AI TypesenseVectorStore | 3.1 10.0 (Spring) | Spring AI 1.0.0–1.0.10, 1.1.0–1.1.9, 2.0.0–2.0.2 | 2.0.3 (OSS); 2.0.2.1 / 1.1.10 / 1.0.11 (Enterprise Support Only) |
| [CVE-2026-33017](entries/2026/030000/CVE-2026-33017) | Langflow | 4.0 9.3 (GHSA); 3.1 9.8 (NVD) | Langflow before 1.9.0 | 1.9.0 |
| [CVE-2026-59822](entries/2026/050000/CVE-2026-59822) 📄 | LiteLLM | 4.0 8.8 (GHSA); 3.1 8.2 (NVD) | LiteLLM before 1.84.0 | 1.84.0 |
| [CVE-2026-137308](entries/2026/130000/CVE-2026-137308) 📄 | markdownify-mcp | 4.0 8.3 (VulnCheck); 3.1 7.4 (VulnCheck) | markdownify-mcp before 1.2.0 | 1.2.0 |
| [CVE-2026-114612](entries/2026/110000/CVE-2026-114612) 📄 | LiteLLM | 3.1 9.9 (GHSA) | LiteLLM 1.91.0 起，1.100.4 之前；另 1.101.x < 1.101.3、1.102.x < 1.102.2、1.103.x < 1.103.1 | 1.100.4；1.101.3；1.102.2；1.103.1；1.104.0-rc.2 |
| [CVE-2026-137953](entries/2026/130000/CVE-2026-137953) 📄 | Pydantic Deep | 4.0 8.8 (VulnCheck); 3.1 8.6 (VulnCheck) | Pydantic Deep 0.2.18–< 0.4.0 | 0.4.0 |
| [CVE-2026-136441](entries/2026/130000/CVE-2026-136441) 📄 | DBHub | 3.0 9.8 (ZDI) | Bytebase DBHub（MCP server） |  |
| [CVE-2026-101882](entries/2026/100000/CVE-2026-101882) 📄 | OpenClaw Windows Node | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | 2026.7.1 之前版本 | 2026.7.1 |
| [CVE-2026-102667](entries/2026/100000/CVE-2026-102667) 📄 | Joyland.ai | 3.1 8.3 (CISA); 4.0 9.0 (CISA) | Joyland.ai（全部版本，CNA 記錄） | 未公佈修復版本 |
| [CVE-2026-103764](entries/2026/100000/CVE-2026-103764) 📄 | Mooncake transfer engine | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | Mooncake transfer engine <0.3.13 | 0.3.13 |
| [CVE-2026-104334](entries/2026/100000/CVE-2026-104334) 📄 | Langflow OSS | 3.1 9.8 (IBM) | IBM Langflow OSS 1.0.0–1.12.2 | 1.12.3 |
| [CVE-2026-110616](entries/2026/110000/CVE-2026-110616) 📄 | NullHub | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | NullHub through 2026.5.29 | unknown |
| [CVE-2026-110769](entries/2026/110000/CVE-2026-110769) 📄 | holaOS | 4.0 8.3 (VulnCheck); 3.1 8.6 (VulnCheck) | holaOS through 2026.822.1 | unknown |
| [CVE-2026-116692](entries/2026/110000/CVE-2026-116692) 📄 | MLflow | 3.1 9.8 (GHSA) | MLflow 3.12.0rc0–3.17.0 之前版本（第三方評分器反序列化） | 3.17.0 |
| [CVE-2026-117574](entries/2026/110000/CVE-2026-117574) 📄 | AI Gateway payload processing | 3.1 9.1 (Red Hat) | ai-gateway-payload-processing（Red Hat AI Gateway） | unknown |
| [CVE-2026-138286](entries/2026/130000/CVE-2026-138286) 📄 | ComputerUseAgent AutoCua | 3.1 10.0 (VulDB); 4.0 10.0 (VulDB) | AutoCua 0.1.9 之前版本 | 0.2.0 |
| [CVE-2026-137567](entries/2026/130000/CVE-2026-137567) | llama.cpp | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | llama.cpp b11450 to before b12658 | b12658 |
| [CVE-2026-19807](entries/2026/010000/CVE-2026-19807) 📄 | ByteCoreStack – MCP Connector for AI Tools | 3.1 8.8 (Wordfence) | ByteCoreStack – MCP Connector for AI Tools 1.2.3 及之前 | 1.2.4 |
| [CVE-2026-32917](entries/2026/030000/CVE-2026-32917) 📄 | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 9.8 (NVD) | OpenClaw 2026.3.13 之前 | 2026.3.13 |
| [CVE-2026-32918](entries/2026/030000/CVE-2026-32918) 📄 | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 8.4 (GHSA) | OpenClaw 2026.3.11 之前 | 2026.3.11 |
| [CVE-2026-32922](entries/2026/030000/CVE-2026-32922) 📄 | OpenClaw | 4.0 9.4 (VulnCheck); 3.1 9.9 (GHSA) | OpenClaw 2026.3.11 之前 | 2026.3.11 |
| [CVE-2026-32924](entries/2026/030000/CVE-2026-32924) 📄 | OpenClaw | 4.0 6.9 (VulnCheck); 3.1 9.8 (NVD) | OpenClaw 2026.3.12 之前 | 2026.3.12 |
| [CVE-2026-32973](entries/2026/030000/CVE-2026-32973) 📄 | OpenClaw | 4.0 8.8 (VulnCheck); 3.1 9.8 (NVD) | OpenClaw 2026.3.11 之前 | 2026.3.11 |
| [CVE-2026-32975](entries/2026/030000/CVE-2026-32975) 📄 | OpenClaw | 4.0 6.9 (VulnCheck); 3.1 9.8 (NVD) | OpenClaw 2026.3.12 之前 | 2026.3.12 |
| [CVE-2026-32978](entries/2026/030000/CVE-2026-32978) 📄 | OpenClaw | 4.0 9.4 (VulnCheck); 3.1 8.0 (GHSA) | OpenClaw 2026.3.11 之前 | 2026.3.11 |
| [CVE-2026-32987](entries/2026/030000/CVE-2026-32987) 📄 | OpenClaw | 4.0 9.3 (VulnCheck); 3.1 9.8 (NVD) | OpenClaw 2026.3.13 之前 | 2026.3.13 |
| [CVE-2026-105192](entries/2026/100000/CVE-2026-105192) 📄 | LMCache | 3.1 9.8 (JFrog) | LMCache 0.3.9 至 0.5.6 之前 | 0.5.6 |
| [CVE-2026-120307](entries/2026/120000/CVE-2026-120307) | Beta9 worker | 3.1 9.9 (JFrog) | Beta9 worker 0.1.756 之前 | worker 0.1.756 |
| [CVE-2026-22172](entries/2026/020000/CVE-2026-22172) | OpenClaw | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | OpenClaw 2026.3.12 之前 | 2026.3.12 |
| [CVE-2026-28391](entries/2026/020000/CVE-2026-28391) | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 9.8 (VulnCheck) | OpenClaw 2026.2.2 之前 | 2026.2.2 |
| [CVE-2026-28466](entries/2026/020000/CVE-2026-28466) | OpenClaw | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | OpenClaw 2026.2.14 之前 | 2026.2.14 |
| [CVE-2026-28470](entries/2026/020000/CVE-2026-28470) | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 9.8 (VulnCheck) | OpenClaw 2026.2.2 之前 | 2026.2.2 |
| [CVE-2026-28474](entries/2026/020000/CVE-2026-28474) | OpenClaw Nextcloud Talk | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | OpenClaw Nextcloud Talk 2026.2.6 之前 | 2026.2.6 |
| [CVE-2026-30741](entries/2026/030000/CVE-2026-30741) | OpenClaw Agent Platform | 3.1 9.8 (NVD) | OpenClaw Agent Platform ≤2026.2.6 | v2026.2.7（第三方加固指南所稱，未經廠商通告確認） |
| [CVE-2026-33579](entries/2026/030000/CVE-2026-33579) | OpenClaw | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | OpenClaw 2026.3.28 之前 | 2026.3.28 |
| [CVE-2026-7700](entries/2026/000000/CVE-2026-7700) 📄 | Langflow | 3.1 8.8 (GHSA); 3.1 6.3 (VulDB) | Langflow 1.3.0 至 1.10.3 之前 | 1.10.3 |
| [CVE-2026-110186](entries/2026/110000/CVE-2026-110186) 📄 | Langflow OSS | 3.1 9.8 (ibm) | Langflow OSS 1.0.0 至 1.12.8 |  |
| [CVE-2026-28446](entries/2026/020000/CVE-2026-28446) 📄 | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 9.4 (VulnCheck) | OpenClaw < 2026.2.1（須啟用語音通話擴充） | 2026.2.2 |
| [CVE-2026-32916](entries/2026/030000/CVE-2026-32916) 📄 | OpenClaw | 4.0 9.2 (VulnCheck); 3.1 9.4 (VulnCheck) | OpenClaw 2026.3.7 至 2026.3.11 之前 | 2026.3.11 |
| [CVE-2026-45018](entries/2026/040000/CVE-2026-45018) 📄 | Chainlit | 3.1 9.8 (GitHub_M) | Chainlit 2.4.0rc0 至 2.12.0 之前（須啟用 MCP） | 2.12.0 |
| [CVE-2026-54143](entries/2026/050000/CVE-2026-54143) 📄 | OpenHuman | 3.1 9.8 (GitHub_M) | OpenHuman < 0.57.13 | 0.57.13 |
| [CVE-2026-32913](entries/2026/030000/CVE-2026-32913) | OpenClaw | 3.1 9.3 (VulnCheck); 4.0 8.8 (VulnCheck) | OpenClaw 2026.3.7 之前版本 | 2026.3.7 |
| [CVE-2026-43631](entries/2026/040000/CVE-2026-43631) | llama.cpp | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | llama.cpp builds b7492 through b9060（llama-server，--sleep-idle-seconds） | unknown |
| [CVE-2026-43632](entries/2026/040000/CVE-2026-43632) | llama.cpp | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | llama.cpp builds b7492 through b9060（llama-server 權杖化端點） | unknown |
| [CVE-2026-118375](entries/2026/110000/CVE-2026-118375) | llama.cpp | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | llama.cpp b8841 before b11865（ggml-rpc RDMA transport，rdma_recv() 函式） | b11865 |
| [CVE-2024-21576](entries/2024/020000/CVE-2024-21576) | ComfyUI-Bmad-Nodes | 4.0 10.0 (Snyk); 3.1 10.0 (Snyk) | ComfyUI-Bmad-Nodes（BuildColorRangeHSVAdvanced、FilterContour、FindContour 節點） | unknown |
| [CVE-2024-21577](entries/2024/020000/CVE-2024-21577) | ComfyUI-Ace-Nodes | 4.0 10.0 (Snyk); 3.1 10.0 (Snyk) | ComfyUI-Ace-Nodes（ACE_ExpressionEval 節點） | unknown |
| [CVE-2026-54145](entries/2026/050000/CVE-2026-54145) | OpenHuman | 3.1 8.8 (GitHub_M) | OpenHuman < 0.57.5 | 0.57.5 |
| [CVE-2026-54146](entries/2026/050000/CVE-2026-54146) | OpenHuman | 3.1 8.8 (GitHub_M) | OpenHuman 0.53.15 至 0.57.5 之前（macOS） | 0.57.5 |
| [CVE-2026-67547](entries/2026/060000/CVE-2026-67547) | taOS | 3.1 8.8 (GitHub_M) | taOS < 1.0.0-beta.23 | 1.0.0-beta.23 |
| [CVE-2026-67623](entries/2026/060000/CVE-2026-67623) 📄 | Mistral Vibe | 4.0 8.6 (VulnCheck); 3.1 8.8 (VulnCheck) | Mistral Vibe < 2.23.3 | 2.23.3 |
| [CVE-2026-70482](entries/2026/070000/CVE-2026-70482) 📄 | Open WebUI | 3.1 8.1 (GitHub_M); 3.1 8.8 (NVD) | Open WebUI 0.8.0–< 0.11.0（ENABLE_OAUTH_TOKEN_EXCHANGE=True） | 0.11.0 |
| [CVE-2026-72776](entries/2026/070000/CVE-2026-72776) 📄 | AgenticSeek | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | AgenticSeek commit fc242c7 及之前 | commit f1eb2cfc（PR #534） |
| [CVE-2026-75149](entries/2026/070000/CVE-2026-75149) 📄 | marimo | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | marimo < 0.23.15 | 0.23.15 |
| [CVE-2026-8182](entries/2026/000000/CVE-2026-8182) 📄 | Langflow OSS | 3.1 8.8 (IBM) | Langflow OSS 1.0.0 至 1.10.3 | 1.11.0 |
| [CVE-2026-82033](entries/2026/080000/CVE-2026-82033) 📄 | DeepSeek Harness | 4.0 8.6 (VulnCheck); 3.1 8.4 (VulnCheck) | DeepSeek Harness 0.1.2-alpha.2 之前版本（commit 3e24087） | 0.1.2-alpha.2 |
| [CVE-2026-82418](entries/2026/080000/CVE-2026-82418) 📄 | IBM Watson Speech Services Cartridge | 3.1 9.8 (IBM) | IBM Watson Speech Services Cartridge 4.0.0 至 5.4.0 | unknown |
| [CVE-2026-139989](entries/2026/130000/CVE-2026-139989) 📄 | languagemodels | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | languagemodels <= 1.0.0 | 1.0.1 |
| [CVE-2026-129995](entries/2026/120000/CVE-2026-129995) 📄 | mcp-ssh-manager | 3.1 8.8 (GitHub) | mcp-ssh-manager 3.8.5 之前版本 | 3.8.5 |
| [CVE-2026-137189](entries/2026/130000/CVE-2026-137189) 📄 | Jupyter MCP Server | 4.0 9.3 (GHSA) | Jupyter MCP Server 2.1.3 之前版本 | 2.1.3 |
| [CVE-2026-9198](entries/2026/000000/CVE-2026-9198) 📄 | IBM Langflow | 3.1 9.8 (IBM) | IBM Langflow OSS 1.0.0–1.10.0 | 1.10.1 |
| [CVE-2026-93449](entries/2026/090000/CVE-2026-93449) 📄 | IBM Langflow | 3.1 8.5 (IBM) | IBM Langflow OSS 1.0.0–1.12.2 | 1.12.3 |
| [CVE-2026-93675](entries/2026/090000/CVE-2026-93675) 📄 | IBM Langflow | 3.1 8.8 (IBM); 3.1 9.8 (NVD) | IBM Langflow OSS 1.0.0–1.12.2 | 1.12.3 |
| [CVE-2026-140281](entries/2026/140000/CVE-2026-140281) 📄 | GPT-SoVITS | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | GPT-SoVITS 20250606v2pro 及之前版本 | unknown |
| [CVE-2026-9764](entries/2026/000000/CVE-2026-9764) 📄 | IBM Bob | 3.1 8.8 (IBM) | IBM Bob 1.0.4–2.0.1 | unknown |
| [CVE-2026-97655](entries/2026/090000/CVE-2026-97655) | IBM Langflow | 3.1 8.8 (IBM) | IBM Langflow OSS 1.0.0–1.12.2 | 1.12.3 |
| [CVE-2026-97673](entries/2026/090000/CVE-2026-97673) | IBM Langflow | 3.1 8.8 (IBM) | IBM Langflow OSS 1.0.0–1.12.2 | 1.12.3 |
| [CVE-2026-97693](entries/2026/090000/CVE-2026-97693) | Yuxi | 3.1 9.9 (GHSA) | Yuxi 知識庫平臺 0.6.0.beta1 至 0.7.1 之前版本 | 0.7.1 |
| [CVE-2026-125926](entries/2026/120000/CVE-2026-125926) 📄 | mcp-gateway-registry | 3.1 8.5 (GHSA); 4.0 6.3 (GHSA) | Amazon mcp-gateway-registry < 1.35.0 | 1.35.0 |
| [CVE-2026-137186](entries/2026/130000/CVE-2026-137186) 📄 | pluggedin-app | 4.0 8.7 (GHSA) | pluggedin-app 4.0.0 之前 | 4.0.0 |
| [CVE-2026-127222](entries/2026/120000/CVE-2026-127222) 📄 | SGLang | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | SGLang 0.5.8–0.5.21 | 0.5.22 (commit 3fb7219) |
| [CVE-2026-77383](entries/2026/070000/CVE-2026-77383) | mcp-ssh-manager | 4.0 8.7 (GHSA) | mcp-ssh-manager before 3.6.7 | 3.6.7 |
| [CVE-2026-141339](entries/2026/140000/CVE-2026-141339) 📄 | dgenerate | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | dgenerate 6.0.0 development builds | commit b64fe08 |
| [CVE-2026-141343](entries/2026/140000/CVE-2026-141343) 📄 | DLOmix | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | DLOmix 0.2.8 before 0.4.1 | 0.4.1 |
| [CVE-2026-59417](entries/2026/050000/CVE-2026-59417) 📄 | Spring AI (spring-ai-redis-semantic-cache) | 3.1 9.1 (VMware) | Spring AI 2.0.0–2.0.2、1.1.0–1.1.9、1.0.0–1.0.10 | 2.0.3、1.1.10、1.0.11 |
| [CVE-2026-85259](entries/2026/080000/CVE-2026-85259) 📄 | Gemini CLI / run-gemini-cli | 4.0 10.0 (Google) | Gemini CLI 與 run-gemini-cli GitHub Action 2026-05-12 之前版本 | 0.39.1 / 0.40.0-preview.3（Gemini CLI），0.1.22（run-gemini-cli） |
| [CVE-2026-141591](entries/2026/140000/CVE-2026-141591) 📄 | mcp-fetch-server | 4.0 9.2 (VulnCheck); 3.1 8.6 (VulnCheck) | mcp-fetch-server <1.2.0 | 1.2.0 |
| [CVE-2026-140348](entries/2026/140000/CVE-2026-140348) 📄 | PraisonAI aiui | 4.0 9.3 (VulnCheck); 3.1 9.1 (VulnCheck) | aiui < 0.3.155 | 0.3.155 |
| [CVE-2026-76092](entries/2026/070000/CVE-2026-76092) 📄 | Docker MCP Gateway | 4.0 9.2 (GHSA) | MCP Gateway >= 0.25.0, < 0.43.1 | 0.43.1 |
| [CVE-2026-76099](entries/2026/070000/CVE-2026-76099) 📄 | Docker MCP Gateway | 4.0 9.0 (GHSA) | MCP Gateway 0.9.3 to < 0.43.1 | 0.43.1 |
| [CVE-2026-76812](entries/2026/070000/CVE-2026-76812) | CKAN MCP Server | 3.1 9.3 (GHSA) | CKAN MCP Server < 0.4.110（隨附 HTTP 部署） | 0.4.110 |
| [CVE-2026-142487](entries/2026/140000/CVE-2026-142487) | Joinly | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Joinly 0.3.2 before 0.5.4 | 0.5.4 |
| [CVE-2026-133453](entries/2026/130000/CVE-2026-133453) | AutoGPT | 3.1 9.1 (security-advisories@github.com) | AutoGPT 0.7.1–0.10.0 | 0.11.0 |
| [CVE-2026-133462](entries/2026/130000/CVE-2026-133462) | AutoGPT | 3.1 8.7 (security-advisories@github.com) | AutoGPT 0.6.49–< 0.11.0 | 0.11.0 |
| [CVE-2026-14534](entries/2026/010000/CVE-2026-14534) 📄 | Fickling | 3.1 8.8 (aa17e1a1-c329-4d6e-a1ed-8d0188aea082) | fickling ≤ 0.1.10 | 0.1.11 |
| [CVE-2026-14535](entries/2026/010000/CVE-2026-14535) 📄 | Fickling | 3.1 8.8 (aa17e1a1-c329-4d6e-a1ed-8d0188aea082); 3.1 9.8 (nvd@nist.gov) | fickling ≤ 0.1.11 | 0.1.12 |
| [CVE-2026-120069](entries/2026/120000/CVE-2026-120069) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-120601](entries/2026/120000/CVE-2026-120601) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-122088](entries/2026/120000/CVE-2026-122088) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-127065](entries/2026/120000/CVE-2026-127065) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-127067](entries/2026/120000/CVE-2026-127067) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-128867](entries/2026/120000/CVE-2026-128867) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-128876](entries/2026/120000/CVE-2026-128876) | Langflow | 3.1 8.8 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-128877](entries/2026/120000/CVE-2026-128877) | Langflow | 3.1 8.5 (psirt@us.ibm.com) | Langflow 1.0.0 至 1.13.0 | 1.13.1 |
| [CVE-2026-115550](entries/2026/110000/CVE-2026-115550) | Langflow OSS | 3.1 9.9 (psirt@us.ibm.com) | Langflow OSS 1.0.0–1.13.0 | 1.13.1 |
| [CVE-2026-115555](entries/2026/110000/CVE-2026-115555) | Langflow OSS | 3.1 9.9 (psirt@us.ibm.com) | Langflow OSS 1.0.0–1.13.0 | 1.13.1 |
| [CVE-2026-61539](entries/2026/060000/CVE-2026-61539) | Xinference | 3.1 10.0 (security-advisories@github.com) | Xinference 2.5.0 及之前版本 | v2.7.0（修復提交 1b3d220） |
| [CVE-2026-61808](entries/2026/060000/CVE-2026-61808) | LightRAG | 3.1 9.8 (security-advisories@github.com) | LightRAG 1.5.4 及之前版本 | 未載明（修復提交 0bd1024；見 GHSA-mmg5-8x8q-v934） |
| [CVE-2026-62217](entries/2026/060000/CVE-2026-62217) 📄 | OpenClaw | 3.1 8.8 (disclosure@vulncheck.com); 4.0 7.7 (disclosure@vulncheck.com) | OpenClaw 2026.5.14-beta.1–2026.5.27 之前版本 | 2026.5.27 |
| [CVE-2026-62316](entries/2026/060000/CVE-2026-62316) 📄 | Microsoft UFO | 3.1 8.8 (security-advisories@github.com) | Microsoft UFO 3.0.8 之前版本 | 3.0.8 |
| [CVE-2026-62674](entries/2026/060000/CVE-2026-62674) 📄 | Omnigent | 3.1 9.0 (security-advisories@github.com) | Omnigent 0.3.0 之前版本 | 0.3.0 |
| [CVE-2026-63378](entries/2026/060000/CVE-2026-63378) 📄 | TAKO AI Agent for Okta | 3.1 8.8 (security-advisories@github.com) | TAKO AI Agent for Okta 3.0.1-beta 之前版本 | 3.0.1-beta |
| [CVE-2026-65091](entries/2026/060000/CVE-2026-65091) 📄 | NVIDIA OpenShell | 3.1 8.8 (NVIDIA) | NVIDIA OpenShell 0–0.0.33（全部平臺） | v0.0.34 |
| [CVE-2026-118743](entries/2026/110000/CVE-2026-118743) 📄 | Microsoft Copilot | 3.1 9.6 (Microsoft) | Microsoft Copilot | 服務端修復（見 MSRC） |
| [CVE-2026-68934](entries/2026/060000/CVE-2026-68934) 📄 | code-review-mcp-server | 4.0 8.7 (GHSA) | code-review-mcp-server 1.5.3 之前版本 | 1.5.3 |
| [CVE-2026-144607](entries/2026/140000/CVE-2026-144607) 📄 | Tencent WeKnora | 4.0 8.7 (VulnCheck); 3.1 8.3 (VulnCheck) | Tencent WeKnora 0.3.2–0.9.1 | commit e4f6a4ce（PR #6343） |
| [CVE-2026-145359](entries/2026/140000/CVE-2026-145359) 📄 | MCPJungle | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | MCPJungle 0.1.11–0.4.7 | 未確認（截至 2026-12-05 尚無修復版本） |
| [CVE-2026-137056](entries/2026/130000/CVE-2026-137056) 📄 | DeepSeek-Reasonix | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | 2.53.0 之前（1.x 含 v1.39.7） | 2.53.0 |
| [CVE-2026-33057](entries/2026/030000/CVE-2026-33057) | Mesop | 3.1 9.8 (GHSA) | 1.2.2 之前 | 1.2.3 |
| [CVE-2026-145607](entries/2026/140000/CVE-2026-145607) 📄 | MONAI | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | 1.6.2 之前 | 1.6.2 |
| [CVE-2026-145608](entries/2026/140000/CVE-2026-145608) 📄 | MONAI | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | 1.0.0–1.6.1 | 1.6.2 |
| [CVE-2026-145610](entries/2026/140000/CVE-2026-145610) 📄 | MONAI | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | 1.6.2 之前 | 1.6.2 |
| [CVE-2026-145611](entries/2026/140000/CVE-2026-145611) 📄 | MONAI | 3.1 7.5 (VulnCheck); 4.0 8.7 (VulnCheck) | 1.6.2 之前 | 1.6.2 |
| [CVE-2026-145614](entries/2026/140000/CVE-2026-145614) 📄 | MONAI | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | 1.6.2 之前 | 1.6.2 |
| [CVE-2026-145654](entries/2026/140000/CVE-2026-145654) 📄 | Obot | 3.1 9.6 (VulnCheck); 4.0 9.3 (VulnCheck) | 0.21.1–0.28.1 | 0.28.2 |
| [CVE-2026-145661](entries/2026/140000/CVE-2026-145661) 📄 | ARTEX | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | 0.7.0 之前 | 0.7.0 |
| [CVE-2026-145672](entries/2026/140000/CVE-2026-145672) 📄 | LiteLLM | 3.1 10.0 (disclosure@vulncheck.com); 4.0 10.0 (disclosure@vulncheck.com) | 1.103.10 之前；1.104.x 1.104.8 之前；1.105.x 1.105.6 之前；1.106.x 1.106.5 之前（僅 Enterprise 授權代理） | 1.103.10 / 1.104.8 / 1.105.6 / 1.106.5 |
| [CVE-2026-145805](entries/2026/140000/CVE-2026-145805) 📄 | FiftyOne | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | 1.22.1 及之前 |  |
| [CVE-2026-77245](entries/2026/070000/CVE-2026-77245) 📄 | MCP Atlassian | 4.0 8.7 (GHSA) | before 0.22.0 | 0.22.0 |
| [CVE-2026-145373](entries/2026/140000/CVE-2026-145373) 📄 | MCP Atlassian | 4.0 8.7 (GHSA) | before 0.22.0 | 0.22.0 |
| [CVE-2026-146607](entries/2026/140000/CVE-2026-146607) 📄 | SkillHub | 3.1 7.4 (VulnCheck); 4.0 9.1 (VulnCheck) | 0.2.4 through 0.2.30 |  |
| [CVE-2026-62970](entries/2026/060000/CVE-2026-62970) 📄 | Nextcloud MCP Server | 3.1 8.6 (GHSA) | nextcloud-mcp-server 0.126.4 之前 | 0.126.4 |
| [CVE-2026-108391](entries/2026/100000/CVE-2026-108391) 📄 | mobile-mcp | 4.0 8.7 (GHSA) | mobile-mcp 0.0.51 之前 | 0.0.51 |
| [CVE-2026-88062](entries/2026/080000/CVE-2026-88062) 📄 | OmniRoute | 4.0 9.5 (GHSA) | OmniRoute ≤ 3.8.49（NVD；GHSA 列 ≤ 3.8.50） | unknown |
| [CVE-2026-147579](entries/2026/140000/CVE-2026-147579) 📄 | AIO Sandbox | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | AIO Sandbox through 1.11.0 | unknown |
| [CVE-2026-77631](entries/2026/070000/CVE-2026-77631) 📄 | SQLite MCP Server | 4.0 9.3 (GHSA) | SQLite MCP Server < 1.1.0（Streamable HTTP 部署未認證可達） | 1.1.0 |
| [CVE-2026-119706](entries/2026/110000/CVE-2026-119706) | InternLM LMDeploy | 3.1 9.8 (GHSA); 4.0 9.3 (VulnCheck) | LMDeploy 0.9.0–0.18.0 | unknown |
| [CVE-2026-22812](entries/2026/020000/CVE-2026-22812) 📄 | OpenCode | 3.1 8.8 (GHSA) | OpenCode < 1.0.216 | 1.0.216 |
| [CVE-2026-88899](entries/2026/080000/CVE-2026-88899) 📄 | Knowns | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | knowns < 0.31.0 | 0.31.0 |
| [CVE-2026-129817](entries/2026/120000/CVE-2026-129817) 📄 | Apache Submarine | 3.1 9.8 (CISA-ADP) | Apache Submarine all versions (<= 0.8.0) | none (project retired, no fix planned) |
| [CVE-2026-33309](entries/2026/030000/CVE-2026-33309) | Langflow | 3.1 9.9 (GHSA) | Langflow 1.2.0–1.8.1 | 1.9.0 |
| [CVE-2026-144435](entries/2026/140000/CVE-2026-144435) 🔥 📄 | F5 AI Guardrails and F5 AI Red Team | 3.1 6.5 (F5); 4.0 8.5 (F5) | F5 AI Guardrails and F5 AI Red Team 10.102.0–10.160.5（CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL 設為非默認值 True 時） | 10.160.5.1 |
| [CVE-2026-149091](entries/2026/140000/CVE-2026-149091) 📄 | Witsy | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Witsy through 3.5.2 |  |
| [CVE-2026-149132](entries/2026/140000/CVE-2026-149132) 📄 | OmniRoute | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | OmniRoute before v3.8.52 | 3.8.52 |
| [CVE-2026-149140](entries/2026/140000/CVE-2026-149140) 📄 | SGLang | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | SGLang through 1.0.0 |  |
| [CVE-2026-95857](entries/2026/090000/CVE-2026-95857) 📄 | CircleCI MCP Server | 3.1 8.8 (GHSA) | mcp-server-circleci < 0.19.1 | 0.19.1 |
| [CVE-2026-133994](entries/2026/130000/CVE-2026-133994) 📄 | LM Studio | 3.0 9.1 (ZDI) | LM Studio < 0.4.16 | 0.4.16 |
| [CVE-2026-133995](entries/2026/130000/CVE-2026-133995) 📄 | LM Studio | 3.0 9.8 (ZDI) | LM Studio < 0.4.16 | 0.4.16 |
| [CVE-2026-149027](entries/2026/140000/CVE-2026-149027) 📄 | Cursor | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Cursor through 3.9.8 |  |
| [CVE-2026-149207](entries/2026/140000/CVE-2026-149207) 📄 | @platformatic/mcp | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | @platformatic/mcp 1.1.0 before 2.5.3 | 2.5.3 |
| [CVE-2026-63631](entries/2026/060000/CVE-2026-63631) 📄 | Kubeflow Model Registry | 3.1 9.9 (GHSA) | Kubeflow Model Registry < 0.3.11 (py) | 0.3.11 |
| [CVE-2026-96779](entries/2026/090000/CVE-2026-96779) 📄 | NewClaw | 3.1 9.8 (GHSA) | NewClaw < 2.0.1 (dashboard password set via UI without DASHBOARD_PASSWORD env) | 2.0.1 |
| [CVE-2026-150649](entries/2026/150000/CVE-2026-150649) 📄 | Letta | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Letta <= 0.16.8 (default compose.yaml deployment) | unknown |
| [GHSA-997x-r2vh-w8r5](entries/ghsa/GHSA-997x-r2vh-w8r5) 🦠 📄 | zotero-mcp-server (PyPI) | unknown | zotero-mcp-server = 0.18.1 | 無修復版；乾淨版 0.18.0 已重成 PyPI 最新版 |
| [GHSA-pwmf-wpm2-3jgm](entries/ghsa/GHSA-pwmf-wpm2-3jgm) 🦠 📄 | @zebbern/hacktricks-mcp (npm) | unknown | @zebbern/hacktricks-mcp = 0.3.2、0.3.6、0.3.8 | 無修復版 |
| [GHSA-qxxf-4692-6m35](entries/ghsa/GHSA-qxxf-4692-6m35) 🦠 📄 | anthropic-utils (PyPI) | unknown | anthropic-utils = 0.28.1、0.28.2 | 無修復版 |
| [GHSA-rgcw-2wxx-4x2f](entries/ghsa/GHSA-rgcw-2wxx-4x2f) 🦠 📄 | claude-utils (PyPI) | unknown | claude-utils = 1.0.0、1.0.2、1.0.3 | 無修復版 |
| [CVE-2026-151063](entries/2026/150000/CVE-2026-151063) 📄 | SD.Next | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | SD.Next through 2026-12-01 (<= master 4e96b31, 2026-12-07) |  |
| [CVE-2026-150804](entries/2026/150000/CVE-2026-150804) 📄 | open-gsd gsd-core | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | open-gsd gsd-core ≤ 1.24.0（gsd-mcp-server） | 修復 commit 96844df6e5c5e9adab0d9ebd9605bc73e1c52b97 |
| [CVE-2026-90898](entries/2026/090000/CVE-2026-90898) 🔥 📄 | Bifrost AI gateway | 3.1 9.8 (JFrog) | Bifrost transports < 2.1.0（含 1.6.x 全線；管理認證關閉時，governance.auth_config.is_enabled=false 為預設） | transports 2.1.0 |
| [CVE-2026-151883](entries/2026/150000/CVE-2026-151883) 📄 | ARTEX | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ARTEX <= 0.7.1 | 0.7.2 |
| [CVE-2026-151906](entries/2026/150000/CVE-2026-151906) 📄 | ARTEX | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ARTEX <= 0.7.1 | 0.7.2 |
| [CVE-2026-151911](entries/2026/150000/CVE-2026-151911) 📄 | ARTEX | 3.1 9.6 (VulnCheck); 4.0 9.4 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151915](entries/2026/150000/CVE-2026-151915) 📄 | ARTEX | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151918](entries/2026/150000/CVE-2026-151918) 📄 | ARTEX | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151919](entries/2026/150000/CVE-2026-151919) 📄 | ARTEX | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151920](entries/2026/150000/CVE-2026-151920) 📄 | ARTEX | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151921](entries/2026/150000/CVE-2026-151921) 📄 | ARTEX | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-151925](entries/2026/150000/CVE-2026-151925) 📄 | ARTEX | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | ARTEX <= 0.7.0 | 0.7.1 |
| [CVE-2026-152634](entries/2026/150000/CVE-2026-152634) 📄 | Schmitech ORBIT | 3.1 9.1 (VulnCheck); 4.0 9.3 (VulnCheck); 3.1 8.2 (GHSA) | Schmitech ORBIT <= 2.23.0 | 2.23.1 |
| [GHSA-3jf7-33vc-hgf4](entries/ghsa/GHSA-3jf7-33vc-hgf4) 📄 | network-ai (npm) | 3.1 8.6 (GHSA) | network-ai <= 5.13.3 | 5.13.4 |
| [CVE-2026-152952](entries/2026/150000/CVE-2026-152952) 📄 | mcp-atlassian | 3.1 9.6 (VulnCheck); 4.0 9.3 (VulnCheck); 3.1 9.6 (GHSA) | mcp-atlassian < 0.24.1 | 0.24.1 |
| [CVE-2026-152979](entries/2026/150000/CVE-2026-152979) 📄 | mcp-atlassian | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck); 3.1 10.0 (GHSA) | mcp-atlassian >= 0.22.0, < 0.23.1 | 0.23.1 |
| [GHSA-26w2-f4rr-5w8m](entries/ghsa/GHSA-26w2-f4rr-5w8m) 🦠 📄 | @reachdog/mcp (npm) | unknown | @reachdog/mcp = 0.1.1 | 無修復版 |
| [CVE-2026-3059](entries/2026/000000/CVE-2026-3059) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.5, < 0.5.10 | 0.5.10 |
| [CVE-2026-3060](entries/2026/000000/CVE-2026-3060) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.7, < 0.5.21 | 0.5.21 |
| [CVE-2026-7301](entries/2026/000000/CVE-2026-7301) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.5, < 0.5.22 | 0.5.22 |
| [CVE-2026-15969](entries/2026/010000/CVE-2026-15969) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.4.post1, < 0.5.21 | 0.5.21 |
| [CVE-2026-15976](entries/2026/010000/CVE-2026-15976) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.8, < 0.5.23 | 0.5.23 |
| [CVE-2026-15978](entries/2026/010000/CVE-2026-15978) 📄 | SGLang | 3.1 9.1 (GHSA); 3.1 7.5 (GHSA-global) | sglang >= 0.4.0, < 1.0.0 | 1.0.0 |
| [CVE-2026-93088](entries/2026/090000/CVE-2026-93088) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.11, < 1.0.0 | 1.0.0 |
| [CVE-2026-126021](entries/2026/120000/CVE-2026-126021) 📄 | SGLang | 3.1 9.8 (GHSA) | sglang >= 0.5.10rc0, < 0.5.23 | 0.5.23 |
| [CVE-2023-43472](entries/2023/040000/CVE-2023-43472) 🔥 📄 | MLflow | 3.1 7.5 (NVD) | mlflow <= 2.8.1（GHSA 範圍 < 2.9.0） | 2.9.0 |
| [CVE-2024-2928](entries/2024/000000/CVE-2024-2928) 🔥 📄 | MLflow | 3.1 7.5 (NVD) | mlflow < 2.11.3 | 2.11.3 |
| [CVE-2026-41268](entries/2026/040000/CVE-2026-41268) 🔥 📄 | Flowise | 3.1 9.8 (NVD); 3.0 7.7 (GHSA) | flowise／flowise-components <= 3.0.13 | 3.1.0 |
| [CVE-2026-77244](entries/2026/070000/CVE-2026-77244) 🔥 📄 | mcp-atlassian (HTTP transport) | 3.1 10.0 (GHSA) | mcp-atlassian < 0.22.0（HTTP transport） | 0.22.0 |
| [CVE-2026-138442](entries/2026/130000/CVE-2026-138442) 🔥 📄 | ServiceNow AI Platform | 4.0 9.3 (ServiceNow PSIRT (CNA)) | ServiceNow AI Platform（廠商未公開受影響版本號；託管實例已部署更新，合作夥伴與自架客戶已獲提供更新） | 依廠商 KB3241765 套用更新或升級至修復版（修復版號未公開） |
| [CVE-2026-154786](entries/2026/150000/CVE-2026-154786) 📄 | Open WebUI | 3.1 9.6 (GHSA) | Open WebUI >= 0.13.0, < 0.13.5（僅限已設定 terminal server 連線的部署；預設安裝無此連線、不受影響） | Open WebUI 0.13.5 |
| [GHSA-7x2r-9frc-mwc6](entries/ghsa/GHSA-7x2r-9frc-mwc6) 🦠 📄 | tencent-pcmgr-mcp (npm) | unknown | tencent-pcmgr-mcp = 1.0.9 | 無修復版 |
| [CVE-2026-42271](entries/2026/040000/CVE-2026-42271) 🔥 📄 | LiteLLM | 3.1 8.8 (GHSA); 4.0 8.7 (GHSA) | litellm >= 1.74.2, < 1.83.7 | 1.83.7 |

### Network & Security (653)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-130151](entries/2026/130000/CVE-2026-130151) | Okta Privileged Access Gateway | 3.1 8.5 (Okta) | Okta Privileged Access Gateway <1.116.3 (RDP support) | 1.116.3 |
| [CVE-2026-95643](entries/2026/090000/CVE-2026-95643) | ManageEngine DDI Central | 3.1 9.1 (Zohocorp) | Zohocorp ManageEngine DDI Central build <6500 | 6500 |
| [CVE-2026-95645](entries/2026/090000/CVE-2026-95645) | ManageEngine DDI Central | 3.1 9.1 (Zohocorp) | Zohocorp ManageEngine DDI Central build <6500 | 6500 |
| [CVE-2026-104935](entries/2026/100000/CVE-2026-104935) 📄 | Ivanti Connect Secure | 3.1 8.6 (Ivanti) | Ivanti Connect Secure 25.1.1.2 and prior; 25.1.2.2 and prior; 22.8R2.5 and prior | 25.1.1.3 / 22.8R2.6 |
| [CVE-2026-111357](entries/2026/110000/CVE-2026-111357) 📄 | Ivanti Connect Secure | 3.1 7.0 (NVD); 3.1 8.8 (Ivanti) | Ivanti Connect Secure 25.1.1.2 and prior; 25.1.2.2 and prior; 22.8R2.5 and prior | 25.1.1.3 / 22.8R2.6 |
| [CVE-2026-118527](entries/2026/110000/CVE-2026-118527) 📄 | Ivanti Connect Secure | 3.1 4.3 (Ivanti) | Ivanti Connect Secure 25.1.1.2 and prior; 25.1.2.2 and prior; 22.8R2.5 and prior | 25.1.1.3 / 22.8R2.6 |
| [CVE-2026-123007](entries/2026/120000/CVE-2026-123007) 🔥 | F5 NGINX HTTP/2 | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX Open Source 1.9.5–1.30.6 and 1.31.0–1.31.8 with HTTP/2 enabled | Open Source 1.30.7 / 1.31.9; NGINX Plus 37.3.0.1 / 37.0.8.1 |
| [CVE-2026-129287](entries/2026/120000/CVE-2026-129287) | N-able N-central | 4.0 8.3 (N-able (CNA)) | before 2026.4.1 Hotfix 3 | 2026.4.1 Hotfix 3 (build 2026.4.1.39) |
| [CVE-2026-119958](entries/2026/110000/CVE-2026-119958) | Windows LDAP | 3.1 9.8 (Microsoft) | Windows 10 1607–Windows 11 26H2、Windows Server 2016–2025 | 2026 年 11 月安全更新 |
| [CVE-2026-123039](entries/2026/120000/CVE-2026-123039) | Check Point Gaia OS | 3.1 7.8 (Check Point) | Gaia OS R81–R82.20（Quantum 網關、Force 防火牆、安全管理/日誌服務器、多域、Maestro） | Jumbo Hotfix：R82.20 Take 14、R82.10 Take 52、R82 Take 132、R81.20 Take 174 |
| [CVE-2026-123158](entries/2026/120000/CVE-2026-123158) 🔥 | OpenSSH sshd | 3.1 8.1 (MITRE) | OpenSSH < 10.6p2（Linux + musl libc 且無 PAM，如 Alpine Linux） | OpenSSH 10.6p2 |
| [CVE-2026-123218](entries/2026/120000/CVE-2026-123218) | IBM Aspera Faspex 5 | 3.1 9.8 (IBM) | Faspex 5.0.0–5.0.19 | 5.0.19 PL1（Fix Pack 1） |
| [CVE-2026-111560](entries/2026/110000/CVE-2026-111560) 🔥 | Barracuda ESG / ADC / WAF / WSG | 4.0 8.6 (Mandiant); 3.1 7.2 (NVD) | ESG ≤ 9.4.0.27；ADC ≤ 6.4.0；WAF ≤ 11.0.1；WSG ≤ 16.1.100.100；BMA ≤ 5.5.4.0；WCC ≤ 2.2.1 | ESG 9.4.0.030；其餘產品按廠商通告補丁升級 |
| [CVE-2026-116606](entries/2026/110000/CVE-2026-116606) 🔥 | Barracuda ESG | 4.0 9.3 (Mandiant); 3.1 9.8 (NVD) | ESG < 9.4.0.030 | 9.4.0.030 |
| [CVE-2026-19868](entries/2026/010000/CVE-2026-19868) 🔥 | SonicWall SonicOS | 3.1 7.5 (CISA-ADP); 3.1 7.1 (SonicWall) | Gen7 7.3.3-7015 及更早；Gen8 8.2.2-8015 及更早 | Gen7 7.3.4-7013 及更高；Gen8 8.2.3-8015 及更高 |
| [CVE-2026-129271](entries/2026/120000/CVE-2026-129271) | N-able N-central Patch Management | 4.0 8.5 (N-able) | Patch Management Component < 2.14.4.5829 | 2.14.4.5829（隨 N-central 2026.4.1 Hotfix 3，build 2026.4.1.39，2026-11-16） |
| [CVE-2026-129280](entries/2026/120000/CVE-2026-129280) | N-able N-central | 4.0 9.3 (N-able) | N-central < 2026.4.1 HF3 | 2026.4.1 HF3（build 2026.4.1.39，2026-11-16） |
| [CVE-2026-114713](entries/2026/110000/CVE-2026-114713) | UnrealIRCd | 3.1 8.6 (GHSA) | 6.0.0–6.2.7 (5.x EOL also affected) | 6.2.7.1 / hotfix bundle-20261107 |
| [CVE-2026-116779](entries/2026/110000/CVE-2026-116779) | FreeSWITCH | 3.1 9.8 (GHSA) | <= 1.11.2 | 1.11.3 (adds enable-chat-api-proto, off by default) |
| [CVE-2026-119618](entries/2026/110000/CVE-2026-119618) | Apache httpd mod_http2 | 3.1 8.1 (NVD); 3.1 9.8 (Red Hat) | httpd 2.4.55–2.4.70, mod_h2 2.0.8–2.0.42 | 2.4.71, mod_h2 2.0.43 |
| [CVE-2026-126170](entries/2026/120000/CVE-2026-126170) | Fortinet FortiManager / FortiAnalyzer | 3.1 9.8 (Fortinet) | FortiAnalyzer 8.0.0-8.0.2, 7.6.0-7.6.7; FortiAnalyzer Cloud 8.0.1-8.0.2, 7.6.0-7.6.7; FortiAnalyzer-BigData 7.6.0-7.6.2; FortiManager 8.0.0-8.0.2, 7.6.0-7.6.7; FortiManager Cloud 8.0.1-8.0.2, 7.6.0-7.6.7; FortiSASE-Sovereign 25, 25.3, 25.4, 26.2 | 8.0.3, 7.6.8, FortiAnalyzer-BigData 7.6.3 |
| [CVE-2026-124079](entries/2026/120000/CVE-2026-124079) | rConfig Core / Pro | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | rConfig Core >= 8.0.0, < 8.2.19; rConfig Pro < 8.4.1 | rConfig Core 8.2.19 (2026-10-27); rConfig Pro 8.4.1 |
| [CVE-2026-121653](entries/2026/120000/CVE-2026-121653) | Ivanti Endpoint Manager Core | 3.1 9.8 (Ivanti) | Ivanti EPM 2024 SU7 and prior | EPM 2024 SU8 |
| [CVE-2026-111585](entries/2026/110000/CVE-2026-111585) | TeamViewer clients | 3.1 8.8 (TeamViewer) | TeamViewer clients prior to 15.83 (15.82.6 tested) | 15.83 (bulletin TV-2026-1011) |
| [CVE-2026-83548](entries/2026/080000/CVE-2026-83548) | SonicWall SMA1000 | 3.1 10.0 (NVD) | SMA1000 6210 / 7210 / 8200v: 12.4.3-03453 and older, 12.5.0-02835 and older | 12.4.3-03526 and higher, 12.5.0-02952 and higher (platform-hotfix) |
| [CVE-2026-83549](entries/2026/080000/CVE-2026-83549) | SonicWall SMA1000 | 3.1 7.8 (NVD) | SMA1000 6210 / 7210 / 8200v: 12.4.3-03453 and older, 12.5.0-02835 and older | 12.4.3-03526 and higher, 12.5.0-02952 and higher (platform-hotfix) |
| [CVE-2026-123633](entries/2026/120000/CVE-2026-123633) | F5 NGINX HTTP/2 | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX Open Source 1.19.7-1.30.6 and 1.31.0-1.31.8 with HTTP/2 proxying | 1.30.7 / 1.31.9 |
| [CVE-2026-110486](entries/2026/110000/CVE-2026-110486) | Eclipse Mosquitto | 3.1 9.8 (NVD) | 2.1.0–2.1.2 (builtin WebSocket listener) | 2.1.3 |
| [CVE-2026-124040](entries/2026/120000/CVE-2026-124040) | CivetWeb HTTP/2 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | CivetWeb through 1.16, built with USE_HTTP2 and enable_http2 | No fixed release listed (PoC repo ships fix-http2.patch) |
| [CVE-2026-116448](entries/2026/110000/CVE-2026-116448) | Dell PowerStore SDNAS | 3.1 9.8 (GHSA) | Dell PowerStore OS <= 3.6.0.0 with SDNAS enabled (per PoC README; GHSA lists no version range) | PowerStore OS 4.0.0.1 (per PoC README) |
| [CVE-2026-123634](entries/2026/120000/CVE-2026-123634) | F5 NGINX resolver (SSI) | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX 0.6.18-1.31.8 (proxy with SSI subrequests) | 1.30.7 / 1.31.9 |
| [CVE-2026-121810](entries/2026/120000/CVE-2026-121810) | F5 NGINX HTTP/3 (QUIC) | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX 1.25.0-1.31.8 (HTTP/3) | 1.30.7 / 1.31.9 |
| [CVE-2026-113425](entries/2026/110000/CVE-2026-113425) | F5 NGINX mail proxy | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX 0.5.33-1.31.8 (mail proxy) | 1.30.7 / 1.31.9 |
| [CVE-2026-118899](entries/2026/110000/CVE-2026-118899) | F5 NGINX TLS 1.3 | 4.0 8.7 (F5); 3.1 7.5 (F5) | NGINX 1.13.0-1.31.8 (TLS 1.3, http block) | 1.30.7 / 1.31.9 |
| [CVE-2026-116442](entries/2026/110000/CVE-2026-116442) | Dell PowerStore NDMP | 3.1 8.1 (GHSA) | Dell PowerStore OS <= 3.6.0.0 with NDMP enabled (per PoC README; GHSA lists no version range) | PowerStore OS 4.0.0.1 (per PoC README) |
| [CVE-2026-114202](entries/2026/110000/CVE-2026-114202) | ASUS Control Center Express | 4.0 10.0 (NVD) | ASUS Control Center Express all firmware versions prior to patch (PoC tested through v1.7.27) | no fixed version published |
| [CVE-2026-131852](entries/2026/130000/CVE-2026-131852) | OwnTracks Recorder | 3.1 9.8 (GHSA) | OwnTracks Recorder before 1.0.5 | 1.0.5 |
| [CVE-2026-92182](entries/2026/090000/CVE-2026-92182) | pfSense CE | 3.0 8.8 (GHSA) | pfSense CE ≤ 2.8.1 | pfSense CE 2.8.2 |
| [CVE-2026-123640](entries/2026/120000/CVE-2026-123640) | F5 NGINX ssl_preread | 3.1 5.3 (GHSA) | nginx 1.15.2–1.31.8 (ssl_preread) | 1.30.7 / 1.31.9 |
| [CVE-2026-120993](entries/2026/120000/CVE-2026-120993) | F5 NGINX stream SSL | 3.1 5.3 (GHSA) | nginx 1.31.4–1.31.8 (stream SSL + PROXY v2) | 1.31.9 |
| [CVE-2026-125283](entries/2026/120000/CVE-2026-125283) | F5 NGINX alias/try_files | 3.1 5.3 (GHSA) | nginx 0.9.6–1.31.8 (alias + try_files) | 1.30.7 / 1.31.9 |
| [CVE-2026-120967](entries/2026/120000/CVE-2026-120967) | F5 NGINX stream SNI | 3.1 4.8 (GHSA) | nginx 1.25.5–1.31.8 (stream SNI mTLS) | 1.30.7 / 1.31.9 |
| [CVE-2026-129358](entries/2026/120000/CVE-2026-129358) | Magma NMS | 4.0 1.9 (VulDB) | Magma NMS up to 1.9.0 | none (unfixed upstream) |
| [CVE-2026-129351](entries/2026/120000/CVE-2026-129351) | TRENDnet TEW-657BRM | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | TEW-657BRM v1.0R firmware 1.00.1 | none (EOL, no vendor fix) |
| [CVE-2026-129353](entries/2026/120000/CVE-2026-129353) | D-Link DIR-600L | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | DIR-600L B1 firmware 2.17, 2.17b02 | none (EOL, no vendor fix) |
| [CVE-2026-129354](entries/2026/120000/CVE-2026-129354) | D-Link DIR-600L | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | DIR-600L B1 firmware 2.17b02 | none (EOL, no vendor fix) |
| [CVE-2026-110697](entries/2026/110000/CVE-2026-110697) | Quay | 3.1 9.9 (Red Hat) | Quay < 3.9.28; 3.10 < 3.10.28; 3.12 < 3.12.24; 3.14 < 3.14.10; 3.15 < 3.15.9; 3.16 < 3.16.7; 3.17 < 3.17.7; 3.18 < 3.18.3 | 3.9.28 / 3.10.28 / 3.12.24 / 3.14.10 / 3.15.9 / 3.16.7 / 3.17.7 / 3.18.3 |
| [CVE-2026-126147](entries/2026/120000/CVE-2026-126147) | FortiMail | 3.1 9.8 (Fortinet) | FortiMail 8.0.0–8.0.1, 7.6.0–7.6.6, 7.4.0–7.4.8, 7.2.0–7.2.9 | 8.0.2 / 7.6.7 / 7.4.9; migrate off 7.2 |
| [CVE-2026-126148](entries/2026/120000/CVE-2026-126148) | FortiMail | 3.1 9.8 (Fortinet) | FortiMail 8.0.0–8.0.1, 7.6.0–7.6.6 | 8.0.2 / 7.6.7 |
| [CVE-2026-129352](entries/2026/120000/CVE-2026-129352) | TRENDnet TEW-657BRM | 4.0 9.4 (VulDB); 3.1 9.1 (VulDB) | TEW-657BRM v1.0R firmware 1.00.1 | none (EOL, no vendor fix) |
| [CVE-2026-114550](entries/2026/110000/CVE-2026-114550) | libwebsockets | 3.0 8.1 (GHSA) | libwebsockets v4.2–v4.5.8 (MQTT client role) | 5.0.0 |
| [CVE-2026-129355](entries/2026/120000/CVE-2026-129355) | dufs | 4.0 6.9 (VulnDB); 3.1 6.5 (VulnDB) | dufs 0.1.0–0.46.0 | 0.47.0 |
| [CVE-2026-129359](entries/2026/120000/CVE-2026-129359) | Magma orc8r | 4.0 5.5 (VulnDB); 3.1 7.3 (VulnDB) | Magma <= 1.9.0 | no upstream fix (synthetic remediation in lab) |
| [CVE-2026-129360](entries/2026/120000/CVE-2026-129360) | Magma orc8r | 4.0 6.9 (VulnDB); 3.1 7.3 (VulnDB) | Magma <= 1.9.0 | no upstream fix (synthetic remediation in lab) |
| [CVE-2026-76466](entries/2026/070000/CVE-2026-76466) 🔥 | Cisco Expressway | 3.1 9.8 (Cisco) | Expressway-C / Expressway-E clustered, X15.5.3 and earlier (X14 and earlier too) | X15.5.20 |
| [CVE-2026-13249](entries/2026/010000/CVE-2026-13249) | Honeywell PD45 | 3.1 9.8 (Honeywell) | Honeywell PD45 firmware >= F10.19.010040 and < F10.22.030745 | F10.22.030745 |
| [CVE-2026-13768](entries/2026/010000/CVE-2026-13768) | Gardyn Home Kit / Studio | 4.0 9.5 (ICS-CERT); 3.1 10.0 (ICS-CERT) | Gardyn Home Kit and Studio devices (exposed iothubowner key) | Cloud-side fix deployed (2026-07); devices auto-update firmware when connected |
| [CVE-2026-116440](entries/2026/110000/CVE-2026-116440) | PowerStore SDNAS | 3.1 9.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-132622](entries/2026/130000/CVE-2026-132622) | GearUP Hyperev | 4.0 9.4 (VulDB); 3.1 9.1 (VulDB) | GearUP Hyperev up to 20261020 |  |
| [CVE-2026-133185](entries/2026/130000/CVE-2026-133185) | goproxy | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | elazarl/goproxy before 1.9.4 | 1.9.4 |
| [CVE-2026-116443](entries/2026/110000/CVE-2026-116443) | PowerStore SDNAS | 3.1 9.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-116446](entries/2026/110000/CVE-2026-116446) | PowerStore SDNAS | 3.1 9.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-116449](entries/2026/110000/CVE-2026-116449) | PowerStore SDNAS | 3.1 9.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-116441](entries/2026/110000/CVE-2026-116441) | PowerStore SDNAS | 3.1 9.6 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-111505](entries/2026/110000/CVE-2026-111505) | OpenManage Enterprise | 3.1 8.8 (Dell) | Dell OpenManage Enterprise versions prior to 4.8.0 | 4.8.0 (DSA-2026-467) |
| [CVE-2026-111506](entries/2026/110000/CVE-2026-111506) | PowerStore | 3.1 8.8 (Dell) | Dell PowerStoreT OS 5.1.x versions prior to 5.1.0.0-2798105 | 5.1.0.0-2798105 or later (DSA-2026-479) |
| [CVE-2026-111545](entries/2026/110000/CVE-2026-111545) | PowerStore | 3.1 8.8 (Dell) | Dell PowerStoreT OS 5.1.x versions prior to 5.1.0.0-2798105 | 5.1.0.0-2798105 or later (DSA-2026-479) |
| [CVE-2026-133323](entries/2026/130000/CVE-2026-133323) | MiCollab | 3.1 10.0 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | Patch for 10.3 (10.3.0.18) (MISA-2026-0012) |
| [CVE-2026-133303](entries/2026/130000/CVE-2026-133303) | MiCollab | 3.1 9.0 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | Patch for 10.3 (10.3.0.18) (MISA-2026-0012) |
| [CVE-2026-133310](entries/2026/130000/CVE-2026-133310) | Wing FTP Server | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Wing FTP Server before 8.2.8 | 8.2.8 |
| [CVE-2026-116447](entries/2026/110000/CVE-2026-116447) | PowerStore SDNAS | 3.1 8.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-116411](entries/2026/110000/CVE-2026-116411) | PowerStore | 3.1 8.8 (Dell) | Dell PowerStore SDNAS versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-76460](entries/2026/070000/CVE-2026-76460) | Identity Services Engine | 3.1 10.0 (Cisco) | Cisco ISE 3.1-3.5 and ISE-PIC 3.4-3.5 | 3.1 Patch 12 / 3.2 Patch 11 / 3.3 Patch 12 / 3.4 Patch 7 / 3.5 Patch 4 (2026-09-16) |
| [CVE-2026-84295](entries/2026/080000/CVE-2026-84295) | WS_FTP Server | 3.1 10.0 (Progress) | Progress WS_FTP Server before 2024.0.6 / 2025.0.3 | 2024.0.6 / 2025.0.3 |
| [CVE-2026-77537](entries/2026/070000/CVE-2026-77537) | UniFi Protect | 3.1 10.0 (UI) | UniFi Protect Application before 7.2.105 | 7.2.105 |
| [CVE-2026-95787](entries/2026/090000/CVE-2026-95787) | ArubaOS (AOS-10) | 3.1 10.0 (HPE) | ArubaOS AOS-10 10.8.1.1 and below, 10.7.2.6 and below, 10.4.1.13 and below | 10.8.1.2 / 10.7.2.7 / 10.4.1.14 and above (HPE SBNW05162) |
| [CVE-2026-111507](entries/2026/110000/CVE-2026-111507) | PowerStore | 3.1 8.1 (Dell) | Dell PowerStore versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-111547](entries/2026/110000/CVE-2026-111547) | PowerStore | 3.1 8.1 (Dell) | Dell PowerStore versions before 5.1.0.0-2798105 | 5.1.0.0-2798105 (DSA-2026-479) |
| [CVE-2026-116417](entries/2026/110000/CVE-2026-116417) | PowerScale InsightIQ | 3.1 8.1 (Dell) | Dell PowerScale InsightIQ 6.3.0-6.4.0 | 6.4.1 (DSA-2026-480) |
| [CVE-2026-15409](entries/2026/010000/CVE-2026-15409) | SMA1000 | 3.1 10.0 (SonicWall) | SonicWall SMA1000 12.4.3-03245/03387/03434, 12.5.0-02283/02624/02800 (platform-hotfix) and earlier | 12.4.3-03453 / 12.5.0-02835 and higher (SNWLID-2026-0008) |
| [CVE-2026-109469](entries/2026/100000/CVE-2026-109469) | Entra Device Registration | 3.1 10.0 (Microsoft) | Microsoft Entra Device Registration (hosted service) | Official fix available (Microsoft service-side remediation, MSRC 2026-11-05) |
| [CVE-2026-102255](entries/2026/100000/CVE-2026-102255) | SMA1000 | 3.1 10.0 (SonicWall) | SonicWall SMA1000 12.4.3-03526 and older, 12.5.0-02952 and older (platform-hotfix) | 12.4.3-03670 / 12.5.0-03082 and higher (SNWLID-2026-0017) |
| [CVE-2026-77550](entries/2026/070000/CVE-2026-77550) | UniFi OS Server | 3.1 10.0 (UI) | UniFi OS Server 5.1.21 and earlier; UniFi OS devices 5.1.26 and earlier; Express 4.0.16 and earlier | UniFi OS Server 5.1.37+; devices 5.1.31+; NAS 5.1.32+; Express 4.0.17+ (Bulletin 067) |
| [CVE-2026-77554](entries/2026/070000/CVE-2026-77554) | UniFi Talk Application | 3.1 10.0 (UI) | UniFi Talk Application 5.2.7 and earlier | 5.3.2 or later (Bulletin 067) |
| [CVE-2026-84236](entries/2026/080000/CVE-2026-84236) | Guardium Data Protection | 3.1 9.8 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-87977](entries/2026/080000/CVE-2026-87977) | Guardium Data Protection | 3.1 9.8 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-76536](entries/2026/070000/CVE-2026-76536) | Splunk Enterprise | 3.1 9.4 (Splunk) | Splunk Enterprise 10.4-10.4.4, 10.2-10.2.8, 10.0-10.0.11, 9.4-9.4.16 | 10.4.5 / 10.2.9 / 10.0.12 / 9.4.17 (SVD-2026-1103) |
| [CVE-2026-76535](entries/2026/070000/CVE-2026-76535) | Splunk Enterprise | 3.1 9.1 (Splunk) | Splunk Enterprise 10.6.0.5, 10.4-10.4.4, 10.2-10.2.8, 10.0-10.0.11, 9.4-9.4.16 | 10.6.1 / 10.4.5 / 10.2.9 / 10.0.12 / 9.4.17 (SVD-2026-1103) |
| [CVE-2026-82339](entries/2026/080000/CVE-2026-82339) | Guardium Data Protection | 3.1 9.1 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-76538](entries/2026/070000/CVE-2026-76538) | Splunk Enterprise | 3.1 8.8 (Splunk) | Splunk Enterprise 10.4-10.4.4, 10.2-10.2.8, 10.0-10.0.11, 9.4-9.4.15 | 10.4.5 / 10.2.9 / 10.0.12 / 9.4.16 (SVD-2026-1103) |
| [CVE-2026-76540](entries/2026/070000/CVE-2026-76540) | Splunk Enterprise | 3.1 8.8 (Splunk) | Splunk Enterprise 10.4-10.4.4, 10.2-10.2.8, 10.0-10.0.11, 9.4-9.4.16 | 10.4.5 / 10.2.9 / 10.0.12 / 9.4.17 (SVD-2026-1103) |
| [CVE-2026-84273](entries/2026/080000/CVE-2026-84273) | Guardium Data Protection | 3.1 8.1 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-85018](entries/2026/080000/CVE-2026-85018) | Guardium Data Protection | 3.1 8.1 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-82342](entries/2026/080000/CVE-2026-82342) | Guardium Data Protection | 3.1 8.1 (IBM) | IBM Guardium Data Protection 12.2 | 12.2.4 |
| [CVE-2026-76544](entries/2026/070000/CVE-2026-76544) | Splunk Enterprise | 3.1 8.1 (Splunk) | Splunk Enterprise 10.4-10.4.4, 10.2-10.2.8, 10.0-10.0.11, 9.4-9.4.15 | 10.4.5 / 10.2.9 / 10.0.12 / 9.4.16 (SVD-2026-1103) |
| [CVE-2026-132808](entries/2026/130000/CVE-2026-132808) | UniFi Access Application | 3.1 9.9 (Ubiquiti) | UniFi Access Application <4.3.24 | 4.3.24 |
| [CVE-2026-132804](entries/2026/130000/CVE-2026-132804) | UniFi Access Application | 3.1 9.9 (Ubiquiti) | UniFi Access Application <4.3.24 | 4.3.24 |
| [CVE-2026-132803](entries/2026/130000/CVE-2026-132803) | UniFi Access Application | 3.1 9.9 (Ubiquiti) | UniFi Access Application <4.3.24 | 4.3.24 |
| [CVE-2026-132802](entries/2026/130000/CVE-2026-132802) | UniFi Access Application | 3.1 9.9 (Ubiquiti) | UniFi Access Application <4.3.24 | 4.3.24 |
| [CVE-2026-132139](entries/2026/130000/CVE-2026-132139) | DrayTek Vigor2960 | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | Vigor2960 1.5.1.0-1.5.1.6 | 1.5.1.7 |
| [CVE-2026-121805](entries/2026/120000/CVE-2026-121805) | F5 BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP 21.1.0 / 17.5.x / 17.1.x with PEM::subscriber iRule | 21.1.0.4.0.19.3-ENG / 17.5.1.11.0.61.12-ENG / 17.1.3.7.0.21.4-ENG |
| [CVE-2026-120722](entries/2026/120000/CVE-2026-120722) | F5 BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP 21.1.0 / 17.5.x / 17.1.x with DNS::scrape iRule | 21.1.0.4.0.19.3-ENG / 17.5.1.11.0.61.12-ENG / 17.1.3.7.0.21.4-ENG |
| [CVE-2026-120292](entries/2026/120000/CVE-2026-120292) | F5 BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP 21.1.0 / 17.5.0-17.5.1 / 17.1.0-17.1.3 with MR::message route iRule | 21.1.0.4.0.19.3-ENG / 17.5.1.11.0.61.12-ENG / 17.1.3.7.0.21.4-ENG |
| [CVE-2026-120285](entries/2026/120000/CVE-2026-120285) | F5 BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP 21.1.0 / 17.5.0-17.5.1 / 17.1.0-17.1.3 with PSC::ip_address iRule | 21.1.0.4.0.19.3-ENG / 17.5.1.11.0.61.12-ENG / 17.1.3.7.0.21.4-ENG |
| [CVE-2026-116953](entries/2026/110000/CVE-2026-116953) | F5 BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP 21.1.0 / 17.5.0-17.5.1 / 17.1.0-17.1.3 with GENERICMESSAGE::route iRule | 21.1.0.4.0.19.3-ENG / 17.5.1.11.0.61.12-ENG / 17.1.3.7.0.21.4-ENG |
| [CVE-2026-131287](entries/2026/130000/CVE-2026-131287) | Splunk SOAR | 3.1 9.6 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-132142](entries/2026/130000/CVE-2026-132142) | DrayTek Vigor2960 | 4.0 9.4 (VulDB); 3.1 9.1 (VulDB) | Vigor2960 1.5.1.0-1.5.1.6 | 1.5.1.7 |
| [CVE-2026-132143](entries/2026/130000/CVE-2026-132143) | DrayTek Vigor2960 | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | Vigor2960 1.5.1.0-1.5.1.6 | 1.5.1.7 |
| [CVE-2026-132141](entries/2026/130000/CVE-2026-132141) | DrayTek Vigor2960 | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | Vigor2960 1.5.1.0-1.5.1.6 | 1.5.1.7 |
| [CVE-2026-131253](entries/2026/130000/CVE-2026-131253) | Splunk SOAR | 3.1 9.9 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-132807](entries/2026/130000/CVE-2026-132807) | UniFi Access Application | 3.1 9 (Ubiquiti) | UniFi Access Application <4.3.24 | 4.3.24 |
| [CVE-2026-123637](entries/2026/120000/CVE-2026-123637) | BIG-IP | 4.0 9.3 (F5); 3.1 9.8 (F5) | BIG-IP APM 21.1.0 / 17.5.0-17.5.1 / 17.1.0-17.1.3 | 工程熱修復 BIGIP-21.1.0.4.0.19.3-ENG3 / BIGIP-17.5.1.11.0.61.12-ENG3 / BIGIP-17.1.3.7.0.21.4-ENG3（F5 K000163937） |
| [CVE-2026-104099](entries/2026/100000/CVE-2026-104099) | Fabio | 3.1 9.1 (GHSA) | Fabio <1.7.3 | 1.7.3 |
| [CVE-2026-131202](entries/2026/130000/CVE-2026-131202) | Splunk Enterprise Security | 3.1 9.1 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131199](entries/2026/130000/CVE-2026-131199) | Splunk Enterprise Security | 3.1 8.8 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131236](entries/2026/130000/CVE-2026-131236) | Splunk Enterprise Security | 3.1 8.8 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131246](entries/2026/130000/CVE-2026-131246) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131252](entries/2026/130000/CVE-2026-131252) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131261](entries/2026/130000/CVE-2026-131261) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131263](entries/2026/130000/CVE-2026-131263) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131269](entries/2026/130000/CVE-2026-131269) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131270](entries/2026/130000/CVE-2026-131270) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131271](entries/2026/130000/CVE-2026-131271) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131295](entries/2026/130000/CVE-2026-131295) | Splunk SOAR | 3.1 8.8 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131258](entries/2026/130000/CVE-2026-131258) | Splunk SOAR | 3.1 8.7 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131260](entries/2026/130000/CVE-2026-131260) | Splunk SOAR | 3.1 8.7 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131203](entries/2026/130000/CVE-2026-131203) | Splunk Enterprise Security | 3.1 8.3 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131209](entries/2026/130000/CVE-2026-131209) | Splunk Enterprise Security | 3.1 8.3 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131215](entries/2026/130000/CVE-2026-131215) | Splunk Enterprise Security | 3.1 8.3 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131218](entries/2026/130000/CVE-2026-131218) | Splunk Enterprise Security | 3.1 8.3 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131293](entries/2026/130000/CVE-2026-131293) | Splunk SOAR | 3.1 8.3 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-104129](entries/2026/100000/CVE-2026-104129) | pREST | 3.1 8.1 (GHSA) | pREST <2.4.0 | 2.4.0 |
| [CVE-2026-123891](entries/2026/120000/CVE-2026-123891) | SDDC Manager | 3.1 8.1 (VMware) | SDDC Manager 9.1.x.x / 9.0.x.x / 5.x | 9.1.1.0200 / 9.0.2.0100 / 5.2.5 |
| [CVE-2026-131200](entries/2026/130000/CVE-2026-131200) | Splunk Enterprise Security | 3.1 8.1 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131210](entries/2026/130000/CVE-2026-131210) | Splunk Enterprise Security | 3.1 8.1 (Splunk) | Splunk Enterprise Security <8.7.0 | 8.7.0 |
| [CVE-2026-131282](entries/2026/130000/CVE-2026-131282) | Splunk SOAR | 3.1 8.1 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-131297](entries/2026/130000/CVE-2026-131297) | Splunk SOAR | 3.1 8.1 (Splunk) | Splunk SOAR <8.8.0 | 8.8.0 |
| [CVE-2026-133493](entries/2026/130000/CVE-2026-133493) | DIR-600L | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link DIR-600L 2.17b02 | No fixed firmware confirmed |
| [CVE-2026-20320](entries/2026/020000/CVE-2026-20320) 🔥 📄 | Cisco BroadWorks | 3.1 7.5 (Cisco) | BroadWorks earlier than RI.2026.07 | RI.2026.07 |
| [CVE-2026-111793](entries/2026/110000/CVE-2026-111793) 📄 | Openwave Webtop Media Transcoder | 3.1 4.3 (MITRE) | Webtop Media Transcoder < 1.1.22.0 | 1.1.22.0 |
| [CVE-2026-126262](entries/2026/120000/CVE-2026-126262) | FortiAnalyzer / FortiManager | 3.1 9.8 (Fortinet) | FortiAnalyzer 8.0.0-8.0.1 / 7.6.0-7.6.7 / 7.4.0-7.4.11 / 7.2.0-7.2.12; FortiManager (FA features) 8.0.0 / 7.6.0-7.6.7 / 7.4.0-7.4.11 / 7.2.0-7.2.12 | FortiAnalyzer 8.0.2 / FortiManager 8.0.1 / 7.6.8 / 7.4.12 / 7.2.13 |
| [CVE-2026-126261](entries/2026/120000/CVE-2026-126261) | FortiManager | 3.1 9.8 (Fortinet) | FortiManager 8.0.0 / 7.6.0-7.6.7 / 7.4.0-7.4.5 / 7.2.0-7.2.8 | 8.0.1 / 7.6.8 / 7.4.6 / 7.2.9 |
| [CVE-2026-126259](entries/2026/120000/CVE-2026-126259) | FortiOS | 3.1 9.8 (Fortinet) | FortiOS 8.0.0 / 7.6.0-7.6.7 / 7.4.0-7.4.12 / 7.2.0-7.2.13 / 7.0 all | 8.0.1 / 7.6.8 / 7.4.13 / 7.2.14 (7.0 migrate) |
| [CVE-2026-126254](entries/2026/120000/CVE-2026-126254) | FortiOS / FortiSASE | 3.1 9.6 (Fortinet) | FortiOS 8.0.0-8.0.1 / 7.6.0-7.6.7 / 7.4.0-7.4.12 / 7.2.0-7.2.13; FortiSASE 26.3.1, 26.2/26.1/25.x | 8.0.2 / 7.6.8 / 7.4.13 / 7.2.14; FortiSASE 26.3.2 (26.2 and earlier migrate) |
| [CVE-2026-126253](entries/2026/120000/CVE-2026-126253) | FortiOS / FortiSASE | 3.1 9.3 (Fortinet) | FortiOS 8.0.0-8.0.1 / 7.6.0-7.6.7 / 7.4.0-7.4.12 / 7.2.0-7.2.13 / 7.0.1-7.0.19; FortiSASE 26.3.1, 26.2/26.1/25.x | 8.0.2 / 7.6.8 / 7.4.13 / 7.2.14; FortiSASE 26.3.2 (26.2 and earlier, 7.0 migrate) |
| [CVE-2026-126229](entries/2026/120000/CVE-2026-126229) | FortiManager / FortiAnalyzer | 3.1 9.1 (Fortinet) | FortiManager / FortiAnalyzer 8.0.0-8.0.1 / 7.6.0-7.6.7 / 7.4.0-7.4.11 / 7.2.0-7.2.12 / 7.0 all | 8.0.2 / 7.6.8 / 7.4.12 / 7.2.13 (7.0 migrate) |
| [CVE-2026-126260](entries/2026/120000/CVE-2026-126260) | FortiAnalyzer / FortiManager | 3.1 9.0 (Fortinet); 3.1 9.8 (NVD (Fortinet PSIRT)) | FortiAnalyzer / FortiManager 8.0.0 / 7.6.0-7.6.7 / 7.4.0-7.4.11 (7.2 not affected) | 8.0.1 / 7.6.8 / 7.4.12 |
| [CVE-2026-133993](entries/2026/130000/CVE-2026-133993) | D-Link DIR-600L | 4.0 9.3 (NVD); 3.1 10.0 (NVD) | 2.17b02 |  |
| [CVE-2026-105016](entries/2026/100000/CVE-2026-105016) | Microsoft QUIC (msquic) | 3.1 9.8 (Microsoft) | Microsoft QUIC (msquic) before the October 13, 2026 fixes; any service built on a vulnerable msquic (HTTP/3 servers, QUIC services) | Microsoft October 13, 2026 updates — Windows 11 builds 10.0.26100.9711 / 10.0.26200.9711 / 10.0.26300.9711 (KB5127648); .NET 8.0.32 / 9.0.21 / 10.0.14 |
| [CVE-2026-133680](entries/2026/130000/CVE-2026-133680) | D-Link DCS-935L | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DCS-935L 1.10.01 | Unknown — no fixed firmware version identified in VulDB/NVD as of 2026-11-22 |
| [CVE-2026-129794](entries/2026/120000/CVE-2026-129794) | SOES (Simple Open EtherCAT Slave) | 3.1 8.8 (RT-Labs) | SOES up to and including 3.2.0 | 3.2.1 |
| [CVE-2026-129796](entries/2026/120000/CVE-2026-129796) | SOES (Simple Open EtherCAT Slave) | 3.1 8.8 (RT-Labs) | SOES up to and including 3.2.0 | 3.2.1 |
| [CVE-2026-133985](entries/2026/130000/CVE-2026-133985) | TEW-657BRM | 3.1 8.8 (VulDB); 4.0 7.4 (VulDB) | TEW-657BRM 1.00.1 |  |
| [CVE-2026-134352](entries/2026/130000/CVE-2026-134352) | Rclone | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Rclone from 1.51.0 before 1.76.0 | 1.76.0 |
| [CVE-2026-124010](entries/2026/120000/CVE-2026-124010) 📄 | XWEB EVO | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | XWEB EVO before 5.6.2 | 5.6.2 |
| [CVE-2026-124014](entries/2026/120000/CVE-2026-124014) 📄 | XWEB EVO | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | XWEB EVO 4.3.0 through 5.8.8 |  |
| [CVE-2026-102764](entries/2026/100000/CVE-2026-102764) | BeyondTrust Remote Support | 4.0 9.3 (NVD) | BeyondTrust Remote Support <= 26.2.3 (self-hosted); Privileged Remote Access shares the affected code | BT26-05-RS patch (supported builds 24.3.1-26.2.3); BeyondTrust-hosted SaaS auto-patched 2026-10-08/09 |
| [CVE-2026-103782](entries/2026/100000/CVE-2026-103782) | Dell Enterprise Sonic Distribution | 3.1 9.9 (Dell) | Dell Enterprise Sonic Distribution prior to 4.6.1 | 4.6.1 |
| [CVE-2026-135171](entries/2026/130000/CVE-2026-135171) | Wing FTP Server | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Wing FTP Server before 8.2.8 | 8.2.8 |
| [CVE-2026-115873](entries/2026/110000/CVE-2026-115873) | Cribl Stream | 4.0 8.7 (Cribl); 3.1 9.9 (Cribl) | Cribl Stream 4.20.4 and earlier | 4.21.0 |
| [CVE-2026-115899](entries/2026/110000/CVE-2026-115899) | Cribl Stream | 4.0 9.3 (Cribl); 3.1 9.8 (Cribl) | Cribl Stream 4.20.4 and earlier | 4.21.0 |
| [CVE-2026-115901](entries/2026/110000/CVE-2026-115901) | Cribl Stream | 4.0 8.5 (Cribl); 3.1 9.0 (Cribl) | Cribl Stream 4.20.4 and earlier | 4.21.0 |
| [CVE-2026-134882](entries/2026/130000/CVE-2026-134882) | TOTOLINK A7100RU | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | TOTOLINK A7100RU 7.4cu.2313_B20191024 |  |
| [CVE-2026-101218](entries/2026/100000/CVE-2026-101218) | Dell Enterprise Sonic Distribution | 3.1 8.2 (Dell) | Dell Enterprise Sonic Distribution before 4.6.1 | 4.6.1 |
| [CVE-2026-103783](entries/2026/100000/CVE-2026-103783) | Dell Enterprise Sonic Distribution | 3.1 8.2 (Dell) | Dell Enterprise Sonic Distribution before 4.6.1 | 4.6.1 |
| [CVE-2026-103788](entries/2026/100000/CVE-2026-103788) | Dell Enterprise Sonic Distribution | 3.1 9.6 (Dell) | Dell Enterprise Sonic Distribution before 4.6.1 | 4.6.1 |
| [CVE-2026-134624](entries/2026/130000/CVE-2026-134624) 🔥 📄 | N-able MailAssure (SpamExperts) | 4.0 9.3 (N-able) | N-able MailAssure (SpamExperts) before 20261121.1943 | 20261121.1943 |
| [CVE-2026-110631](entries/2026/110000/CVE-2026-110631) | Komodo Periphery | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Komodo through 2.3.3 (default install: no core_public_keys / passkeys configured) |  |
| [CVE-2026-114203](entries/2026/110000/CVE-2026-114203) 📄 | ASUS GPU Tweak III | 4.0 9.3 (ASUS) | ASUS GPU Tweak III V.1.6.9.4 to v2.2.1.1 (Mobile Module service installed) | v2.2.2.3 |
| [CVE-2026-70229](entries/2026/070000/CVE-2026-70229) | Active Directory Domain Services | 3.1 8.1 (Microsoft) | Windows Server with Active Directory Domain Services | 2026 年 10 月安全更新 |
| [CVE-2026-109480](entries/2026/100000/CVE-2026-109480) | Profile Data Roaming Service | 3.1 9.6 (Microsoft) | Profile Data Roaming Service |  |
| [CVE-2026-115900](entries/2026/110000/CVE-2026-115900) | Cribl Stream | 4.0 8.7 (Cribl); 3.1 8.8 (Cribl) | Cribl Stream 4.20.4 and earlier | 4.21.0 |
| [CVE-2026-118286](entries/2026/110000/CVE-2026-118286) | Azure Site Recovery | 3.1 9.1 (Microsoft) | Azure Site Recovery |  |
| [CVE-2026-62841](entries/2026/060000/CVE-2026-62841) | Azure Event Grid | 3.1 10.0 (Microsoft) | Azure Event Grid |  |
| [CVE-2026-69899](entries/2026/060000/CVE-2026-69899) | Azure DevTest Labs | 3.1 9.1 (Microsoft) | Azure DevTest Labs |  |
| [CVE-2026-76418](entries/2026/070000/CVE-2026-76418) 📄 | Cisco Secure Firewall ASA / FTD (Remote Access SSL VPN) | 3.1 8.6 (Cisco) | Cisco Secure Firewall ASA Software and Cisco Secure Firewall Threat Defense (FTD) Software with SSL remote access VPN enabled and secondary authentication configured on a tunnel group | ASA 9.16.4.104 / 9.18.4.96 / 9.20.4.50 / 9.22.3.200 / 9.23.1.48 / 9.24.1.27 / 9.24.10.1; FTD 7.0.11 / 7.2.13 / 7.4.9 / 7.6.7 / 7.7.14 / 10.0.3 / 10.1.1 |
| [CVE-2026-105304](entries/2026/100000/CVE-2026-105304) | Zoraxy | 4.0 7.7 (JPCERT); 3.0 8.6 (JPCERT) | Zoraxy <= v3.3.5-rc1 | v3.3.5-rc2 |
| [CVE-2026-121613](entries/2026/120000/CVE-2026-121613) | ifm Camera Products | 4.0 9.3 (CERT VDE); 3.1 9.8 (CERT VDE) | ifm 相機產品 O3D/O3X 系列（固件 1.20.6381 / 1.71.10735 / 1.90.107 / 1.90.119 / 2.0.10412 / 2.10.16，按型號） |  |
| [CVE-2026-80466](entries/2026/080000/CVE-2026-80466) | WAGO Web-Based Management | 4.0 8.7 (CERT VDE); 3.1 8.8 (CERT VDE) | WAGO CC100 / PFC100 G2 / PFC200 G2 / TP600 / Edge Controller / WP400（wago_os_linux < 4.10.0） | 4.10.0 |
| [CVE-2026-86312](entries/2026/080000/CVE-2026-86312) | Apache Solr | 3.1 8.8 (Apache) | Apache Solr 9.0.0 through before 9.11.0 (9.x) and before 10.1.0 (10.x) | 9.11.0 / 10.1.0 |
| [CVE-2026-134753](entries/2026/130000/CVE-2026-134753) | dsniff | 4.0 8.3 (VulnCheck) | dsniff (hackerschoice/dsniff fork), decode_sniffer.c decode_sniffer() |  |
| [CVE-2024-6387](entries/2024/000000/CVE-2024-6387) | OpenSSH | 3.1 8.1 (NVD) | OpenSSH 8.5p1–9.7p1 | 9.8p1 |
| [CVE-2026-86060](entries/2026/080000/CVE-2026-86060) 📄 | MikroTik RouterOS | 4.0 9.2 (CERT Polska); 3.1 9.8 (NVD) | RouterOS before 7.24.2 (Stable), before 7.23.4 (Long-term), before 6.49.21 (Long-term) | 7.24.2 (Stable); 7.23.4 (Long-term); 6.49.21 (Long-term) |
| [CVE-2026-88771](entries/2026/080000/CVE-2026-88771) 📄 | Citrix NetScaler ADC / Gateway | 4.0 9.5 (Citrix); 3.1 9.8 (NVD) | NetScaler ADC 14.1 before 14.1-73.37, 13.1 before 13.1-64.23, 14.1-FIPS before 14.1-73.37, 13.1-FIPS/NDcPP before 13.1.37.279; NetScaler Gateway 14.1 before 14.1-73.37, 13.1 before 13.1-64.23 | 14.1-73.37 and later; 13.1-64.23 and later; 14.1-73.37 FIPS and later; 13.1.37.279 FIPS/NDcPP and later |
| [CVE-2026-88772](entries/2026/080000/CVE-2026-88772) 📄 | Citrix NetScaler ADC / Gateway | 4.0 9.5 (Citrix); 3.1 8.1 (NVD) | NetScaler ADC 14.1 before 14.1-73.37, 13.1 before 13.1-64.23, 14.1-FIPS before 14.1-73.37, 13.1-FIPS/NDcPP before 13.1.37.279; NetScaler Gateway 14.1 before 14.1-73.37, 13.1 before 13.1-64.23; requires DTLS enabled (on by default for VPN virtual servers) | 14.1-73.37 and later; 13.1-64.23 and later; 14.1-73.37 FIPS and later; 13.1.37.279 FIPS/NDcPP and later |
| [CVE-2026-136411](entries/2026/130000/CVE-2026-136411) | BusyBox | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | BusyBox through 1.38.0, tftpd started without a DIR argument (no chroot, no chdir) | Upstream commit b67f7b7d14ac98ca84491718d364b955d21a9cd5 (tftpd: strip leading slashes from the requested file name) |
| [CVE-2026-19586](entries/2026/010000/CVE-2026-19586) 📄 | TP-Link Omada Gateways | 4.0 9.3 (CNA); 3.1 9.8 (NVD) | Omada gateways with the SSL VPN (OpenVPN) server enabled; shared checkpsw.sh authentication code across the Omada gateway range | Fixed firmware per model (TP-Link FAQ 5256; 19 models, e.g. ER605 V2 2.4.4 Build 20260630 Rel.14398, ER7406 V1 1.3.4 Build 20260625 Rel.43136) |
| [CVE-2026-24061](entries/2026/020000/CVE-2026-24061) 🔥 📄 | GNU InetUtils telnetd | 3.1 9.8 (MITRE) | GNU InetUtils telnetd through 2.7 | Upstream fix commit ccba9f748aa8d50a38d7748e2e60362edd6a32cc |
| [CVE-2026-84869](entries/2026/080000/CVE-2026-84869) 🔥 📄 | ScreenConnect | 3.1 9.9 (ConnectWise) | ScreenConnect client before 26.6.5 (Client Support and Access sessions, cloud and on-premise; servers not impacted) | 26.6.5 |
| [CVE-2026-136126](entries/2026/130000/CVE-2026-136126) 📄 | c-icap-server | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | c-icap-server through 0.5.15 and 0.6.5 | unknown |
| [CVE-2026-136404](entries/2026/130000/CVE-2026-136404) 📄 | n2n | 4.0 9.3 (VulnCheck); 3.1 9.8 (GHSA) | n2n 3.0 through 3.1.1 | No fixed release yet |
| [CVE-2026-136547](entries/2026/130000/CVE-2026-136547) 📄 | RX3 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Tenda RX3 firmware V16.03.13.11_multi | unknown |
| [CVE-2026-111214](entries/2026/110000/CVE-2026-111214) | pfSense | 4.0 8.6 (VulnCheck); 3.1 7.2 (VulnCheck) | pfSense CE 2.7.0 through 2.9.0; pfSense Plus through 26.07 | 2.9.1 / 26.07.1 |
| [CVE-2026-103406](entries/2026/100000/CVE-2026-103406) 📄 | Session Smart Conductor | 3.1 9.8 (Juniper) | Session Smart Conductor 與 Session Smart Router 7.0.5 / 7.1.7 / 7.2.3 之前的所有版本 | 7.0.5 / 7.1.7 / 7.2.3 |
| [CVE-2026-134287](entries/2026/130000/CVE-2026-134287) 📄 | OpenRemote | 4.0 9.2 (VulnCheck); 3.1 7.7 (VulnCheck) | OpenRemote core before 1.34.0 | 1.34.0 |
| [CVE-2026-135300](entries/2026/130000/CVE-2026-135300) 📄 | Pomerium | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | Pomerium 0.30.0 to before 0.34.0 | 0.34.0 |
| [CVE-2026-18963](entries/2026/010000/CVE-2026-18963) 📄 | Keycloak | 3.1 9.1 (Red Hat) | Red Hat build of Keycloak 26.4, 26.6; Red Hat Single Sign-On 7.6 | 26.4.15, 26.6.6 (RHSA-2026:56520, RHSA-2026:56523) |
| [CVE-2026-34197](entries/2026/030000/CVE-2026-34197) | Apache ActiveMQ | 3.1 8.8 (Apache) | Apache ActiveMQ Broker / ActiveMQ before 5.19.4; 6.0.0 before 6.2.3 | 5.19.4 or 6.2.3 |
| [CVE-2026-42945](entries/2026/040000/CVE-2026-42945) 📄 | NGINX | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX Open Source 0.6.27 through 1.30.0; NGINX Plus R32 through R36 | NGINX Open Source 1.31.0 / 1.30.1; NGINX Plus R36 P4 / R32 P6 |
| [CVE-2023-25914](entries/2023/020000/CVE-2023-25914) 📄 | AK-SM 800A | 3.1 8.8 (DIVD) | AK-SM 800A firmware 3.3 及之前版本（NVD CPE） | Danfoss 建議安裝 3.3 補丁（DIVD-2023-00025） |
| [CVE-2023-25915](entries/2023/020000/CVE-2023-25915) 📄 | AK-SM 800A | 3.1 9.9 (DIVD); 3.1 8.8 (NVD) | AK-SM 800A firmware 3.3 及之前版本（NVD CPE） | Danfoss 建議安裝 3.3 補丁（DIVD-2023-00025） |
| [CVE-2025-41450](entries/2025/040000/CVE-2025-41450) 📄 | AK-SM 8xxA Series | 3.1 8.2 (Danfoss); 3.1 7.5 (NVD) | AK-SM 8xxA Series 4.2 之前版本 | 4.2 |
| [CVE-2026-133275](entries/2026/130000/CVE-2026-133275) 📄 | MiCollab | 3.1 5.3 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | Patch for 10.3 (10.3.0.18) (MISA-2026-0012) |
| [CVE-2026-133311](entries/2026/130000/CVE-2026-133311) 📄 | MiCollab | 3.1 5.9 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | Patch for 10.3 (10.3.0.18) (MISA-2026-0012) |
| [CVE-2026-133324](entries/2026/130000/CVE-2026-133324) 📄 | MiCollab | 3.1 5.3 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | Patch for 10.3 (10.3.0.18) (MISA-2026-0012) |
| [CVE-2026-42588](entries/2026/040000/CVE-2026-42588) 📄 | ActiveMQ | 3.1 8.1 (Apache) | ActiveMQ 5.19.7 之前版本；6.0.0–6.2.6 之前版本 | 5.19.7 / 6.2.6 |
| [CVE-2026-136821](entries/2026/130000/CVE-2026-136821) 📄 | R32 | 4.0 8.6 (VulDB); 3.1 9.9 (VulDB) | D-Link R32 A1 firmware 1.10B02 | unknown |
| [CVE-2026-136822](entries/2026/130000/CVE-2026-136822) 📄 | R32 | 4.0 8.6 (VulDB); 3.1 9.9 (VulDB) | D-Link R32 A1 firmware 1.10B02 | unknown |
| [CVE-2026-136823](entries/2026/130000/CVE-2026-136823) 📄 | R32 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link R32 A1 firmware 1.10B02 | unknown |
| [CVE-2026-137043](entries/2026/130000/CVE-2026-137043) 📄 | TOTOLINK N350RT | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TOTOLINK N350RT 9.3.5u.6468_B20250827 / 9.3.5u.6466_B20250825 | No fixed release yet |
| [CVE-2026-135150](entries/2026/130000/CVE-2026-135150) 📄 | Eclipse Ditto | 4.0 9.1 (Eclipse) | Eclipse Ditto 1.1.0–3.9.9（nginx 反向代理配置：Helm chart、Docker Compose、Kubernetes、OpenShift）；Helm chart ≤ 4.9.0 | Not patched yet (fix in preparation for 3.9.10 / 3.8.16) |
| [CVE-2026-135788](entries/2026/130000/CVE-2026-135788) 📄 | D-Link DIR-X1860 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | DIR-X1860 韌體 4.5.2 (/usr/sbin/anweb) | No fixed release yet |
| [CVE-2026-135789](entries/2026/130000/CVE-2026-135789) 📄 | D-Link R95 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | R95 韌體 101B06（GetBluetoothAdapterSettings / GetBluetoothBloodPressure / GetBluetoothDeviceList / GetBluetoothScanDeviceList / SetBluetooth*） | No fixed release yet |
| [CVE-2026-136548](entries/2026/130000/CVE-2026-136548) 📄 | Tenda RX3 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | RX3 韌體 16.03.13.11 (/bin/auto_discover) | No fixed release yet |
| [CVE-2026-136549](entries/2026/130000/CVE-2026-136549) 📄 | Tenda RX3 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | RX3 韌體 16.03.13.11_multi (/goform/SetRemoteWebCfg) | No fixed release yet |
| [CVE-2026-136550](entries/2026/130000/CVE-2026-136550) 📄 | Tenda RX3 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | RX3 韌體 16.03.13.11_multi (/goform/AdvSetMacMtuWan) | No fixed release yet |
| [CVE-2026-136552](entries/2026/130000/CVE-2026-136552) 📄 | Tenda RX3 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | RX3 韌體 16.03.13.11_multi (/goform/setIPv6Status) | No fixed release yet |
| [CVE-2026-136553](entries/2026/130000/CVE-2026-136553) 📄 | Tenda RX3 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | RX3 韌體 16.03.13.11_multi (/goform/fast_setting_wifi_set) | No fixed release yet |
| [CVE-2026-0322](entries/2026/000000/CVE-2026-0322) 📄 | Palo Alto Networks PAN-OS | 4.0 8.6 (Palo Alto Networks); 3.1 7.2 (NVD) | PAN-OS 12.2 < 12.2.4、12.1 < 12.1.4-h12 / 12.1.7-h8 / 12.1.10-h2、11.2 < 11.2.4-h22 / 11.2.7-h21 / 11.2.10-h15 / 11.2.13-h3 / 11.2.16、11.1 < 11.1.4-h37 / 11.1.6-h39 / 11.1.7-h11 / 11.1.10-h35 / 11.1.13-h15 / 11.1.16-h3、10.2 < 10.2.7-h38 / 10.2.10-h41 / 10.2.13-h26 / 10.2.16-h11 / 10.2.18-h12（PA-Series、VM-Series 防火牆與 Panorama） | 12.2.4 / 12.1.10-h2 / 11.2.16 / 11.1.16-h3 / 10.2.18-h12（各分支最新修復版；另有中期 hotfix，見廠商通告） |
| [CVE-2026-105133](entries/2026/100000/CVE-2026-105133) 📄 | AhsayCBS | 4.0 6.9 (VulDB); 3.1 7.3 (VulDB) | AhsayCBS up to 9.15.2.69 / 10.3.4.44 | 9.15.2.70 / 10.3.4.45 |
| [CVE-2026-105134](entries/2026/100000/CVE-2026-105134) 📄 | AhsayCBS | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | AhsayCBS up to 9.15.2.69 / 10.3.4.44 | 9.15.2.70 / 10.3.4.45 |
| [CVE-2026-106931](entries/2026/100000/CVE-2026-106931) 📄 | EG Secure Solutions SiteGuard Server Edition | 4.0 8.5 (JPCERT/CC); 3.0 7.8 (JPCERT/CC) | SiteGuard Server Edition Ver2.20 及以上、Ver8.00 Update 5 之前（Apache httpd、Nginx、IIS）；FreeBSD 版 Ver7.00 Update 6 之前；IIS Ver3.10 至 Ver4.00 Update 4 不受影響；需啟用統計功能（預設啟用） | Ver8.00 Update 5；FreeBSD 版 Ver7.00 Update 6 |
| [CVE-2026-114625](entries/2026/110000/CVE-2026-114625) 📄 | Arista VeloCloud Orchestrator | 3.1 9.9 (Arista); 4.0 9.4 (Arista) | VeloCloud Orchestrator (VCO) on-prem 5.2.x < 5.2.3.18、6.1.x < 6.1.3.10、6.4.x < 6.4.2.12 | 5.2.3.18 / 6.1.3.10 / 6.4.2.12 |
| [CVE-2026-76519](entries/2026/070000/CVE-2026-76519) 📄 | Cisco Secure Email Gateway | 3.1 9.8 (Cisco) | Cisco Secure Email Gateway（AsyncOS 15.5 < 15.5.5-014、16.0 全版本、16.5 < 16.5.0-780），需同時滿足：AMP File Reputation 已啟用並指派至郵件政策，且 Content Scanner Tools < 25.3.0.5525 | AsyncOS 15.5.5-014 / 16.5.0-780，或 Content Scanner Tools ≥ 25.3.0.5525 |
| [CVE-2026-88779](entries/2026/080000/CVE-2026-88779) 📄 | Citrix NetScaler ADC / Gateway | 4.0 8.7 (Citrix); 3.1 7.5 (NVD) | NetScaler ADC < 14.1-73.41、< 13.1-64.28、FIPS < 14.1-73.41、< 13.1-37.282；NetScaler Gateway < 14.1-73.41、< 13.1-64.28 | ADC 14.1-73.41 / 13.1-64.28；Gateway 14.1-73.41 / 13.1-64.28 |
| [CVE-2026-135790](entries/2026/130000/CVE-2026-135790) 📄 | Panabit Smart Application Gateway TANGr7p10 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TANGr7p10（/cgi-bin/dashboard/ajax_chart_dump，參數 isntmeye） | No fixed release yet |
| [CVE-2026-135791](entries/2026/130000/CVE-2026-135791) 📄 | Panabit Smart Application Gateway TANGr7p10 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TANGr7p10（/cgi-bin/flowcontrol/ajax_data_pie，函數 edit_data_pie，參數 Name） | No fixed release yet |
| [CVE-2026-135792](entries/2026/130000/CVE-2026-135792) 📄 | Panabit Smart Application Gateway TANGr7p10 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TANGr7p10（user.cgi，函數 send_email_authcode，參數 Username） | No fixed release yet |
| [CVE-2026-135793](entries/2026/130000/CVE-2026-135793) 📄 | Panabit Smart Application Gateway TANGr7p10 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TANGr7p10（/admin/cgi-bin/sac/ajax_sac_ap，函數 import_upgrde/upload_modkey，參數 file/filename） | No fixed release yet |
| [CVE-2026-135794](entries/2026/130000/CVE-2026-135794) 📄 | Panabit Smart Application Gateway TANGr7p10 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TANGr7p10（admin/cgi-bin/sac/ajax_sac_crontab，函數 add_crontab，參數 cmd） | No fixed release yet |
| [CVE-2026-135796](entries/2026/130000/CVE-2026-135796) 📄 | Volans NGFW Next-Generation Firewall r5.1 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | r5.1（modules/assets/port_serve_scan.mds，函數 exec/system，參數 task_name/where/path） | No fixed release yet |
| [CVE-2026-135797](entries/2026/130000/CVE-2026-135797) 📄 | Volans NGFW Next-Generation Firewall r5.1 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | r5.1（sslvpn/sslvpn_client.php，函數 exec，參數 img） | No fixed release yet |
| [CVE-2015-3306](entries/2015/000000/CVE-2015-3306) 📄 | ProFTPD | 3.1 10.0 (CISA-ADP) | ProFTPD 1.3.5（mod_copy 模組啟用時） | 1.3.5a / 1.3.6rc1 |
| [CVE-2015-5477](entries/2015/000000/CVE-2015-5477) 📄 | ISC BIND | 3.1 7.5 (CISA-ADP) | ISC BIND 9.x < 9.9.7-P2、9.10.x < 9.10.2-P3 | 9.9.7-P2 / 9.10.2-P3 |
| [CVE-2025-61624](entries/2025/060000/CVE-2025-61624) 📄 | Fortinet FortiOS / FortiPAM / FortiProxy | 3.1 6.0 (Fortinet); 3.1 6.5 (NVD) | FortiOS 7.6.0–7.6.4、7.4.0–7.4.9、7.2 / 7.0 / 6.4 全部版本；FortiPAM 1.7.0、1.6–1.0 全部版本；FortiProxy 7.6.0–7.6.4、7.4.0–7.4.11、7.2 / 7.0 全部版本；FortiSwitchManager 7.2.0–7.2.7、7.0.0–7.0.6 | FortiOS 7.6.5 / 7.4.10；FortiPAM 1.7.1；FortiProxy 7.6.5 / 7.4.12；FortiSwitchManager 7.2.8 / 7.0.7；其餘分支需遷移至修復版本 |
| [CVE-2026-104286](entries/2026/100000/CVE-2026-104286) 📄 | Fortinet FortiMail | 3.1 9.8 (Fortinet) | FortiMail 8.0.0–8.0.1、7.6.0–7.6.6、7.4.0–7.4.8、7.2.0–7.2.9、7.0 全部版本 | 8.0.2 / 7.6.7 / 7.4.9 / 7.2.10（通告發布時尚未發布）；7.0 需遷移至修復版本 |
| [CVE-2026-96652](entries/2026/090000/CVE-2026-96652) 📄 | Plex Media Server | 4.0 5.3 (CISA); 3.1 4.3 (CISA) | Plex Media Server 1.43.3.10861 之前 | 1.43.3.10861 |
| [CVE-2026-96654](entries/2026/090000/CVE-2026-96654) 📄 | Plex Media Server | 4.0 6.9 (CISA); 3.1 6.5 (CISA) | Plex Media Server 1.43.3.10861 之前 | 1.43.3.10861 |
| [CVE-2026-96655](entries/2026/090000/CVE-2026-96655) 📄 | Plex Media Server | 4.0 5.3 (CISA); 3.1 4.3 (CISA) | Plex Media Server 1.43.3.10861 之前 | 1.43.3.10861 |
| [CVE-2026-96656](entries/2026/090000/CVE-2026-96656) 📄 | Plex Media Server | 4.0 8.6 (CISA); 3.1 7.2 (CISA) | Plex Media Server 1.43.3.10861 之前（管理員權限） | 1.43.3.10861 |
| [CVE-2026-16232](entries/2026/010000/CVE-2026-16232) 🔥 📄 | Check Point SmartConsole | 3.1 9.1 (GHSA) | Security Management / MDS：R77.30、R80–R80.30、R81–R82.10 | Jumbo Hotfix：R82.10 Take 36+ / R82 Take 118+ / R81.20 Take 158+ |
| [CVE-2026-115576](entries/2026/110000/CVE-2026-115576) 📄 | NetBird | 3.1 8.8 (GHSA) | NetBird 0.5.0 through 0.75.1 | 0.76.0 |
| [CVE-2026-123685](entries/2026/120000/CVE-2026-123685) 📄 | StellarProtect Linux / Stellar Agent (Linux) | 4.0 8.7 (TXOne); 3.1 8.8 (TXOne) | StellarProtect Linux 1.0 and earlier; Stellar Agent (Linux) before 1.2.54 | Stellar Agent (Linux) 1.2.54 |
| [CVE-2026-123689](entries/2026/120000/CVE-2026-123689) 📄 | StellarOne | 4.0 8.6 (TXOne); 3.1 8.1 (TXOne) | StellarOne before 5.0.3232 | 5.0.3232 |
| [CVE-2026-133971](entries/2026/130000/CVE-2026-133971) 📄 | HPE Networking Management Software (AirWave) | 3.1 9.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 and above |
| [CVE-2026-133972](entries/2026/130000/CVE-2026-133972) 📄 | HPE Networking Management Software (AirWave) | 3.1 9.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 and above |
| [CVE-2026-66784](entries/2026/060000/CVE-2026-66784) 📄 | Submariner | 3.1 8.7 (Red Hat) | Submariner (default Pre-Shared Key mode) | unknown |
| [CVE-2026-137077](entries/2026/130000/CVE-2026-137077) 📄 | FreeRDP | 4.0 8.3 (VulnCheck); 3.1 8.2 (GHSA) | FreeRDP <= 3.32.2 | 3.33.0 |
| [CVE-2026-137704](entries/2026/130000/CVE-2026-137704) | DWM-222W | 4.0 8.6 (TWCERT); 3.1 8.8 (TWCERT) | DWM-222W（hardware revision B1）firmware v1.02.00 及更早版本 | v1.02.04 |
| [CVE-2026-137481](entries/2026/130000/CVE-2026-137481) 📄 | Traefik | 4.0 7.8 (VulnCheck); 3.1 9.3 (VulnCheck) | Traefik < 2.11.62；3.x < 3.7.18；3.8.0-rc.1（3.0–3.6 已 EOL，不修補） | 2.11.62；3.7.18；3.8.0-rc.2 |
| [CVE-2026-137721](entries/2026/130000/CVE-2026-137721) 📄 | OpenScape 4000 and OpenScape 4000 Manager | 3.1 10.0 (Mitel) | OpenScape 4000 V11 R0.22–V11 R2.11，V10 R1.68 及更早版本；OpenScape 4000 Manager V11 R0.22–V11 R2.11，V10 R1.34–V10 R1.68 | V11 R2.14 或更新版本；V11 R1.26 有 PLT HF5；V10 R0.28–V11 R0.22（OpenScape 4000）／V10 R1.34–V11 R0.22（Manager）有修補程式 |
| [CVE-2026-137723](entries/2026/130000/CVE-2026-137723) 📄 | OpenScape 4000 and OpenScape 4000 Manager | 3.1 9.6 (Mitel) | OpenScape 4000 V11 R0.22–V11 R2.11，V10 R1.68 及更早版本；OpenScape 4000 Manager V11 R0.22–V11 R2.11，V10 R1.34–V10 R1.68 | V11 R2.14 或更新版本；V11 R1.26 有 PLT HF5；V10 R0.28–V11 R0.22（OpenScape 4000）／V10 R1.34–V11 R0.22（Manager）有修補程式 |
| [CVE-2026-137724](entries/2026/130000/CVE-2026-137724) 📄 | OpenScape 4000 and OpenScape 4000 Manager | 3.1 10.0 (Mitel) | OpenScape 4000 V11 R0.22–V11 R2.11，V10 R1.68 及更早版本；OpenScape 4000 Manager V11 R0.22–V11 R2.11，V10 R1.34–V10 R1.68 | V11 R2.14 或更新版本；V11 R1.26 有 PLT HF5；V10 R0.28–V11 R0.22（OpenScape 4000）／V10 R1.34–V11 R0.22（Manager）有修補程式 |
| [CVE-2026-137738](entries/2026/130000/CVE-2026-137738) 📄 | RealVNC Server | 3.1 9.8 (GHSA) | RealVNC Server 6.4.0–7.19.0；RealVNC Viewer 8.4.0–8.6.1；RealVNC Classic Viewer 6.4.0–7.18.2；RealVNC Connect App 8.6.1 及更早版本；RealVNC On-Demand Assist 3.4.1 及更早版本；RealVNC Viewer iOS 3.7.0–4.9.5；RealVNC Viewer Android 3.5.0–4.9.5；RealVNC Server iOS 2.8.1 及更早版本；RealVNC Server Android 2.8.3 及更早版本 | RealVNC Server 7.19.1；RealVNC Viewer 8.6.2；RealVNC Classic Viewer 7.18.3；RealVNC Connect App 8.6.2；RealVNC On-Demand Assist 3.5.0；RealVNC Viewer iOS 4.9.6；RealVNC Viewer Android 4.9.6；RealVNC Server iOS 2.8.2；RealVNC Server Android 2.8.4 |
| [CVE-2026-63341](entries/2026/060000/CVE-2026-63341) 📄 | aedes | 3.1 7.5 (GHSA) | aedes <= 1.1.0 | 1.1.1 |
| [CVE-2026-80453](entries/2026/080000/CVE-2026-80453) 📄 | Dell Secure Connect Gateway - Virtual Edition | 3.1 8.4 (Dell) | Dell Secure Connect Gateway - Virtual Edition < 5.36.00.16 | 5.36.00.16 |
| [CVE-2026-80472](entries/2026/080000/CVE-2026-80472) 📄 | Dell Secure Connect Gateway - Virtual Edition | 3.1 8.1 (Dell) | Dell Secure Connect Gateway - Virtual Edition < 5.36.00.16 | 5.36.00.16 |
| [CVE-2026-80477](entries/2026/080000/CVE-2026-80477) 📄 | Dell Secure Connect Gateway - Virtual Edition | 3.1 8.4 (Dell) | Dell Secure Connect Gateway - Virtual Edition < 5.36.00.16 | 5.36.00.16 |
| [CVE-2026-80485](entries/2026/080000/CVE-2026-80485) 📄 | Secure Connect Gateway - Virtual Edition | 3.1 8.4 (Dell) | Secure Connect Gateway - Virtual Edition < 5.36.00.16 | 5.36.00.16 |
| [CVE-2026-123761](entries/2026/120000/CVE-2026-123761) 📄 | PowerDNS Authoritative Server | 3.1 8.2 (Open-Xchange) | PowerDNS Authoritative Server 5.x ≤ 5.0.8 / 5.1.5 | 5.0.9 / 5.1.6 |
| [CVE-2026-80507](entries/2026/080000/CVE-2026-80507) 📄 | Dell Secure Connect Gateway - Virtual Edition | 3.1 8.4 (Dell) | Dell Secure Connect Gateway - Virtual Edition < 5.36.00.16 | 5.36.00.16 |
| [CVE-2026-138003](entries/2026/130000/CVE-2026-138003) 📄 | TEW-751DR / TEW-733GR | 4.0 9.0 (VulDB); 3.1 9.0 (VulDB) | TEW-751DR / TEW-733GR 1.03B01 |  |
| [CVE-2026-138004](entries/2026/130000/CVE-2026-138004) 📄 | TEW-751DR / TEW-733GR | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | TEW-751DR / TEW-733GR 1.03B01 |  |
| [CVE-2026-101158](entries/2026/100000/CVE-2026-101158) 📄 | CloudVision Portal (CVP) / CloudVision CUE | 4.0 9.3 (Arista); 3.1 8.4 (Arista) | CloudVision Portal on-premises 2026.2.0、2026.1.x ≤2026.1.2、2025.3.x ≤2025.3.3 及更早版本；同批 CV-CUE on-prem 亦受影響 | 2026.3.0、2026.2.1、2026.1.3、2025.3.4 各列車修復版 |
| [CVE-2026-101763](entries/2026/100000/CVE-2026-101763) 📄 | Communications BRM - Elastic Charging Engine | 3.1 9.8 (Oracle) | Oracle Communications BRM - Elastic Charging Engine 15.0.0.0.0、15.0.1.0.0、15.1.0.0.0、15.2.0.0.0 | October 2026 Critical Patch Update |
| [CVE-2026-101765](entries/2026/100000/CVE-2026-101765) 📄 | Communications Billing and Revenue Management | 3.1 9.1 (Oracle) | Oracle Communications Billing and Revenue Management 15.0.0.0.0、15.0.1.0.0、15.1.0.0.0、15.2.0.0.0 | October 2026 Critical Patch Update |
| [CVE-2026-101950](entries/2026/100000/CVE-2026-101950) 📄 | Junos OS (SRX Series) | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS SRX Series：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本 |
| [CVE-2026-101980](entries/2026/100000/CVE-2026-101980) 📄 | Junos OS | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本 |
| [CVE-2026-101981](entries/2026/100000/CVE-2026-101981) 📄 | Junos OS / Junos OS Evolved | 3.1 8.8 (Juniper); 4.0 8.7 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-101982](entries/2026/100000/CVE-2026-101982) 📄 | Junos OS / Junos OS Evolved | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-101990](entries/2026/100000/CVE-2026-101990) 📄 | Junos OS / Junos OS Evolved | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-102049](entries/2026/100000/CVE-2026-102049) 📄 | Junos OS / Junos OS Evolved | 3.1 8.8 (Juniper); 4.0 8.7 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-102162](entries/2026/100000/CVE-2026-102162) 📄 | Arista Wi-Fi Access Points | 3.1 8.8 (Arista); 4.0 9.4 (Arista) | Wi-Fi 存取點：22.0.1F-32 及以下（22.x）、21.3.0M-13 及以下（21.x）及所有更早版本 | 22.1.1F-61 及後續（22.x）、21.4.0M-12 及後續（21.x） |
| [CVE-2026-102175](entries/2026/100000/CVE-2026-102175) 📄 | Junos OS / Junos OS Evolved | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-102178](entries/2026/100000/CVE-2026-102178) 📄 | Junos OS / Junos OS Evolved | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS / Junos OS Evolved：23.2 之前全部版本、23.4R2-S8.13 之前、24.2R2-S5.5 之前、24.4R2-S5 之前、25.2R2-S2 之前、25.4R1-S3 之前、26.2R1-S2 之前 | 23.2R2-S7.7、23.4R2-S8.13、24.2R2-S5.5、24.4R2-S5、25.2R2-S2、25.4R1-S3、25.4R2、26.2R1-S2、26.2R2、26.4R1 及後續版本；Junos OS Evolved：對應 -EVO 版本 |
| [CVE-2026-138005](entries/2026/130000/CVE-2026-138005) 📄 | TRENDnet TEW-751DR / TEW-752DRU | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TEW-751DR 1.03B01、TEW-752DRU 1.03B01 |  |
| [CVE-2026-102182](entries/2026/100000/CVE-2026-102182) 📄 | Junos OS (MX Series) | 3.1 9.8 (Juniper); 4.0 9.3 (Juniper) | Junos OS MX Series：21.2 之前全部版本、21.4R3-S12 之前、22.2R3-S8 之前、22.3R3-S5 之前、22.4R3-S9 之前（需啟用 IKE 與 RSA 簽章 IKE 政策） | 21.2R3-S11、21.4R3-S12、22.2R3-S8、22.3R3-S5、22.4R3-S9 及後續版本 |
| [CVE-2026-104611](entries/2026/100000/CVE-2026-104611) 📄 | Tenda AC9 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | Tenda AC9 15.03.02.13 | 未公佈修復版本 |
| [CVE-2026-105105](entries/2026/100000/CVE-2026-105105) 📄 | AIT-Core | 3.1 9.8 (TuranSec) | AIT-Core ≤3.1.1（ZeroMQ XSUB/XPUB 綁 0.0.0.0 無認證） | 3.1.2（GitHub releases 核實，2026-09-15） |
| [CVE-2026-109445](entries/2026/100000/CVE-2026-109445) 📄 | PLANET GS-5220-8P2T2S | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | PLANET GS-5220-8P2T2S（hardware v3.0），firmware < 3.2412b261008 | 3.2412b261008 |
| [CVE-2026-107441](entries/2026/100000/CVE-2026-107441) 🔥 📄 | Zyxel GS1900 series switches | 3.1 8.8 (Zyxel) | Zyxel GS1900 series firmware through 2.90(xxxx.2)C0 | 2.90(xxxx.3)C0 (Patch 3) |
| [CVE-2026-110957](entries/2026/110000/CVE-2026-110957) 📄 | Wavlink WL-WN530BE2-A | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Wavlink WL-WN530BE2-A up to M30BE2_V250604 | 2026-09-24-841a51c6d5_tclinux.bin |
| [CVE-2026-114595](entries/2026/110000/CVE-2026-114595) 📄 | EPICS Base | 3.1 9.8 (ICS-CERT); 4.0 9.3 (ICS-CERT) | EPICS Base ≤ 7.0.10 | 7.0.11 |
| [CVE-2026-110536](entries/2026/110000/CVE-2026-110536) 📄 | D-Link DIR-868L | 3.1 10.0 (VulnDB); 4.0 9.3 (VulnDB) | D-Link DIR-868L 2.01b05（/htdocs/cgibin HNAP CGI Handler） | unknown |
| [CVE-2026-117691](entries/2026/110000/CVE-2026-117691) 📄 | Keycloak | 3.1 9.1 (Red Hat) | Keycloak（SAML HTTP-Redirect binding；影響版本範圍未公佈） | unknown |
| [CVE-2026-118579](entries/2026/110000/CVE-2026-118579) 📄 | D-Link DIR-505 | 3.1 9.8 (VulDB); 4.0 8.9 (VulDB) | D-Link DIR-505 1.10B02 | unknown |
| [CVE-2026-138082](entries/2026/130000/CVE-2026-138082) | Tenda AC10U | 3.1 10.0 (GHSA); 4.0 9.3 (GHSA) | Tenda AC10U 15.03.06.48_multi_TDE01 | unknown |
| [CVE-2026-138090](entries/2026/130000/CVE-2026-138090) | Tenda AC10U | 3.1 10.0 (NVD); 4.0 9.3 (NVD) | Tenda AC10U 15.03.06.48 | unknown |
| [CVE-2026-138091](entries/2026/130000/CVE-2026-138091) | Tenda AC10U | 3.1 10.0 (NVD); 4.0 9.3 (NVD) | Tenda AC10U 15.03.06.48 | unknown |
| [CVE-2026-121952](entries/2026/120000/CVE-2026-121952) | FreeRDP | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | FreeRDP 3.32.2 之前版本（Proxy） | 3.32.2 |
| [CVE-2026-121953](entries/2026/120000/CVE-2026-121953) | FreeRDP | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | FreeRDP 3.32.2 之前版本（用戶端 rdpgfx 動態虛擬通道） | 3.32.2 |
| [CVE-2026-138102](entries/2026/130000/CVE-2026-138102) | D-Link DIR-620S | 3.1 9.9 (GHSA) | D-Link DIR-620S 4.0.2 | unknown |
| [CVE-2026-138165](entries/2026/130000/CVE-2026-138165) | D-Link R15 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link R15 ≤1.22 | unknown |
| [CVE-2026-138199](entries/2026/130000/CVE-2026-138199) 📄 | D-Link DIR-629 | 4.0 8.6 (VulDB); 3.1 9.9 (VulDB) | D-Link DIR-629 (Rev A) firmware v1.03.B01 CN |  |
| [CVE-2026-138200](entries/2026/130000/CVE-2026-138200) 📄 | D-Link DIR-629 | 4.0 5.5 (VulDB); 3.1 7.3 (VulDB) | D-Link DIR-629 (Rev A) firmware v1.03.B01 CN |  |
| [CVE-2026-138201](entries/2026/130000/CVE-2026-138201) 📄 | D-Link DIR-629 | 4.0 8.6 (VulDB); 3.1 9.9 (VulDB) | D-Link DIR-629 (Rev A) firmware v1.03.B01 CN |  |
| [CVE-2026-127277](entries/2026/120000/CVE-2026-127277) | Linksys EA8100 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Linksys EA8100 1.0.3.216940（SMB Service） | 尚無 |
| [CVE-2026-129453](entries/2026/120000/CVE-2026-129453) | DrayTek Vigor2960 | 4.0 8.6 (VulDB); 3.1 9.9 (VulDB) | DrayTek Vigor2960 1.5.1.6 | 1.5.1.7 |
| [CVE-2026-131817](entries/2026/130000/CVE-2026-131817) | ChargePoint Home Flex | 3.0 8.8 (ZDI) | ChargePoint Home Flex（wpa_passphrase 端點） | Home Flex firmware 2024.02.00.259-alpha |
| [CVE-2026-138225](entries/2026/130000/CVE-2026-138225) 📄 | D-Link R95 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link R95 1.04B04Beta（DHMAPI SOAP 介面 /bin/ssi，SetQoSHostInfo Hostname 參數） | unknown |
| [CVE-2026-138226](entries/2026/130000/CVE-2026-138226) 📄 | D-Link R95 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link R95 1.04B04Beta（DHMAPI SOAP 介面 /bin/ssi，SetSecureDNSSettings URI 參數） | unknown |
| [CVE-2026-138227](entries/2026/130000/CVE-2026-138227) 📄 | D-Link R95 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link R95 1.04B04Beta（DHMAPI SOAP 介面 /bin/ssi，SetTimeSettings TZLocation 參數） | unknown |
| [CVE-2026-138274](entries/2026/130000/CVE-2026-138274) 📄 | Tenda W12 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Tenda W12 3.0.0.7（Web 管理介面 /bin/httpd，loginCheck 函數，POST /goform/modules） | unknown |
| [CVE-2026-138278](entries/2026/130000/CVE-2026-138278) 📄 | D-Link DIR-X1860Z | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link DIR-X1860Z Rev A 1.0.7.260821.161908（routerd get_rand_key，liblubus.so hexString2bin，key_index 參數） | unknown |
| [CVE-2026-138279](entries/2026/130000/CVE-2026-138279) 📄 | D-Link DIR-X1860Z | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link DIR-X1860Z Rev A 1.0.7.260821.161908（/www/cgi-bin/telnet，查詢字串參數經 eval） | unknown |
| [CVE-2026-138280](entries/2026/130000/CVE-2026-138280) 📄 | Tenda FH1201 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Tenda FH1201 1.2.0.19(946)（httpd authSecurityHandler，/login.asp 子字串比對） | unknown |
| [CVE-2017-20292](entries/2017/020000/CVE-2017-20292) 📄 | Cerio DT-300N | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | Cerio DT-300N CenOS 3.0 韌體 1.1.12 之前版本 | unknown |
| [CVE-2026-138287](entries/2026/130000/CVE-2026-138287) 📄 | D-Link DSL-2640B | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link DSL-2640B 3.0.6.0.41 | unknown |
| [CVE-2026-138288](entries/2026/130000/CVE-2026-138288) 📄 | D-Link DSL-2640B | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link DSL-2640B 3.0.6.0.41 | unknown |
| [CVE-2026-138289](entries/2026/130000/CVE-2026-138289) 📄 | D-Link DSL-2640B | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DSL-2640B 3.0.6.0.41 | unknown |
| [CVE-2026-17561](entries/2026/010000/CVE-2026-17561) 📄 | Logsign SIEM | 3.1 9.8 (USOM) | Logsign SIEM 6.4.115 之前版本 | 6.4.115 |
| [CVE-2026-18199](entries/2026/010000/CVE-2026-18199) 📄 | ManageEngine Password Manager Pro / PAM360 | 3.1 8.8 (ManageEngine) | Password Manager Pro 13236 之前版本、PAM360 8601 之前版本 | Password Manager Pro 13236、PAM360 8601 |
| [CVE-2026-138290](entries/2026/130000/CVE-2026-138290) 📄 | D-Link DSL-2640B | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link DSL-2640B 3.0.6.0.41 | unknown |
| [CVE-2026-17299](entries/2026/010000/CVE-2026-17299) 📄 | IBM API Connect | 3.1 9.6 (IBM); 3.1 8.1 (NVD) | IBM API Connect 10.0.8.0–10.0.8.12、12.1.0.0–12.1.1.2 | unknown |
| [CVE-2026-17342](entries/2026/010000/CVE-2026-17342) 📄 | IBM API Connect | 3.1 9.9 (IBM) | IBM API Connect 10.0.8.0–10.0.8.12、12.1.0.0–12.1.1.2 | unknown |
| [CVE-2026-17359](entries/2026/010000/CVE-2026-17359) 📄 | IBM API Connect | 3.1 9.9 (IBM) | IBM API Connect 10.0.8.0–10.0.8.12、12.1.0.0–12.1.1.2 | unknown |
| [CVE-2026-17403](entries/2026/010000/CVE-2026-17403) 📄 | IBM API Connect | 3.1 9.0 (IBM) | IBM API Connect 10.0.8.0–10.0.8.12、12.1.0.0–12.1.1.2 | unknown |
| [CVE-2026-17407](entries/2026/010000/CVE-2026-17407) 📄 | IBM API Connect | 3.1 8.5 (IBM) | IBM API Connect 10.0.8.0–10.0.8.12、12.1.0.0–12.1.1.2 | unknown |
| [CVE-2026-18607](entries/2026/010000/CVE-2026-18607) 📄 | Wavlink WN572 / WN570H / WN573 / WN529 / WN530 / WN531 / WN535 / WN536 / WN551 / WN557 / NU516 | 3.1 8.8 (VulDB); 4.0 7.4 (VulDB) | Wavlink WN572、WN570H、WN573、WN529、WN530、WN531、WN535、WN536、WN551、WN557、NU516，韌體至 20260609 | unknown |
| [CVE-2026-18615](entries/2026/010000/CVE-2026-18615) 📄 | GL-iNet GL-MT3000 | 3.1 9.8 (VulDB); 4.0 8.9 (VulDB) | GL-iNet GL-MT3000 4.4.5 及之前版本 | unknown |
| [CVE-2026-19291](entries/2026/010000/CVE-2026-19291) 📄 | Silicon Labs RS9116W / SiWx91x | 3.1 8.8 (Silicon Labs) | Silicon Labs RS9116W、SiWx91x | unknown |
| [CVE-2026-19292](entries/2026/010000/CVE-2026-19292) 📄 | Silicon Labs RS9116W / SiWx91x | 3.1 8.8 (Silicon Labs) | Silicon Labs RS9116W、SiWx91x | unknown |
| [CVE-2026-138294](entries/2026/130000/CVE-2026-138294) | GPAC | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | GPAC before 26.07.0 (httpout read-only server) | 26.07.0 |
| [CVE-2026-138099](entries/2026/130000/CVE-2026-138099) | AC10U | 4.0 8.7 (VulDB); 3.1 7.5 (VulDB) | AC10U V1.0，韌體 V15.03.06.48_multi_TDE01 | unknown |
| [CVE-2026-19811](entries/2026/010000/CVE-2026-19811) 📄 | A800R | 4.0 8.7 (VulDB); 3.1 8.8 (VulDB) | A800R 4.1.2cu.5137_B20200730 | unknown |
| [CVE-2026-19812](entries/2026/010000/CVE-2026-19812) 📄 | A800R | 4.0 8.7 (VulDB); 3.1 8.8 (VulDB) | A800R 4.1.2cu.5137_B20200730 | unknown |
| [CVE-2026-19822](entries/2026/010000/CVE-2026-19822) 📄 | W20E | 4.0 8.7 (VulDB); 3.1 8.8 (VulDB) | W20E 15.11.0.6(1068_1546_841)_CN_TDC | unknown |
| [CVE-2026-20127](entries/2026/020000/CVE-2026-20127) 📄 | Catalyst SD-WAN Controller | 3.1 10.0 (Cisco) | Catalyst SD-WAN Controller, Manager, Validator（多個版本，見通告 Fixed Software 表） | 20.9.8.2、20.12.5.3 / 20.12.6.1、20.15.4.2、20.18.2.1（按版本線；早於 20.9 須遷移） |
| [CVE-2017-0143](entries/2017/000000/CVE-2017-0143) | Windows SMBv1 | 3.1 8.8 (NVD) | Windows Vista SP2、Server 2008 SP2／R2 SP1、Windows 7 SP1、8.1、Server 2012／R2、RT 8.1、Windows 10 Gold／1511／1607、Server 2016 的 SMBv1 伺服器 | MS17-010（2017-03-14） |
| [CVE-2017-0148](entries/2017/000000/CVE-2017-0148) 📄 | Windows SMBv1 | 3.1 8.1 (NVD) | Windows Vista SP2、Server 2008 SP2／R2 SP1、Windows 7 SP1、8.1、Server 2012／R2、RT 8.1、Windows 10 Gold／1511／1607、Server 2016 的 SMBv1 伺服器 | MS17-010（2017-03-14） |
| [CVE-2019-3929](entries/2019/000000/CVE-2019-3929) | Barco / Crestron wireless presentation system | 3.1 9.8 (NVD) | Crestron AM-100／AM-101、Barco wePresent WiPG-1000P／WiPG-1600W、Extron ShareLink 200／250、Teq AV IT WIPS710、SHARP PN-L703WA、Optoma WPS-Pro、Blackbox HD WPS、InFocus LiteShow3／4（見 Tenable TRA-2019-20） |  |
| [CVE-2021-27876](entries/2021/020000/CVE-2021-27876) | Veritas Backup Exec | 3.1 8.1 (MITRE) | Veritas Backup Exec 21.2 之前版本 | Veritas Backup Exec 21.2 |
| [CVE-2023-6549](entries/2023/000000/CVE-2023-6549) | NetScaler ADC／Gateway | 3.1 8.2 (Citrix) | NetScaler ADC／Gateway 12.1、12.1-FIPS、12.1-NDcPP、13.0、13.1、13.1-FIPS、14.1 |  |
| [CVE-2024-12356](entries/2024/010000/CVE-2024-12356) | BeyondTrust Remote Support／Privileged Remote Access | 3.1 9.8 (BeyondTrust) | BeyondTrust Privileged Remote Access（PRA）、Remote Support（RS） |  |
| [CVE-2024-12987](entries/2024/010000/CVE-2024-12987) | DrayTek Vigor2960／Vigor300B | 4.0 6.9 (VulDB); 3.1 7.3 (VulDB); 3.1 9.8 (NVD) | DrayTek Vigor2960／Vigor300B 1.5.1.4 |  |
| [CVE-2024-21887](entries/2024/020000/CVE-2024-21887) | Ivanti Connect Secure／Policy Secure | 3.0 9.1 (HackerOne); 3.1 9.1 (NVD) | Ivanti Connect Secure 9.x、22.x、Policy Secure 9.x、22.x（9.1R18、22.6R2／22.6R1） |  |
| [CVE-2026-20045](entries/2026/020000/CVE-2026-20045) | Cisco Unified Communications Manager, etc. | 3.1 8.2 (Cisco); 3.1 9.8 (NVD) | Cisco Unified CM 12.5(1)–14SU3、Unified CM SME、IM&P、Unity Connection、Webex Calling Dedicated Instance |  |
| [CVE-2026-120189](entries/2026/120000/CVE-2026-120189) | D-Link DIR-505 | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | DIR-505 1.10B02 |  |
| [CVE-2026-120281](entries/2026/120000/CVE-2026-120281) | WAVLINK WN536AX6-A | 4.0 10.0 (VulDB); 3.1 10.0 (VulDB) | WN536AX6-A V260507 |  |
| [CVE-2026-121597](entries/2026/120000/CVE-2026-121597) | TOTOLINK A950RG | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | A950RG 4.1.2cu.5268_B20221104 |  |
| [CVE-2026-123957](entries/2026/120000/CVE-2026-123957) | TOTOLINK CA300-PoE | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | CA300-PoE 6.2c.884 |  |
| [CVE-2026-123958](entries/2026/120000/CVE-2026-123958) | TOTOLINK CA300-PoE | 4.0 9.4 (VulDB); 3.1 9.9 (VulDB) | CA300-PoE 6.2c.884 |  |
| [CVE-2026-20093](entries/2026/020000/CVE-2026-20093) | Cisco Integrated Management Controller | 3.1 9.8 (Cisco) | NFVIS 承載的 IMC 及 UCS C／E 系列 IMC | NFVIS 4.15.5／4.18.3；IMC 4.3(2.260007)（M5）、4.3(6.260017)（M6）、6.0(1.250174)；E 系列 3.2.17／4.15.3 |
| [CVE-2026-20160](entries/2026/020000/CVE-2026-20160) | Cisco Smart Software Manager On-Prem | 3.1 9.8 (Cisco) | SSM On-Prem 9-202502、9-202504、9-202507、9-202510 | 9-202601 |
| [CVE-2026-20272](entries/2026/020000/CVE-2026-20272) | Cisco IOS XE Software | 3.1 9.8 (Cisco) | Cisco IOS XE 多訓練版（16.6.x、16.12.x、17.2.x、17.3.x 等） | 依訓練的安全加固版（無單一版號） |
| [CVE-2026-20303](entries/2026/020000/CVE-2026-20303) | Cisco Catalyst SD-WAN | 3.1 9.9 (Cisco) | Catalyst SD-WAN Controller／Manager 多分支（20.3–20.9、17.2–17.6、20.12–20.13） | 依分支首個修復版（20.9→20.9.10、20.10／20.11→20.12.8.1） |
| [CVE-2026-102159](entries/2026/100000/CVE-2026-102159) 📄 | CloudVision CUE | 3.1 9.8 (Arista); 4.0 9.3 (Arista) | CloudVision CUE 2022.3.0 至 2026.2.0 |  |
| [CVE-2026-123959](entries/2026/120000/CVE-2026-123959) 📄 | CA300-PoE | 4.0 9.4 (VulDB); 3.1 9.1 (VulDB); 3.0 9.1 (VulDB) | TOTOLINK CA300-PoE 6.2c.884 |  |
| [CVE-2026-124058](entries/2026/120000/CVE-2026-124058) 📄 | CA300-PoE | 4.0 9.4 (VulDB); 3.1 9.1 (VulDB); 3.0 9.1 (VulDB) | TOTOLINK CA300-PoE 6.2c.884 |  |
| [CVE-2026-33789](entries/2026/030000/CVE-2026-33789) 📄 | Junos OS / Junos OS Evolved | 3.1 9.8 (juniper); 4.0 9.2 (juniper) | Junos OS / Junos OS Evolved 多分支（修復版見通告） | 23.2R2-S7.7 / 23.4R2-S8.13 / 24.2R2-S5.5 / 24.4R2-S5 / 25.2R2-S2 / 25.4R1-S3 / 26.2R1-S2（各分支，Evolved 版號加 -EVO） |
| [CVE-2026-33792](entries/2026/030000/CVE-2026-33792) 📄 | Junos OS (SRX Series) | 3.1 9.8 (juniper); 4.0 9.3 (juniper) | Junos OS（SRX Series）多分支（修復版見通告） | 23.2R2-S7.7 / 23.4R2-S8.13 / 24.2R2-S5.5 / 24.4R2-S5 / 25.2R2-S2 / 25.4R1-S3 / 26.2R1-S2 |
| [CVE-2026-3823](entries/2026/000000/CVE-2026-3823) 📄 | EHG2408 / EHG2408-2SFP | 4.0 9.3 (twcert); 3.1 9.8 (twcert) | EHG2408 / EHG2408-2SFP < 3.36 | 3.36 |
| [CVE-2026-138354](entries/2026/130000/CVE-2026-138354) 📄 | Tenda AC6 | 4.0 9.4 (VulDB); 4.0 8.6 (NVD); 3.1 9.9 (VulDB) | Tenda AC6 15.03.05.19（/bin/httpd，libCfm.so GetValue 函數，Value 參數） | unknown |
| [CVE-2026-138355](entries/2026/130000/CVE-2026-138355) 📄 | D-Link R95 | 4.0 10.0 (VulDB); 4.0 9.3 (NVD); 3.1 10.0 (VulDB) | D-Link R95 1.04B04Beta（DHMAPI SOAP Handler /bin/ssi，SetTriggerPPPoEValidate Username 參數） | unknown |
| [CVE-2026-138361](entries/2026/130000/CVE-2026-138361) 📄 | D-Link R18 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link R18 1.20.B01（DHMAPI 元件，/bin/httpd 的 is_session_valid 函式） | unknown |
| [CVE-2026-138362](entries/2026/130000/CVE-2026-138362) 📄 | D-Link R18 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link R18 A1 1.20.B01（httpd 元件，GetDeviceSettings 函式） | unknown |
| [CVE-2026-138356](entries/2026/130000/CVE-2026-138356) 📄 | D-Link DMS-3130 / DXS-3130 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | D-Link DMS-3130 and DXS-3130 1.20.P006（application/webroot/lua/DataStore/369_copyfile.lua，http_src_file 參數） | unknown |
| [CVE-2026-138357](entries/2026/130000/CVE-2026-138357) 📄 | D-Link DMS-3130 / DXS-3130 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DMS-3130 and DXS-3130 1.20.P006（898_ssl_global.lua，SSL 憑證匯入端點，file_name 參數） | unknown |
| [CVE-2026-138358](entries/2026/130000/CVE-2026-138358) 📄 | D-Link DMS-3130 / DXS-3130 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DMS-3130 and DXS-3130 1.20.P006（464_Nuclias_Manager_Settings.lua，Nuclias Manager 設定檔匯入，http_import_nuclias_manager_profile 函式，nuclias_manager_profile_src_file_name 參數） | unknown |
| [CVE-2026-138365](entries/2026/130000/CVE-2026-138365) 📄 | D-Link R18 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link R18 A1 1.20.B01（/bin/httpd，is_session_valid 函式） | unknown |
| [CVE-2026-138366](entries/2026/130000/CVE-2026-138366) 📄 | D-Link R18 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link R18 A1 1.20.B01（/bin/httpd，GetDeviceSettings_put 函式，Target 參數） | unknown |
| [CVE-2026-15176](entries/2026/010000/CVE-2026-15176) | NGINX | 3.1 8.1 (F5); 4.0 9.2 (F5) | NGINX Plus and NGINX Open Source（location 同時用 alias＋rewrite，參照 $request_filename） | unknown |
| [CVE-2026-124001](entries/2026/120000/CVE-2026-124001) | ION-DTN | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | ION-DTN 2.2.1b through 4.2.0（Datagram Retransmission convergence layer） | unknown |
| [CVE-2026-124007](entries/2026/120000/CVE-2026-124007) | XWEB EVO | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | XWEB EVO before 5.6.2 | 5.6.2 |
| [CVE-2026-124012](entries/2026/120000/CVE-2026-124012) | XWEB EVO | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | XWEB EVO 5.6.2 through 5.8.8 | unknown |
| [CVE-2026-126251](entries/2026/120000/CVE-2026-126251) | FortiAuthenticator | 3.1 9.1 (Fortinet) | FortiAuthenticator 8.0.0 through 8.0.3, 6.6.0 through 6.6.10 | unknown |
| [CVE-2023-4617](entries/2023/000000/CVE-2023-4617) | Govee Home | 3.1 10.0 (CERT.PL) | Govee Home Android／iOS 5.9 之前 | 5.9 |
| [CVE-2025-61937](entries/2025/060000/CVE-2025-61937) | Process Optimization | 4.0 10.0 (ICS-CERT); 3.1 10.0 (ICS-CERT) | AVEVA Process Optimization ≤ 2024.1 | 2025 |
| [CVE-2026-138391](entries/2026/130000/CVE-2026-138391) 📄 | DI-8100 | 4.0 9.3 (cna@vuldb.com); 3.1 10.0 (cna@vuldb.com) | D-Link DI-8100 16.07.26A1 | unknown |
| [CVE-2026-67191](entries/2026/060000/CVE-2026-67191) | Xlight FTP Server | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Xlight FTP Server < 3.9.5 | 3.9.5 |
| [CVE-2026-121606](entries/2026/120000/CVE-2026-121606) 📄 | D621-2 / D603-2 / D600-2 / D619 / D606-6 / D706 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Qihoo 360 D621-2、D603-2、D600-2、D619、D606-6、D706 up to 6.4.9 | unknown |
| [CVE-2026-68960](entries/2026/060000/CVE-2026-68960) 📄 | SKYSEA Client View / SKYMEC IT Manager | 4.0 5.8 (JPCERT); 3.0 8.5 (JPCERT) | SKYSEA Client View ≤ Ver.21.210.01f；SKYMEC IT Manager 2023.225.03a、2024.005.10a | unknown |
| [CVE-2026-71255](entries/2026/070000/CVE-2026-71255) 📄 | nanoMODBUS | 3.1 8.6 (TuranSec) | debevv nanoMODBUS ≤ 1.23.0 | unknown |
| [CVE-2026-138407](entries/2026/130000/CVE-2026-138407) 📄 | Beetel 777VR1 | 4.0 9.3 (VulnDB); 3.1 10.0 (VulnDB) | Beetel 777VR1 01.00.09 / 01.00.09_55 | unknown |
| [CVE-2026-73702](entries/2026/070000/CVE-2026-73702) | Fabric Composer | 3.1 8.8 (NVD) | Fabric Composer 7.0.0–7.3.3 |  |
| [CVE-2026-138416](entries/2026/130000/CVE-2026-138416) 📄 | D-Link R15 | 3.1 9.9 (VulDB); 4.0 9.4 (VulDB); 4.0 8.6 (NVD) | R15 韌體 1.22.01 |  |
| [CVE-2026-138417](entries/2026/130000/CVE-2026-138417) 📄 | Tenda AX9 | 3.1 10.0 (VulDB); 4.0 10.0 (VulDB); 4.0 9.3 (NVD) | AX9 V1.0 / AX12 V1.0，韌體 V22.03.01.46 |  |
| [CVE-2026-75491](entries/2026/070000/CVE-2026-75491) 📄 | Cudy TR3000 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Cudy TR3000 < 2.5.42 | 2.5.42 |
| [CVE-2026-75976](entries/2026/070000/CVE-2026-75976) 📄 | TRENDnet TEW-823DRU | 4.0 8.6 (VulnDB); 3.1 9.9 (VulnDB) | TRENDnet TEW-823DRU 1.1.02b01 | unknown |
| [CVE-2026-76003](entries/2026/070000/CVE-2026-76003) 📄 | UTT HiPER 1200GW | 4.0 8.6 (VulnDB); 3.1 9.9 (VulnDB) | UTT HiPER 1200GW ≤ 2.5.3-170306 | unknown |
| [CVE-2026-76070](entries/2026/070000/CVE-2026-76070) 📄 | Netis NC63 | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Netis NC63 firmware ≤ V3.0.0.3327 | unknown |
| [CVE-2026-76316](entries/2026/070000/CVE-2026-76316) 📄 | Splunk Enterprise | 3.1 8.8 (Cisco) | Splunk Enterprise < 10.4.1 / < 10.2.5 / < 10.0.9 / < 9.4.14 | 10.4.1 / 10.2.5 / 10.0.9 / 9.4.14 |
| [CVE-2026-76350](entries/2026/070000/CVE-2026-76350) 📄 | Splunk Enterprise | 3.1 8.8 (Cisco) | Splunk Enterprise < 10.4.2 / < 10.2.6 / < 10.0.9 / < 9.4.14 | 10.4.2 / 10.2.6 / 10.0.9 / 9.4.14 |
| [CVE-2026-76459](entries/2026/070000/CVE-2026-76459) 📄 | Cisco NX-OS Software | 3.1 9.8 (Cisco) | Cisco NX-OS（Nexus 3000/9000 standalone、MDS 9000、Nexus 7000、ACI、UCS FI） | 10.3(10) / 10.4(8) / 10.5(6) / 10.6(4)（Nexus 3000/9000 standalone）；MDS 9.4(5a)；Nexus 7000 8.4(14)；ACI 16.0(9h) / 16.1(6g) / 16.2(3g) |
| [CVE-2026-76464](entries/2026/070000/CVE-2026-76464) 📄 | Cisco Campus Gateway | 3.1 9.6 (Cisco) | Cisco Campus Gateway CG 33.1.3 及更早；Meraki MR 30.6 / 32.1.7 / 32.2.3 / 32.2.4 / 33.1.1 / 33.1.2；Meraki MV 4.20 / 5.0 / 5.1 / 5.2 | CG 32.2.5 / 33.1.4（11 月中旬）；MR 30.7.3 / 31.1.8.1 / 32.2.5 / 33.1.3；MV 8.0 |
| [CVE-2026-76465](entries/2026/070000/CVE-2026-76465) 📄 | Cisco NX-OS Software | 3.1 9.8 (Cisco) | Cisco NX-OS Nexus 3000/9000 standalone（MPLS OAM 已啟用） | 10.3(10) / 10.4(8) / 10.5(6) / 10.6(4)（依 2026 年 10 月 NX-OS hardening 通告） |
| [CVE-2026-76484](entries/2026/070000/CVE-2026-76484) 📄 | Cisco License On-Prem | 3.1 8.8 (Cisco) | Cisco License On-Prem（前 SSM On-Prem） | 10-202609（10-202608 及更早；9-202601 及更早須遷移） |
| [CVE-2026-76500](entries/2026/070000/CVE-2026-76500) 📄 | Cisco Application Policy Infrastructure Controller | 3.1 9.8 (Cisco) | Cisco APIC | 6.0(9h) / 6.1(6g) / 6.2(3g)（5.3 及更早須遷移） |
| [CVE-2026-76501](entries/2026/070000/CVE-2026-76501) 📄 | Cisco NX-OS Software | 3.1 9.8 (Cisco) | Cisco NX-OS Nexus 3000/9000 standalone（NGOAM + SRv6 已啟用） | 10.3(10) / 10.4(8) / 10.5(6) / 10.6(4)（依 2026 年 10 月 NX-OS hardening 通告） |
| [CVE-2026-76743](entries/2026/070000/CVE-2026-76743) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.8 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76744](entries/2026/070000/CVE-2026-76744) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.8 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76748](entries/2026/070000/CVE-2026-76748) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 8.8 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76955](entries/2026/070000/CVE-2026-76955) 📄 | Zyxel NWA110AX | 3.1 8.8 (Zyxel) | NWA110AX 7.12(ABTG.0)C0 及之前版本（同批另有多款 AP／FWA7／安全路由器） | 7.12(ABTG.1)C0（NWA110AX） |
| [CVE-2026-77638](entries/2026/070000/CVE-2026-77638) 📄 | Tor | 3.1 8.9 (MITRE); 3.1 9.0 (NVD) | Tor 0.4.9.11 之前版本 | 0.4.9.11 |
| [CVE-2026-138424](entries/2026/130000/CVE-2026-138424) 📄 | TOTOLINK N350RT | 3.1 10.0 (VulnDB); 4.0 10.0 (VulnDB) | N350RT 9.3.5u.6466 / 9.3.5u.6468 | unknown |
| [CVE-2026-76742](entries/2026/070000/CVE-2026-76742) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.8 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76745](entries/2026/070000/CVE-2026-76745) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.6 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76746](entries/2026/070000/CVE-2026-76746) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.3 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-76747](entries/2026/070000/CVE-2026-76747) 📄 | HPE Networking AOS-Switch (AOS-S) | 3.1 9.1 (HPE) | AOS-S 16.11.0031 及之前版本 | unknown |
| [CVE-2026-77915](entries/2026/070000/CVE-2026-77915) 📄 | rConfig Core | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | rConfig Core 8.0.0 至 8.2.10 之前版本 | 8.2.10 |
| [CVE-2026-79614](entries/2026/070000/CVE-2026-79614) 📄 | Zyxel DX3301-T0 / EX3301-T0 | 3.1 9.8 (Zyxel) | Zyxel DX3301-T0 / EX3301-T0 韌體至 5.50(ABVY.8.3)C0 | unknown |
| [CVE-2026-79800](entries/2026/070000/CVE-2026-79800) 📄 | HPE ClearPass Policy Manager | 3.1 8.8 (HPE) | HPE ClearPass Policy Manager（CLI；受影響版本見 HPESBNW05158） | unknown |
| [CVE-2026-82391](entries/2026/080000/CVE-2026-82391) 📄 | Zephyr HTTP Server | 3.1 9.1 (Zephyr) | Zephyr HTTP Server（啟用 CONFIG_HTTP_SERVER_VERSION_2 與靜態檔案系統資源的應用） | unknown |
| [CVE-2026-85101](entries/2026/080000/CVE-2026-85101) 📄 | DiskStation Manager (DSM) | 3.1 8.6 (Synology) | DSM 7.2.1-69057-13、7.2.2-72806-10、7.3.2-86009-5、7.4.1-90080-1 之前版本 | 7.2.1-69057-13、7.2.2-72806-10、7.3.2-86009-5、7.4.1-90080-1 |
| [CVE-2026-138436](entries/2026/130000/CVE-2026-138436) 📄 | TRENDnet TEW-824DRU | 4.0 8.5 (VulDB); 3.1 9.1 (VulDB) | TRENDnet TEW-824DRU 1.00b18 | unknown |
| [CVE-2026-90865](entries/2026/090000/CVE-2026-90865) 📄 | WS_FTP Server | 3.1 9.0 (Progress) | WS_FTP Server 2024.0.7 之前版本、2025.0.4 之前版本（Windows） | 2024.0.7、2025.0.4 |
| [CVE-2026-90866](entries/2026/090000/CVE-2026-90866) 📄 | WS_FTP Server | 3.1 9.1 (Progress) | WS_FTP Server 2024.0.7 之前版本、2025.0.4 之前版本（Windows） | 2024.0.7、2025.0.4 |
| [CVE-2026-90868](entries/2026/090000/CVE-2026-90868) 📄 | WS_FTP Server | 3.1 9.9 (Progress) | WS_FTP Server 2024.0.7 之前版本、2025.0.4 之前版本（Windows） | 2024.0.7、2025.0.4 |
| [CVE-2026-91671](entries/2026/090000/CVE-2026-91671) 📄 | Oracle Access Manager | 3.1 8.5 (Oracle) | Oracle Access Manager 12.2.1.4.0、14.1.2.1.0（Authentication Engine 元件） | unknown |
| [CVE-2026-92372](entries/2026/090000/CVE-2026-92372) 📄 | TeamViewer | 3.1 8.8 (TeamViewer) | TeamViewer Full Client for Linux／macOS 15.83 之前版本 | 15.83 |
| [CVE-2026-93479](entries/2026/090000/CVE-2026-93479) 📄 | NGINX | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX Plus、NGINX Open Source（map 指令正則匹配且 root 或 access log 引用 capture 變數） | unknown |
| [CVE-2026-94591](entries/2026/090000/CVE-2026-94591) 📄 | Armatura One | 4.0 8.6 (ICS-CERT); 3.1 8.4 (ICS-CERT) | Armatura One（安裝設定檔以 AES-128-CBC 加密儲存憑證） | unknown |
| [CVE-2026-97205](entries/2026/090000/CVE-2026-97205) | NGINX | 4.0 9.2 (F5); 3.1 8.1 (F5); 3.1 9.8 (NVD) | NGINX Plus、NGINX Open Source（開啟 AIO 且處理含「include virtual」的 SSI 頁面） | unknown |
| [CVE-2026-121966](entries/2026/120000/CVE-2026-121966) 📄 | Traefik | 3.1 8.7 (VulnCheck); 4.0 7.0 (VulnCheck) | Traefik v2 < 2.11.60、v3 < 3.7.16（v3.0–3.6 已 EOL 不修補） | 2.11.60／3.7.16 |
| [CVE-2026-106173](entries/2026/100000/CVE-2026-106173) 📄 | FortiSIEM | 3.1 9.4 (Fortinet); 3.1 9.8 (NVD) | FortiSIEM 7.5.0（Fortinet 通告；NVD 另列 7.0–7.4 全版本） | 7.5.1 或以上；7.0–7.4 無修復版本，須遷移或限制 TCP 27918；7.6 不受影響 |
| [CVE-2026-126969](entries/2026/120000/CVE-2026-126969) 📄 | SmarterMail | 3.0 9.1 (ZDI) | SmarterTools SmarterMail Build 9735 之前版本 | Build 9735 |
| [CVE-2026-138670](entries/2026/130000/CVE-2026-138670) 📄 | TOTOLINK X6000R | 3.1 9.8 (VulDB); 4.0 9.3 (VulDB) | TOTOLINK X6000R 9.4.0cu.1458_B20250708 及之前（測試於 V9.4.0cu.1360_B20241207） | 廠商已確認提供修復（修復版本未註明） |
| [CVE-2026-135388](entries/2026/130000/CVE-2026-135388) 📄 | Pion DTLS | 3.1 9.1 (GHSA) | Pion DTLS 2.0.0–3.1.13（v3 修於 3.1.13；v2 至 2.2.12 未修） | 3.1.13（v3）；v2 無修復版 |
| [CVE-2026-137182](entries/2026/130000/CVE-2026-137182) 📄 | Tinyauth | 3.1 9.1 (GHSA) | Tinyauth 5.0.5–5.2.0 之前（使用 /api/auth/nginx 端點且 Nginx 未覆寫 X-Original-URL 的部署） | 5.2.0 |
| [GHSA-cfvg-5q96-8mhm](entries/ghsa/GHSA-cfvg-5q96-8mhm) 📄 | RabbitMQ | 4.0 9.1 (GHSA) | RabbitMQ 4.4.0、4.3.3–4.3.7、4.2.9–4.2.12（管理外掛程式啟用 OAuth2/OIDC SSO 且設定 management.oauth_client_secret） | 4.4.1、4.3.8、4.2.13 |
| [CVE-2026-140040](entries/2026/140000/CVE-2026-140040) 📄 | WAVLINK WL-WN530BE1-A | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | WAVLINK WL-WN530BE1-A，韌體 M30BE1_V251117 | unknown |
| [CVE-2026-140041](entries/2026/140000/CVE-2026-140041) 📄 | WAVLINK WL-WN530BE1-A | 3.1 8.8 (VulDB); 4.0 8.5 (VulDB) | WAVLINK WL-WN530BE1-A，韌體 M30BE1_V251117 | unknown |
| [CVE-2026-140263](entries/2026/140000/CVE-2026-140263) 📄 | TOTOLINK X6000R | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TOTOLINK X6000R 9.4.0cu.1640_B20260528 | unknown |
| [CVE-2026-49990](entries/2026/040000/CVE-2026-49990) 📄 | BACnet Stack | 3.1 8.6 (GHSA) | 1.4.2–<1.4.5, 1.5.0–<1.5.1 | 1.4.5, 1.5.1 |
| [CVE-2026-137480](entries/2026/130000/CVE-2026-137480) 📄 | Traefik | 4.0 7.0 (VulnCheck); 3.1 8.7 (VulnCheck) | Traefik 3.7.15–<3.7.18, 3.8.0-rc.1–<3.8.0-rc.2 | 3.7.18, 3.8.0-rc.2 |
| [CVE-2026-127182](entries/2026/120000/CVE-2026-127182) | NeuVector | 3.1 8.8 (SUSE) | NeuVector <5.5.6（5.5 線）、5.6.0–<5.6.5 | 5.5.6 / 5.6.5 |
| [CVE-2026-121607](entries/2026/120000/CVE-2026-121607) | Qihoo 360 D603-2 / D600-2 / D606-6 / D706 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Qihoo 360 D603-2、D600-2、D606-6、D706 up to 6.4.9 | unknown |
| [CVE-2026-121609](entries/2026/120000/CVE-2026-121609) | Qihoo 360 Whole Home Router M5 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | Qihoo 360 Whole Home Router M5 4.0.17.1566 | unknown |
| [CVE-2026-141471](entries/2026/140000/CVE-2026-141471) 📄 | Mongoose | 4.0 9.1 (GHSA) | Mongoose 7.17 to 7.24 (MG_TLS_BUILTIN client) | 7.24 |
| [CVE-2026-141472](entries/2026/140000/CVE-2026-141472) 📄 | Mongoose | 4.0 8.7 (GHSA) | Mongoose before 7.24 (MG_TLS_BUILTIN server) | 7.24 |
| [CVE-2026-136666](entries/2026/130000/CVE-2026-136666) 📄 | WTW-NEKO | 3.0 9.8 (JPCERT/CC); 4.0 9.3 (JPCERT/CC) | WTW-NEKO 4.9.63.0 及之前版本 | 4.9.67.1 |
| [CVE-2026-137290](entries/2026/130000/CVE-2026-137290) | HPE Networking Central On-Premises (COP) | 3.1 9.6 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-137292](entries/2026/130000/CVE-2026-137292) | HPE Networking Central On-Premises (COP) | 3.1 9.3 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-137293](entries/2026/130000/CVE-2026-137293) | HPE Networking Central On-Premises (COP) | 3.1 9.3 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-137294](entries/2026/130000/CVE-2026-137294) | HPE Networking Central On-Premises (COP) | 3.1 9.1 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-137295](entries/2026/130000/CVE-2026-137295) | HPE Networking Central On-Premises (COP) | 3.1 9.1 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-137296](entries/2026/130000/CVE-2026-137296) | HPE Networking Central On-Premises (COP) | 3.1 9.0 (HPE) | Central On-Premises (COP) 2.5.8.12 及之前版本 | 2.5.8.13 |
| [CVE-2026-93356](entries/2026/090000/CVE-2026-93356) | WISE-6610 | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | WISE-6610 firmware < 1.2.6 | 1.2.6 |
| [CVE-2026-93361](entries/2026/090000/CVE-2026-93361) | WISE-6610 | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | WISE-6610 firmware < 1.2.6 | 1.2.6 |
| [CVE-2026-137285](entries/2026/130000/CVE-2026-137285) | Central On-Premises (COP) | 3.1 10.0 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2026-137286](entries/2026/130000/CVE-2026-137286) | Central On-Premises (COP) | 3.1 10.0 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2026-142243](entries/2026/140000/CVE-2026-142243) | webhookd | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | webhookd 1.21.0 before 1.22.1 | 1.22.1 |
| [CVE-2026-137287](entries/2026/130000/CVE-2026-137287) | Central On-Premises (COP) | 3.1 9.9 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2026-137288](entries/2026/130000/CVE-2026-137288) | Central On-Premises (COP) | 3.1 9.9 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2026-137289](entries/2026/130000/CVE-2026-137289) | Central On-Premises (COP) | 3.1 9.8 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2026-137291](entries/2026/130000/CVE-2026-137291) | Central On-Premises (COP) | 3.1 9.3 (HPE) | Central On-Premises (COP) 2.5.8.12 and below | 2.5.8.13 and above |
| [CVE-2017-20291](entries/2017/020000/CVE-2017-20291) 📄 | Broadcom SiteMinder | 4.0 8.7 (Symantec) | Broadcom SiteMinder R12.52 SP1 before CR6 | R12.52 SP1 CR6 |
| [CVE-2026-104204](entries/2026/100000/CVE-2026-104204) 📄 | BACnet Stack | 4.0 8.7 (GHSA); 3.1 7.5 (NVD) | BACnet Stack prior to 1.6.1 | 1.6.1 |
| [CVE-2026-142296](entries/2026/140000/CVE-2026-142296) | Zoraxy | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | Zoraxy through 3.3.5 | unknown |
| [CVE-2026-133973](entries/2026/130000/CVE-2026-133973) | HPE AirWave | 3.1 9.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 |
| [CVE-2026-133974](entries/2026/130000/CVE-2026-133974) | HPE AirWave | 3.1 8.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 |
| [CVE-2026-133975](entries/2026/130000/CVE-2026-133975) | HPE AirWave | 3.1 8.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 |
| [CVE-2026-133976](entries/2026/130000/CVE-2026-133976) | HPE AirWave | 3.1 8.8 (HPE) | AirWave 8.3.0.7 and below | 8.3.0.8 |
| [CVE-2026-41176](entries/2026/040000/CVE-2026-41176) | rclone | 4.0 9.2 (security-advisories@github.com); 3.1 9.8 (nvd@nist.gov) | rclone 1.45.0–< 1.73.5（未開全域 HTTP 認證的 RC 伺服器） | 1.73.5 |
| [CVE-2026-113497](entries/2026/110000/CVE-2026-113497) | Phoenix Contact FL WLAN | 4.0 8.7 (info@cert.vde.com); 3.1 8.8 (info@cert.vde.com) | FL WLAN 1020／1021／1022／1120／1121／1122／2330／2331／2340／2341，韌體 < 26.10 | 26.10 |
| [CVE-2026-58498](entries/2026/050000/CVE-2026-58498) 📄 | BACnet Stack | 3.1 8.6 (security-advisories@github.com); 3.1 8.2 (nvd@nist.gov) | BACnet Stack router-ipv6 ≤ 1.6.0-rc1 | PR |
| [CVE-2026-142692](entries/2026/140000/CVE-2026-142692) 📄 | pound | 4.0 8.7 (disclosure@vulncheck.com); 3.1 7.5 (disclosure@vulncheck.com) | pound 4.17–4.23 | 4.24 |
| [CVE-2026-135392](entries/2026/130000/CVE-2026-135392) | Pion DTLS | 4.0 8.7 (security-advisories@github.com) | Pion DTLS < v3.1.13 | v3.1.13 |
| [CVE-2026-13136](entries/2026/010000/CVE-2026-13136) | Synology MailPlus Server | 3.1 10.0 (security@synology.com) | Synology MailPlus Server 4.0.1-21663 之前與 4.0.1-31663 之前 | 4.0.1-21663／4.0.1-31663 |
| [CVE-2025-15660](entries/2025/010000/CVE-2025-15660) | Synology MailPlus Server | 3.1 9.6 (security@synology.com) | Synology MailPlus Server 4.0.1-21663 之前與 4.0.1-31663 之前 | 4.0.1-21663／4.0.1-31663 |
| [CVE-2026-58150](entries/2026/050000/CVE-2026-58150) | Apache Traffic Server | 3.1 10.0 (security@apache.org); 4.0 7.8 (security@apache.org) | Apache Traffic Server 8.0.0–8.1.11、9.0.0–9.2.14、10.0.0–10.1.3 | 9.2.15、10.1.4 |
| [CVE-2026-58275](entries/2026/050000/CVE-2026-58275) | Microsoft Azure DNS | 3.1 10.0 (secure@microsoft.com) | Microsoft Azure DNS（未載明版本範圍） | 未載明（見 MSRC 通告） |
| [CVE-2026-62825](entries/2026/060000/CVE-2026-62825) | Microsoft Azure Key Vault | 3.1 10.0 (secure@microsoft.com) | Microsoft Azure Key Vault（未載明版本範圍） | 未載明（見 MSRC 通告） |
| [CVE-2026-125618](entries/2026/120000/CVE-2026-125618) | IBM Aspera HTTP Gateway | 3.1 9.8 (psirt@us.ibm.com) | IBM Aspera HTTP Gateway 1.4.1–2.3.5 | 未載明（見 IBM node/7298096） |
| [CVE-2026-58157](entries/2026/050000/CVE-2026-58157) 📄 | Apache Traffic Server | 3.1 8.7 (security@apache.org); 4.0 6.9 (security@apache.org) | Apache Traffic Server 8.0.0–8.1.11、9.0.0–9.2.14、10.0.0–10.1.3 | 9.2.15、10.1.4 |
| [CVE-2026-61730](entries/2026/060000/CVE-2026-61730) 📄 | SOCFortress CoPilot | 3.1 9.3 (security-advisories@github.com) | SOCFortress CoPilot 0.1.77 之前版本 | 0.1.77 |
| [CVE-2026-71948](entries/2026/070000/CVE-2026-71948) 📄 | D-Link DWR-M961 | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | D-Link DWR-M961 硬體 C1、韌體 1.1.5_C1_202607071108 之前版本 | 1.1.5_C1_202607071108 |
| [CVE-2026-71957](entries/2026/070000/CVE-2026-71957) 📄 | D-Link DWR-M961 | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | D-Link DWR-M961 硬體 C1、軟體 1.1.2_C1_202602110044 | 未載明（見 D-Link SAP10512） |
| [CVE-2026-71991](entries/2026/070000/CVE-2026-71991) 📄 | MSI Radix AXE6600 | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | MSI Radix AXE6600 韌體 v781521 | 未載明（見 MSI 通告） |
| [CVE-2026-142708](entries/2026/140000/CVE-2026-142708) | TRENDnet TEW-821DAP | 3.1 9.1 (cna@vuldb.com); 4.0 8.5 (cna@vuldb.com) | TRENDnet TEW-821DAP 1.12B01 |  |
| [CVE-2026-135389](entries/2026/130000/CVE-2026-135389) 📄 | Pion DTLS | 3.1 9.1 (security-advisories@github.com) | DTLS v3 < 3.1.14；v4 < 4.0.0-rc.6；v2 2.1.0–2.2.12（未修復） | v3.1.14 / v4.0.0-rc.6 |
| [CVE-2026-143883](entries/2026/140000/CVE-2026-143883) | BR-6208AC | 4.0 8.5 (cna@vuldb.com); 3.1 9.1 (cna@vuldb.com) | Edimax BR-6208AC 1.03 | 無修復（廠商未回應） |
| [CVE-2026-143935](entries/2026/140000/CVE-2026-143935) | BR-6208AC | 4.0 8.5 (cna@vuldb.com); 3.1 9.1 (cna@vuldb.com) | Edimax BR-6208AC 1.03 | 無修復（廠商未回應） |
| [CVE-2026-86345](entries/2026/080000/CVE-2026-86345) 📄 | 389-ds-base | 3.1 9.0 (Red Hat) | 389-ds-base | Red Hat 已發修復（RHSA-2026:105331–105336） |
| [CVE-2026-102095](entries/2026/100000/CVE-2026-102095) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102102](entries/2026/100000/CVE-2026-102102) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102103](entries/2026/100000/CVE-2026-102103) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102104](entries/2026/100000/CVE-2026-102104) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102105](entries/2026/100000/CVE-2026-102105) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102106](entries/2026/100000/CVE-2026-102106) 📄 | Kiteworks Email Protection Gateway | 3.1 9.1 (GHSA) | Kiteworks Email Protection Gateway < 9.5.0 | 9.5.0 |
| [CVE-2026-102149](entries/2026/100000/CVE-2026-102149) 📄 | Kiteworks Email Protection Gateway | 3.1 9.4 (GHSA) | Kiteworks Email Protection Gateway < 9.5.1 | 9.5.1 |
| [CVE-2026-139934](entries/2026/130000/CVE-2026-139934) 🔥 📄 | Azure API Management | 3.1 9.8 (Microsoft) | Azure API Management Classic tiers（Developer、Basic、Standard、Premium；未依安全指引配置者） | 服務端修復 2026-11-19（Classic 執行期 0.52.31936／0.53.31938 起） |
| [CVE-2026-59567](entries/2026/050000/CVE-2026-59567) 📄 | Zscaler Client Connector | 3.1 8.8 (Zscaler) | Zscaler Client Connector 4.8.0.232／4.7.0.317／4.6.0.457／4.9.0.372 之前版本（Windows） | 4.8.0.232、4.7.0.317、4.6.0.457、4.9.0.372（Windows，2026-06-01） |
| [CVE-2026-59568](entries/2026/050000/CVE-2026-59568) 📄 | Zscaler Client Connector | 3.1 9.1 (Zscaler) | Zscaler Client Connector 4.8.0.232／4.7.0.317／4.6.0.457／4.9.0.372 之前版本（Windows） | 4.8.0.232、4.7.0.317、4.6.0.457、4.9.0.372（Windows，2026-06-01） |
| [CVE-2026-63626](entries/2026/060000/CVE-2026-63626) 📄 | Mongoose | 3.1 8.8 (GHSA) | Mongoose < 7.23（啟用 MG_ENABLE_TCPIP 與 MG_ENABLE_IPV6 的 PPP／PPPoE 連結） | 7.23 |
| [CVE-2026-65952](entries/2026/060000/CVE-2026-65952) 📄 | Lenovo XClarity Essentials OneCLI | 4.0 5.8 (Lenovo); 3.1 8.5 (Lenovo) | Lenovo XClarity Essentials OneCLI 5.5.0 for Linux | 見 Lenovo 支援通告 ht116433 |
| [CVE-2026-66032](entries/2026/060000/CVE-2026-66032) 📄 | libssh2 | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | libssh2 ≤ 1.11.1 | commit 5e47761 |
| [CVE-2026-105101](entries/2026/100000/CVE-2026-105101) 📄 | Elinktek UZ801 4G LTE USB Dongle | 3.1 8.8 (NVD) | Elinktek UZ801 韌體 UFI003S_V03_ZX_DD_250226 及之前版本 | 尚無修復資訊 |
| [CVE-2026-105102](entries/2026/100000/CVE-2026-105102) 📄 | BDCOM Router | 3.1 8.8 (NVD) | BDCOM 路由器（Boa Web 介面） | 尚無修復資訊 |
| [CVE-2026-105103](entries/2026/100000/CVE-2026-105103) 📄 | Elinktek UZ801 4G LTE USB Dongle | 3.1 9.8 (NVD) | Elinktek UZ801 韌體 UFI003S_V03_ZX_DD_250226 及之前版本 | 尚無修復資訊 |
| [CVE-2026-105104](entries/2026/100000/CVE-2026-105104) 📄 | Elinktek UZ801 4G LTE USB Dongle | 3.1 9.8 (NVD) | Elinktek UZ801 韌體 UFI003S_V03_ZX_DD_250226 及之前版本 | 尚無修復資訊 |
| [CVE-2026-118966](entries/2026/110000/CVE-2026-118966) | SR Linux | 3.1 8.8 (GHSA) | SR Linux < 24.10.9、< 25.10.7、< 26.10.1（7215 IXS、7220 IXR、7250 IXR） | 24.10.9 / 25.10.7 / 26.10.1 |
| [CVE-2026-20131](entries/2026/020000/CVE-2026-20131) 🔥 | Cisco Secure Firewall Management Center (FMC) Software | 3.1 10.0 (psirt@cisco.com) | Cisco Secure FMC Software（各版本修復版見 Cisco Software Checker）；Cisco Security Cloud Control (SCC) Firewall Management（SaaS，已由 Cisco 部署修復） | 依 Cisco Software Checker 查詢最早修復版；SCC 已由 Cisco 修復，無需用戶操作 |
| [CVE-2026-80325](entries/2026/080000/CVE-2026-80325) 📄 | PingIDM | 4.0 9.3 (Ping Identity) | 8.1.0–8.1.1、8.0.0–8.0.2、7.5.0–7.5.3、7.4.0–7.4.3、7.3.0–7.3.3 | 8.1.2、8.0.3、7.5.4（全新安裝預設不受影響，升級須另做設定更新）；7.4／7.3 分支 CNA 未給修復版 |
| [CVE-2026-80326](entries/2026/080000/CVE-2026-80326) 📄 | PingIDM | 4.0 9.3 (Ping Identity) | 8.1.0–8.1.1、8.0.0–8.0.2、7.5.0–7.5.3、7.4.0–7.4.3、7.3.0–7.3.3、7.2.0–7.2.2、7.1.0–7.1.6、7.0.0–7.0.4 | CNA 未給修復版 |
| [mitel-micollab-mivb-svi-2026-actively-exploited](entries/misc/mitel-micollab-mivb-svi-2026-actively-exploited) 🔥 📄 | Mitel MiCollab / MiVoice Business Solution Virtual Instance (MiVB SVI) | unknown | MiCollab 10.3（10.3.0.18）及更早版本；MiVB SVI R2.1.0.9-5 及更早版本 | MiCollab 10.3 HF1（10.3.0.105）；MiVB SVI R2.1.0.9-6（MISA-2026-0015 修訂 3.0，2026-12-17） |
| [CVE-2026-144884](entries/2026/140000/CVE-2026-144884) 📄 | D-Link DIR-505 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | DIR-505 1.10B02 | 無修復（已停產，建議汰換設備） |
| [CVE-2026-145558](entries/2026/140000/CVE-2026-145558) 📄 | WuKongIM | 4.0 8.8 (VulnCheck); 3.1 8.6 (VulnCheck) | 2.0.8-20241129 through 2.2.5-20260422 | 尚無修復版本；v3 分支 PR #1167（2026-12-05 合併）僅在使用已知預設密鑰時發出啟動警告，未更改預設值 |
| [CVE-2026-144988](entries/2026/140000/CVE-2026-144988) 📄 | TOTOLINK CA1200-PoE | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 5.9c.3994_B20190326 | 尚無修復版本 |
| [CVE-2026-144990](entries/2026/140000/CVE-2026-144990) 📄 | TOTOLINK CA1200-PoE | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 5.9c.3994_B20190326 | 尚無修復版本 |
| [CVE-2026-144991](entries/2026/140000/CVE-2026-144991) 📄 | TOTOLINK CA1200-PoE | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | 5.9c.3994_B20190326 | 尚無修復版本 |
| [CVE-2026-144993](entries/2026/140000/CVE-2026-144993) 📄 | TOTOLINK CA1200-PoE | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | 5.9c.3994_B20190326 | 尚無修復版本 |
| [CVE-2026-144994](entries/2026/140000/CVE-2026-144994) 📄 | TOTOLINK CA1200-PoE | 3.1 10.0 (VulDB) | 5.9c.3994_B20190326 | 尚無修復版本 |
| [CVE-2026-42533](entries/2026/040000/CVE-2026-42533) 📄 | NGINX | 4.0 9.2 (F5); 3.1 8.1 (F5) | NGINX Open Source 1.30.0–1.30.3、1.31.2；NGINX Plus 37.0.0.1–37.0.2.1 | 1.30.4 / 1.31.3 |
| [CVE-2026-63079](entries/2026/060000/CVE-2026-63079) 📄 | RBH Integra32 | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | 5.1.11 R5.0 |  |
| [CVE-2026-136132](entries/2026/130000/CVE-2026-136132) 📄 | Pangolin | 4.0 9.2 (VulnCheck); 3.1 8.6 (VulnCheck) | 1.21.0 之前 | 1.21.0 |
| [CVE-2026-145797](entries/2026/140000/CVE-2026-145797) 📄 | Pi-hole FTL | 3.1 7.2 (disclosure@vulncheck.com); 4.0 8.6 (disclosure@vulncheck.com) | Pi-hole FTL 6.8（Pi-hole Core 6.6 之前） | FTL 6.9 / Pi-hole Core 6.6 |
| [CVE-2026-145767](entries/2026/140000/CVE-2026-145767) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145768](entries/2026/140000/CVE-2026-145768) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145769](entries/2026/140000/CVE-2026-145769) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145770](entries/2026/140000/CVE-2026-145770) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145771](entries/2026/140000/CVE-2026-145771) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145858](entries/2026/140000/CVE-2026-145858) 📄 | Edimax BR-6288ACL | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 1.12 |  |
| [CVE-2026-145860](entries/2026/140000/CVE-2026-145860) 📄 | Edimax BR-6288ACL | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | 1.12 |  |
| [CVE-2026-145861](entries/2026/140000/CVE-2026-145861) 📄 | Edimax BR-6288ACL | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | 1.12 |  |
| [CVE-2026-145825](entries/2026/140000/CVE-2026-145825) 📄 | Memphis | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | <= 1.4.4 |  |
| [CVE-2026-145875](entries/2026/140000/CVE-2026-145875) 📄 | TOTOLINK LR350 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | 9.3.5u |  |
| [CVE-2026-145883](entries/2026/140000/CVE-2026-145883) 📄 | Tenda AC8 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | AC8 V2, V02.03.01.90_multi |  |
| [CVE-2026-144937](entries/2026/140000/CVE-2026-144937) 📄 | Tenda AC5 | 3.1 9.9 (VulDB); 4.0 9.4 (VulDB) | AC5 03.03.14.11_multi_TDE01 |  |
| [CVE-2026-144939](entries/2026/140000/CVE-2026-144939) 📄 | Tenda AC5 | 3.1 8.8 (VulDB); 4.0 8.5 (VulDB) | AC5 03.03.14.11 |  |
| [CVE-2026-144940](entries/2026/140000/CVE-2026-144940) 📄 | Tenda AC5 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | AC5 03.03.14.11_multi_TDE01 |  |
| [CVE-2026-145835](entries/2026/140000/CVE-2026-145835) 📄 | Tenda AC5 | 3.1 7.2 (VulDB); 4.0 8.6 (VulDB) | AC5 03.03.14.11 |  |
| [CVE-2026-145811](entries/2026/140000/CVE-2026-145811) 📄 | Mycodo | 3.1 9.4 (VulnCheck); 4.0 8.8 (VulnCheck) | 8.18.0 之前 | 8.18.0 |
| [CVE-2026-133538](entries/2026/130000/CVE-2026-133538) 📄 | Komodo | 3.1 9.8 (AHA!) | 1.13.0 through 2.3.4 |  |
| [CVE-2026-133539](entries/2026/130000/CVE-2026-133539) 📄 | Komodo Periphery | 3.1 9.8 (AHA!) | v1 through 1.19.5 | v2.0.0 |
| [CVE-2026-145890](entries/2026/140000/CVE-2026-145890) 📄 | D-Link DCS-6501LH | 3.1 9.8 (VulDB); 4.0 8.9 (VulDB) | 3.03.02 |  |
| [CVE-2026-145892](entries/2026/140000/CVE-2026-145892) 📄 | D-Link DCS-6501LH | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 3.03.02 |  |
| [CVE-2026-145893](entries/2026/140000/CVE-2026-145893) 📄 | D-Link DCS-6501LH | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 3.03.02 |  |
| [CVE-2026-145894](entries/2026/140000/CVE-2026-145894) 📄 | D-Link DCS-6501LH | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | 3.03.02 |  |
| [CVE-2026-133540](entries/2026/130000/CVE-2026-133540) 📄 | Komodo | 3.1 8.8 (AHA!) | v2.3.4 and earlier |  |
| [CVE-2026-133541](entries/2026/130000/CVE-2026-133541) 📄 | Komodo | 3.1 8.8 (AHA!) | v2.3.4 and earlier |  |
| [CVE-2026-110781](entries/2026/110000/CVE-2026-110781) 📄 | ESPHome | 3.1 8.8 (GHSA) | ESPHome before 2026.7.3 | 2026.7.3 |
| [CVE-2026-146756](entries/2026/140000/CVE-2026-146756) 📄 | ser2net | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | ser2net 4.2.1 to 4.6.9 | 4.6.10 |
| [CVE-2026-64854](entries/2026/060000/CVE-2026-64854) 📄 | Versity Gateway | 3.1 9.8 (GHSA) | versitygw 1.7.0 之前 | 1.7.0 |
| [CVE-2026-146728](entries/2026/140000/CVE-2026-146728) 📄 | D-Link DCS-931L / DCS-932L | 3.1 9.9 (VulnDB); 4.0 8.6 (VulnDB) | DCS-931L / DCS-932L 1.12.02 / 1.12.03 | 無（產品已停止支援） |
| [CVE-2026-146729](entries/2026/140000/CVE-2026-146729) 📄 | D-Link DCS-931L / DCS-932L | 3.1 9.9 (VulnDB); 4.0 8.6 (VulnDB) | DCS-931L / DCS-932L 1.12.02 / 1.12.03 | 無（產品已停止支援） |
| [CVE-2026-146730](entries/2026/140000/CVE-2026-146730) 📄 | D-Link DCS-931L | 3.1 9.9 (VulnDB); 4.0 8.6 (VulnDB) | DCS-931L 1.12.03 | 無（產品已停止支援） |
| [CVE-2026-146731](entries/2026/140000/CVE-2026-146731) 📄 | D-Link DCS-931L | 3.1 10.0 (VulnDB); 4.0 9.3 (VulnDB) | DCS-931L 1.12.03 | 無（產品已停止支援） |
| [CVE-2026-146732](entries/2026/140000/CVE-2026-146732) 📄 | D-Link DCS-931L | 3.1 9.9 (VulnDB); 4.0 8.6 (VulnDB) | DCS-931L 1.13.0 及之前版本 | 無（產品已停止支援） |
| [CVE-2026-146733](entries/2026/140000/CVE-2026-146733) 📄 | D-Link DCS-931L | 3.1 9.1 (VulnDB); 4.0 8.5 (VulnDB) | DCS-931L 至 1.13.0 | 無（產品已停止支援） |
| [d-link-dap-1350-2026-unauth-root-rce](entries/misc/d-link-dap-1350-2026-unauth-root-rce) 📄 | D-Link DAP-1350 | 3.1 9.8 (0day Rubbish) | D-Link DAP-1350 HW A1, FW 1.14WWB01 | 無修復 |
| [CVE-2026-96240](entries/2026/090000/CVE-2026-96240) 📄 | Microsoft Identity Manager | 3.1 9.9 (NVD) | Microsoft Identity Manager on Windows Server 2022 | 5137037 |
| [CVE-2026-131530](entries/2026/130000/CVE-2026-131530) 🔥 📄 | Cisco Secure Email Gateway | 3.1 6.5 (Cisco) | AsyncOS 13.0–16.5（Anti-Spam 引擎 < 3.13.3-118）；任何配置均受影響 | Anti-Spam 引擎 3.13.3-118 或更高（無需升級重啟）；思科雲網關已由思科直接修好 |
| [CVE-2026-145717](entries/2026/140000/CVE-2026-145717) 🔥 📄 | BIG-IP APM | 3.1 9.8 (F5); 4.0 9.3 (F5) | BIG-IP APM 21.1.0；17.5.0–17.5.1、17.1.0–17.1.3（已配 VDI profile） | 工程熱修復 21.1.0.4.0.48.3-EHF、17.5.1.11.0.177.12／17.5.1.10.0.104.35-EHF、17.1.3.7.0.57.4／17.1.3.6.0.17.20-EHF |
| [CVE-2026-23871](entries/2026/020000/CVE-2026-23871) 📄 | WhatsApp for Android | 3.1 3.5 (Meta) | WhatsApp for Android 與 WhatsApp Business for Android 2.20.198.3 至 2.26.17.4 之前 | 2.26.17.4 |
| [CVE-2026-149136](entries/2026/140000/CVE-2026-149136) 📄 | FortiAnalyzer / FortiManager | 3.1 9.1 (Fortinet) | FortiAnalyzer 8.0.0, 7.6.0–7.6.7, 7.4.0–7.4.11, 7.2.0–7.2.12；FortiManager 8.0.0, 7.6.0–7.6.7, 7.4.0–7.4.11, 7.2.0 |  |
| [CVE-2026-149137](entries/2026/140000/CVE-2026-149137) 📄 | FortiAnalyzer / FortiManager | 3.1 9.8 (Fortinet) | FortiAnalyzer 8.0.0–8.0.1, 7.6.0–7.6.7, 7.4.0–7.4.11, 7.2.0–7.2.12；FortiManager 8.0.0–8.0.1, 7.6.0–7.6.7, 7.4.0–7.4.11, 7.2.0–7.2.12（含 Cloud 版） |  |
| [CVE-2026-149138](entries/2026/140000/CVE-2026-149138) 📄 | FortiAuthenticator | 3.1 9.1 (Fortinet) | FortiAuthenticator 8.0.0–8.0.4, 6.6.0–6.6.11 |  |
| [CVE-2026-125690](entries/2026/120000/CVE-2026-125690) 📄 | TeamViewer Remote / Tensor / ONE | 3.1 10.0 (TeamViewer) | TeamViewer Remote / Tensor / ONE < 15.84.7 | 15.84.7 |
| [CVE-2026-129557](entries/2026/120000/CVE-2026-129557) 📄 | NGINX Gateway Fabric | 4.0 8.7 (F5); 3.1 8.8 (F5) | NGINX Gateway Fabric |  |
| [CVE-2026-133570](entries/2026/130000/CVE-2026-133570) 📄 | NGINX Gateway Fabric | 4.0 8.7 (F5); 3.1 8.8 (F5) | NGINX Gateway Fabric |  |
| [CVE-2026-142383](entries/2026/140000/CVE-2026-142383) 🔥 📄 | FortiWeb | 3.1 9.8 (Fortinet) | FortiWeb 8.0.2–8.0.5, 7.6.5–7.6.9, 7.4.10–7.4.12, 7.2.12 | FortiWeb 8.0.6, 7.6.10, 7.4.14, 7.2.13 |
| [CVE-2026-142388](entries/2026/140000/CVE-2026-142388) 📄 | FortiSIEM | 3.1 8.8 (Fortinet) | FortiSIEM 7.5.0 |  |
| [CVE-2026-144316](entries/2026/140000/CVE-2026-144316) 📄 | NGINX Gateway Fabric | 4.0 8.7 (F5); 3.1 8.8 (F5) | NGINX Gateway Fabric |  |
| [CVE-2026-147482](entries/2026/140000/CVE-2026-147482) 📄 | ABUS Secvest | 4.0 9.3 (VulnDB); 3.1 10.0 (VulnDB) | ABUS Secvest firmware up to and including 3.01.31 | 3.01.32 |
| [CVE-2026-147577](entries/2026/140000/CVE-2026-147577) 🔥 📄 | FortiAnalyzer / FortiManager | 3.1 9.8 (Fortinet) | FortiAnalyzer 8.0.1–8.0.2, 7.6.8; FortiAnalyzer Cloud 8.0.1–8.0.2, 7.6.8; FortiManager 8.0.1–8.0.2, 7.6.8; FortiManager Cloud 8.0.1–8.0.2, 7.6.8 |  |
| [CVE-2026-149030](entries/2026/140000/CVE-2026-149030) 📄 | D-Link DSL-224 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | D-Link DSL-224 firmware 2.5.0–3.0.10 |  |
| [CVE-2026-148954](entries/2026/140000/CVE-2026-148954) 📄 | D-Link DIR-816 | 4.0 8.5 (VulDB); 3.1 9.1 (VulDB) | D-Link DIR-816 A1（CN），韌體 1.01CNB04 |  |
| [CVE-2026-148955](entries/2026/140000/CVE-2026-148955) 📄 | D-Link DIR-2150 | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | D-Link DIR-2150 A1，韌體 1.06B01 |  |
| [CVE-2026-148952](entries/2026/140000/CVE-2026-148952) 📄 | D-Link DIR-685 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DIR-685 firmware 1.01 / 2.02b02 |  |
| [CVE-2026-148948](entries/2026/140000/CVE-2026-148948) 📄 | iNetVu 7715 | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | C-COM iNetVu 7715 Firmware before 9.11.1.1 | 9.11.1.1 |
| [CVE-2026-149073](entries/2026/140000/CVE-2026-149073) 📄 | Shairport Sync | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Shairport Sync before 5.8 | 5.8 |
| [CVE-2026-86218](entries/2026/080000/CVE-2026-86218) 🔥 📄 | N-central | 4.0 10.0 (N-able); 3.1 9.8 (NVD) | N-central before 2026.3.1.14 | 2026.3.1.14 |
| [CVE-2026-0342](entries/2026/000000/CVE-2026-0342) 🔥 📄 | PAN-OS | 4.0 8.3 (Palo Alto Networks) | PAN-OS on PA-Series and VM-Series firewalls and Panorama (virtual and M-Series) with any SAML Authentication Profile configured and active; Cloud NGFW not affected | 12.2.4-h5; 12.1.11-h1 (or 12.1.10-h7 / 12.1.7-h16 / 12.1.4-h16); 11.2.16-h4; 11.1.16-h8; 10.2.18-h16 |
| [CVE-2026-149307](entries/2026/140000/CVE-2026-149307) 📄 | D-Link DIR-868L | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | DIR-868L 2.01b05/2.03b01/2.05/2.05WW/2.05b01 | No fixed release yet |
| [CVE-2026-149308](entries/2026/140000/CVE-2026-149308) 📄 | D-Link DIR-868L | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | DIR-868L 2.03b01 | No fixed release yet |
| [CVE-2026-149309](entries/2026/140000/CVE-2026-149309) 📄 | D-Link DIR-868L | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | DIR-868L 2.03b01 | No fixed release yet |
| [CVE-2026-130900](entries/2026/130000/CVE-2026-130900) 📄 | Lenovo Emulator Application | 3.1 8.8 (psirt@lenovo.com); 4.0 8.7 (psirt@lenovo.com) | Lenovo Emulator Application（僅中國市場發售；通告未列明確受影響版本範圍） | 9.2.8.2 |
| [CVE-2026-149771](entries/2026/140000/CVE-2026-149771) 📄 | OpenNMS Meridian and Horizon | 3.1 9.8 (GHSA) | OpenNMS Meridian and Horizon with Hawtio console (opennms-webapp-hawtio) installed, prior to fixed versions | Meridian 2024.3.16 / 2025.0.13 / 2026.0.3; Horizon 37.0.0 |
| [CVE-2026-100284](entries/2026/100000/CVE-2026-100284) 📄 | My Cloud OS 3 | 4.0 9.3 (NVD); 3.1 9.8 (GHSA) | My Cloud OS 3 |  |
| [CVE-2026-129519](entries/2026/120000/CVE-2026-129519) 📄 | Malcolm | 4.0 9.3 (CISA); 3.1 9.3 (CISA) | Malcolm ≤ v26.10.0 | v26.11.0 |
| [CVE-2026-135497](entries/2026/130000/CVE-2026-135497) 📄 | Mi Router 3 / Pro / HD / 3C | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Mi Router 3（R3）< 2.26.41、2.27.120；Pro（R3P）< 2.16.31；HD（R3D）≤ 2.29.5；3C（R3L）≤ 2.14.46 |  |
| [CVE-2026-142347](entries/2026/140000/CVE-2026-142347) 📄 | IR302 / IR305 / IR315 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | IR302 < 3.5.120；IR305 / IR315 < 1.0.130 | IR302 3.5.120；IR305 / IR315 1.0.130 |
| [CVE-2026-150421](entries/2026/150000/CVE-2026-150421) 📄 | WAVLINK WL-WN570HA1-B / WL-WN570HA2 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | WAVLINK WL-WN570HA1-B / WL-WN570HA2 firmware M_V260622, FirstLogin=1 | unknown |
| [CVE-2026-150457](entries/2026/150000/CVE-2026-150457) | BlackVue DR590X-2CH | 4.0 8.5 (VulDB); 3.1 8.8 (VulDB) | BlackVue DR590X-2CH firmware 1.010 | unknown |
| [CVE-2026-150458](entries/2026/150000/CVE-2026-150458) 📄 | BlackVue K970X Plus | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | BlackVue K970X Plus firmware 1.003 | unknown |
| [CVE-2026-141275](entries/2026/140000/CVE-2026-141275) | Ivanti Virtual Traffic Manager | 3.1 9.8 (GHSA) | 22.9R6 及更早 | 22.9R7 |
| [CVE-2026-150724](entries/2026/150000/CVE-2026-150724) 📄 | D-Link E15 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | D-Link E15 1.20 |  |
| [CVE-2026-150737](entries/2026/150000/CVE-2026-150737) 📄 | Tenda AC8 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | Tenda AC8 V2 firmware V02.03.01.90_multi |  |
| [CVE-2026-6204](entries/2026/000000/CVE-2026-6204) 📄 | LibreNMS | 4.0 8.5 (GHSA); 3.1 7.2 (NVD) | LibreNMS >= 1.48, < 26.3.0 | 26.3.0 |
| [CVE-2026-150795](entries/2026/150000/CVE-2026-150795) 📄 | TOTOLINK A950RG | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TOTOLINK A950RG 4.1.2cu.5204_B20210112／4.1.2cu.5268_B20221104 |  |
| [CVE-2026-151104](entries/2026/150000/CVE-2026-151104) 📄 | Fanvil i16S | 3.1 10.0 (VulDB) | Fanvil i16S ≤2.12.19 |  |
| [CVE-2026-151105](entries/2026/150000/CVE-2026-151105) 📄 | Fanvil V64 | 3.1 10.0 (VulDB) | Fanvil V64 ≤2.12.17.7/2.12.26.1 |  |
| [CVE-2026-151106](entries/2026/150000/CVE-2026-151106) 📄 | BlackVue K970X Plus | 3.1 10.0 (VulDB) | BlackVue K970X Plus 1.003 |  |
| [CVE-2026-151115](entries/2026/150000/CVE-2026-151115) 📄 | TRENDnet TEW-635BRM | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TRENDnet TEW-635BRM 1.00.1C | 無修復版 |
| [CVE-2026-151116](entries/2026/150000/CVE-2026-151116) 📄 | TRENDnet TEW-635BRM | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TRENDnet TEW-635BRM 1.00.1C | 無修復版 |
| [CVE-2026-151117](entries/2026/150000/CVE-2026-151117) 📄 | TRENDnet TEW-635BRM | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | TRENDnet TEW-635BRM 1.00.1C | 無修復版 |
| [CVE-2026-151118](entries/2026/150000/CVE-2026-151118) 📄 | TRENDnet TEW-635BRM | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | TRENDnet TEW-635BRM 1.00.1C | 無修復版 |
| [CVE-2026-151302](entries/2026/150000/CVE-2026-151302) 📄 | Tenda W18E | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Tenda W18E V2.0 16.01.0.23(5258) | 無修復版 |
| [CVE-2026-151308](entries/2026/150000/CVE-2026-151308) | D-Link DCS-6501LH | 3.1 9.0 (VulDB); 4.0 9.0 (VulDB) | D-Link DCS-6501LH 3.03.02 | 無修復版 |
| [CVE-2026-151342](entries/2026/150000/CVE-2026-151342) | D-Link DIR-600L | 3.1 9.6 (VulDB); 4.0 8.6 (VulDB) | D-Link DIR-600L rev B 2.17b02 | 無修復版 |
| [CVE-2026-151568](entries/2026/150000/CVE-2026-151568) 📄 | D-Link DIR-505L | 3.1 10.0 (VulDB) | D-Link DIR-505L 1.03.B07 (A1) | unknown |
| [CVE-2026-151571](entries/2026/150000/CVE-2026-151571) 📄 | D-Link DIR-651 | 3.1 10.0 (VulDB) | D-Link DIR-651 1.10NA B02 | unknown |
| [CVE-2026-151616](entries/2026/150000/CVE-2026-151616) 📄 | D-Link DIR-651 | 3.1 9.9 (VulDB) | D-Link DIR-651 1.10NA B02 | unknown |
| [CVE-2026-151619](entries/2026/150000/CVE-2026-151619) 📄 | D-Link DIR-651 | 3.1 9.1 (VulDB) | D-Link DIR-651 1.10NA B02 | unknown |
| [CVE-2026-151621](entries/2026/150000/CVE-2026-151621) 📄 | Belkin F7D4301 | 3.1 10.0 (VulDB) | Belkin F7D4301 1.00.30 (v1) | unknown |
| [CVE-2026-151622](entries/2026/150000/CVE-2026-151622) 📄 | Linksys WRT54GL | 3.1 10.0 (VulDB) | Linksys WRT54GL 4.30.18 | unknown |
| [CVE-2026-151623](entries/2026/150000/CVE-2026-151623) 📄 | Linksys E2500 | 3.1 10.0 (VulDB) | Linksys E2500 2.0.00.001 | unknown |
| [CVE-2026-151937](entries/2026/150000/CVE-2026-151937) | DrayTek Vigor2962/3910/3912 series | 3.1 10.0 (VulDB) | DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912, Vigor3912S up to 4.4.6.3 | 4.4.6.4 |
| [CVE-2026-151994](entries/2026/150000/CVE-2026-151994) 📄 | D-Link AQUILA PRO AI M32 | 3.1 9.8 (VulDB) | D-Link AQUILA PRO AI M32 1.03.01/1.10B02 | unknown |
| [CVE-2026-152158](entries/2026/150000/CVE-2026-152158) 📄 | Netis NC63 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Netis NC63 firmware V3.0.0.3327 | unknown |
| [CVE-2026-152159](entries/2026/150000/CVE-2026-152159) 📄 | Netis NC63 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Netis NC63 firmware V3.0.0.3327 | unknown |
| [CVE-2026-152160](entries/2026/150000/CVE-2026-152160) 📄 | Netis NC63 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Netis NC63 firmware V3.0.0.3327 | unknown |
| [CVE-2026-152161](entries/2026/150000/CVE-2026-152161) 📄 | Netis NC63 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Netis NC63 firmware V3.0.0.3327 | unknown |
| [CVE-2026-152162](entries/2026/150000/CVE-2026-152162) 📄 | TRENDnet TEW-635BRM | 3.1 9.9 (VulDB); 4.0 9.4 (VulDB) | TRENDnet TEW-635BRM firmware 1.00.1C | 無修復版（2012 年已 EOL） |
| [CVE-2026-152163](entries/2026/150000/CVE-2026-152163) 📄 | D-Link DIR-629 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link DIR-629 Rev A firmware 1.03.B01 | unknown |
| [CVE-2026-152164](entries/2026/150000/CVE-2026-152164) 📄 | D-Link AQUILA PRO AI M60 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | D-Link AQUILA PRO AI M60 firmware 1.20.B02/1.87.01 | unknown |
| [CVE-2026-152628](entries/2026/150000/CVE-2026-152628) 📄 | Pangolin | 3.1 8.5 (VulnCheck); 4.0 8.4 (VulnCheck); 3.1 7.1 (GHSA) | Pangolin before 1.27.2 | 1.27.2 |
| [CVE-2026-141110](entries/2026/140000/CVE-2026-141110) 📄 | Citrix NetScaler SVM (SDX Management Service) | 4.0 9.4 (NVD) | NetScaler SVM before 14.1-73.64 and before 13.1-64.43 | 14.1-73.64 / 13.1-64.43 |
| [CVE-2026-152603](entries/2026/150000/CVE-2026-152603) 📄 | D-Link DIR-629 | 3.1 9.9 (VulDB); 4.0 8.6 (VulDB) | D-Link DIR-629 Rev A firmware 1.03.B01_CN | unknown |
| [CVE-2026-132152](entries/2026/130000/CVE-2026-132152) 📄 | Adtran SmartOS (SDG / SmartRG) | 3.1 9.8 (NVD) | SmartOS 26.6.7.1 and prior | unknown |
| [CVE-2026-132191](entries/2026/130000/CVE-2026-132191) 📄 | Adtran SmartOS (SDG / SmartRG) | 3.1 9.8 (NVD); 3.1 7.5 (researcher) | SmartOS 26.6.10.1 and prior | 26.11.4.1 |
| [CVE-2026-153348](entries/2026/150000/CVE-2026-153348) 📄 | D-Link DIR-820LW router (HNAP) | 3.1 8.8 (VulDB) | DIR-820LW REVB 2.03.B01 | 未載明 |
| [CVE-2026-153349](entries/2026/150000/CVE-2026-153349) 📄 | Tenda AC6 router (httpd) | 3.1 10.0 (VulDB) | AC6 15.03.05.16 | 未載明 |
| [CVE-2026-13403](entries/2026/010000/CVE-2026-13403) 🔥 📄 | Trellix HX Console | 4.0 10.0 (Trellix) | 10.0.5 and all prior versions | hotfix（Trellix support article 000015975，無公開固定版號） |
| [CVE-2026-107101](entries/2026/100000/CVE-2026-107101) 🔥 📄 | Trellix HX Console | 4.0 9.2 (Trellix) | 10.0.5 and all prior versions | hotfix（Trellix support article 000015975，無公開固定版號） |
| [CVE-2026-107105](entries/2026/100000/CVE-2026-107105) 🔥 📄 | Trellix HX Console | 4.0 9.2 (Trellix) | 10.0.5 and all prior versions | hotfix（Trellix support article 000015975，無公開固定版號） |
| [CVE-2026-131524](entries/2026/130000/CVE-2026-131524) 🔥 📄 | Cisco Secure Firewall ASA / FTD Software (VPN web server) | 3.1 10.0 (Cisco) | ASA 9.16–9.24、FTD 7.0–10.0（啟用 SSL VPN webvpn 或 IKEv2 remote access client services 者；FMC 不受影響） | 2026 年 9 月 hardening releases：ASA 9.16.4.103／9.18.4.94／9.20.4.49／9.22.3.26／9.23.1.47／9.24.1.26，FTD 7.0.10／7.2.12／7.4.8／7.6.6／7.7.13／10.0.2；同時涵蓋同批 SSL VPN 四洞的版本見 cisco-sa-asaftd-authbypass-h79qD82x（ASA 9.20.4.54／9.22.3.50／9.24.10.3，FTD hotfix 7.4.12-HZ-3／7.6.10-ES-1／10.1.1-F-2／10.1.1-E-1） |
| [CVE-2026-154139](entries/2026/150000/CVE-2026-154139) 📄 | Tenda AC6 router (ATE Service) | 3.1 9.6 (VulDB) | Tenda AC6 15.03.05.16 | 未載明 |
| [CVE-2026-154140](entries/2026/150000/CVE-2026-154140) 📄 | Tenda AC18 router (httpd formGetPortStatus) | 3.1 9.8 (VulDB) | Tenda AC18 15.03.05.05（PoC 證據韌體為 V15.03.05.19(6318)，版本落差兩邊都留） | 未載明 |
| [CVE-2022-0342](entries/2022/000000/CVE-2022-0342) 🔥 📄 | Zyxel USG/ZyWALL/USG FLEX/ATP/VPN/NSG firewalls | 3.1 9.8 (GHSA) | USG/ZyWALL 4.20–4.70、USG FLEX 4.50–5.20、ATP 4.32–5.20、VPN 4.30–5.20、NSG V1.20–V1.33 Patch 4 | 廠商修復韌體（見 Zyxel 通告） |
| [CVE-2026-41225](entries/2026/040000/CVE-2026-41225) 🔥 📄 | F5 BIG-IP (iControl REST) | 3.1 9.1 (GHSA) | 見 F5 通告 K000160916（EoTS 版本未評估） | 廠商修復版（K000160916） |
| [CVE-2026-154160](entries/2026/150000/CVE-2026-154160) 📄 | D-Link DIR-615 router (HTTP Request Handler) | 3.1 10.0 (VulDB) | DIR-615 RevE 5.11RU | 未載明（產品已 EOL） |
| [CVE-2019-11409](entries/2019/010000/CVE-2019-11409) 🔥 📄 | FusionPBX Operator Panel | 3.1 8.8 (NVD) | FusionPBX 4.4.3（Operator Panel） | 上游 commit e43ca27（2019-04 修復，首個含修復的發行版未確認） |
| [CVE-2019-19207](entries/2019/010000/CVE-2019-19207) 🔥 📄 | rConfig | 3.1 8.8 (NVD) | rConfig 3.9.2 | 上游後續版本（GHSA 未載 first_patched_version） |
| [CVE-2020-10547](entries/2020/010000/CVE-2020-10547) 🔥 📄 | rConfig | 3.1 9.8 (NVD) | rConfig <= 3.9.4 | 上游後續版本（GHSA 未載 first_patched_version） |
| [CVE-2022-23944](entries/2022/020000/CVE-2022-23944) 🔥 📄 | Apache ShenYu | 3.1 9.1 (NVD) | Apache ShenYu 2.4.0、2.4.1（>= 2.4.0, < 2.4.2） | 2.4.2 |
| [CVE-2026-123807](entries/2026/120000/CVE-2026-123807) 🔥 📄 | Signal K Server | 3.1 9.8 (GHSA) | signalk-server >= 2.0.0, < 2.34.0；@signalk/resources-provider >= 1.0.0, < 1.5.3 | signalk-server 2.34.0；@signalk/resources-provider 1.5.3 |
| [CVE-2026-73570](entries/2026/070000/CVE-2026-73570) 🔥 📄 | Zimbra Collaboration Suite (ZCS) | 3.1 8.9 (GHSA) | ZCS <10.1.20（且已安裝可選 zimbra-snmp 套件、啟用 SNMP 通知者） | 10.1.20（2026-07-20 發布） |
| [CVE-2026-151754](entries/2026/150000/CVE-2026-151754) 🔥 📄 | Barracuda Email Security Gateway (ESG) | 4.0 9.2 (Mandiant) | ESG firmware <9.4.0.033（9.1.x 及更早須先升 9.4.0.033 才收得到修復） | 9.4.0.033／安全補丁 BNSF-40690 |
| [CVE-2026-133146](entries/2026/130000/CVE-2026-133146) 🔥 📄 | Ping Identity PingAM | 4.0 9.5 (Ping Identity (CNA)) | PingAM 7.0.0–7.0.2、7.1.0–7.1.4、7.2.0–7.2.2、7.3.0–7.3.3、7.4.0–7.4.2、7.5.0–7.5.3、8.0.0–8.0.2、8.1.0–8.1.1（預設未強化自架部署且 top-level realm 暴露自助註冊 journey 者） | 依廠商通告 SECADV202609 升級（CVE 記錄未載修復版號，廠商通告頁需登入） |
| [CVE-2026-127227](entries/2026/120000/CVE-2026-127227) 📄 | Keycloak | 3.1 9.6 (GHSA) | Keycloak 26.8.2 及更早版本（IdP broker 登入流程） | Keycloak 26.8.3 |
| [CVE-2026-155217](entries/2026/150000/CVE-2026-155217) 📄 | Tenda HG9/HG10 | 3.1 10.0 (VulDB); 4.0 9.3 (VulDB) | Tenda HG9/HG10 3.3.0-250113（HG7_HG9_HG10 家族） | 無公開修復版本（截至 2026-12-18） |
| [CVE-2026-155218](entries/2026/150000/CVE-2026-155218) 📄 | Tenda HG9/HG10/V12 | 3.1 9.0 (VulDB); 4.0 8.5 (VulDB) | Tenda HG9/HG10 56.1.1.11（V12 V56.1.1.11 同處理器） | 無公開修復版本（截至 2026-12-18） |
| [CVE-2026-155219](entries/2026/150000/CVE-2026-155219) 📄 | Linksys LN1400/MBE7000/MX6200 | 3.1 9.1 (VulDB); 4.0 8.5 (VulDB) | Linksys LN1400/MBE7000/MX6200 1.0.14 | 無公開修復版本（截至 2026-12-18） |
| [CVE-2026-4408](entries/2026/000000/CVE-2026-4408) 📄 | Samba | 3.1 9.0 (GHSA) | Samba file servers and classic (non-AD) DCs using check password script with %u and samba-dcerpcd as a system service | 4.22.10 / 4.23.8 / 4.24.3 |
| [CVE-2026-4480](entries/2026/000000/CVE-2026-4480) 📄 | Samba | 3.1 8.5 (GHSA) | Samba print server with printing != cups/iprint and %J in print command | 4.22.10 / 4.23.8 / 4.24.3 |
| [CVE-2026-58222](entries/2026/050000/CVE-2026-58222) 📄 | Samba | 3.1 8.8 (GHSA) | Samba AD DC 4.0.0 and later (before security releases) | 4.24.5（4.22.x / 4.23.x 安全修復版） |
| [CVE-2026-76578](entries/2026/070000/CVE-2026-76578) 📄 | FreeIPA | 3.1 9.8 (GHSA) | FreeIPA 4.9.x through 4.13.3 (per PoC repo README; combined with a related 389 Directory Server ACI evaluation flaw) | FreeIPA 4.13.4（PoC 倉 README 所載） |
| [CVE-2026-108122](entries/2026/100000/CVE-2026-108122) 📄 | FreeIPA | 3.1 9.8 (GHSA) | FreeIPA (accounts whose password changed after NT hash generation was disabled; Samba passdb backend) | RHSA-2026:105881 / RHSA-2026:105882（GHSA 通告引用） |
| [CVE-2026-146857](entries/2026/140000/CVE-2026-146857) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 7.2 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-146859](entries/2026/140000/CVE-2026-146859) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 7.2 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-146868](entries/2026/140000/CVE-2026-146868) 🔥 📄 | Mitel MiCollab / MiVoice Business Solution Virtual Instance (MiVB SVI) — MiCollab Client Service | 3.1 9.9 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier; MiVB SVI R2.1.0.9-5 and earlier | MiCollab 10.3 HF1 (10.3.0.105)；MiVB SVI R2.1.0.9-6 |
| [CVE-2026-146879](entries/2026/140000/CVE-2026-146879) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 6.5 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-146888](entries/2026/140000/CVE-2026-146888) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 9.0 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-155111](entries/2026/150000/CVE-2026-155111) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 8.1 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-155112](entries/2026/150000/CVE-2026-155112) 🔥 📄 | Mitel MiCollab — Audio, Web and Video Conferencing (AWV) | 3.1 8.8 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-155117](entries/2026/150000/CVE-2026-155117) 🔥 📄 | Mitel MiCollab — NuPoint Unified Messaging (NPM) | 3.1 7.8 (Mitel) | MiCollab 10.3 (10.3.0.18) and earlier | MiCollab 10.3 HF1 (10.3.0.105) |
| [CVE-2026-54121](entries/2026/050000/CVE-2026-54121) 📄 | Microsoft Active Directory Certificate Services (AD CS) | 3.1 8.8 (GHSA) | Active Directory Certificate Services (AD CS)（GHSA 通告未載版本範圍） | 見 Microsoft MSRC 更新指南 CVE-2026-54121（GHSA 通告未載修復版本） |
| [CVE-2026-155178](entries/2026/150000/CVE-2026-155178) 📄 | DrayTek Vigor2960 | 3.1 9.9 (GHSA) | DrayTek Vigor2960 1.5.1.6（GHSA 通告原文） | DrayTek Vigor2960 1.5.1.7（GHSA 通告原文） |
| [CVE-2026-155181](entries/2026/150000/CVE-2026-155181) 📄 | DrayTek Vigor2960 | 3.1 9.9 (GHSA) | DrayTek Vigor2960 1.5.1.6（GHSA 通告原文） | DrayTek Vigor2960 1.5.1.7（GHSA 通告原文） |
| [CVE-2026-155182](entries/2026/150000/CVE-2026-155182) 📄 | DrayTek Vigor2960 | 3.1 9.9 (GHSA) | DrayTek Vigor2960 1.5.1.6（GHSA 通告原文） | DrayTek Vigor2960 1.5.1.7（GHSA 通告原文） |
| [CVE-2026-155183](entries/2026/150000/CVE-2026-155183) 📄 | DrayTek Vigor2960 | 3.1 9.1 (GHSA) | DrayTek Vigor2960 1.5.1.6（GHSA 通告原文） | DrayTek Vigor2960 1.5.1.7（GHSA 通告原文） |

### Runtime / Framework / Browser (669)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-57898](entries/2026/050000/CVE-2026-57898) | Eclipse BaSyx Java Server SDK | 3.1 9.0 (Eclipse) | Eclipse BaSyx Java Server SDK 2.0.0-milestone-05–2.0.0-milestone-12 (MongoDB backend) | 2.0.0-milestone-13 |
| [CVE-2026-114938](entries/2026/110000/CVE-2026-114938) | OpenJDK Base64 (Java4Shell) | 4.0 9.2 (Calif); 3.1 8.1 (Oracle); 3.1 9.8 (Red Hat) | OpenJDK 17.0.6 and later on x86-64 with AVX-512 VBMI (17/21/25/27 lines; Oracle also lists Java 8 Performance Pack 8u511b33-perf) | vendor November 2026 CPU / OpenJDK 17.0.21.1, 21.0.13.1 and equivalent distributor builds |
| [CVE-2026-90436](entries/2026/090000/CVE-2026-90436) 🔥 | Apache Axis 1.x | 3.1 9.8 (CISA-ADP) | Apache Axis 1.x through 1.4 | 無修復版本（EOL；修復僅存於上游 commit 41f3b4e8） |
| [CVE-2024-27834](entries/2024/020000/CVE-2024-27834) 📄 | WebKit (Apple) | 3.1 5.5 (NVD) | Safari < 17.5；iOS/iPadOS < 16.7.8 及 17.x < 17.5；macOS < 14.5；tvOS < 17.5；watchOS < 10.5；WebKitGTK / WPE WebKit < 2.44.2 | Safari 17.5；iOS 16.7.8 / iOS 17.5；iPadOS 16.7.8 / iPadOS 17.5；macOS Sonoma 14.5；tvOS 17.5；watchOS 10.5 |
| [CVE-2026-126187](entries/2026/120000/CVE-2026-126187) | React Server Components / Next.js | 4.0 9.5 (GHSA) | react-server-dom-* 19.0.0–19.3.0; Next.js 16.0.0–16.4.0 (App Router + Cache Components) | react-server-dom-* 19.0.9 / 19.1.10 / 19.2.9 / 19.3.1; Next.js 16.4.1 |
| [CVE-2026-125350](entries/2026/120000/CVE-2026-125350) 🔥 | Google Chrome | 3.1 8.8 (NVD) | Chrome < 157.0.8103.50 | 157.0.8103.50 / .51 (Windows, macOS), 157.0.8103.50 (Linux, Android), Extended Stable 156.0.8078.96 |
| [CVE-2026-111497](entries/2026/110000/CVE-2026-111497) 🔥 | Node.js Brotli | 4.0 9.2 (Google); 3.1 9.8 (NVD) | Node.js < 22.23.4, < 24.22.1, < 26.12.1; Bun < 1.4.4; Brotli 1.0.3-1.2.0 | Node.js 22.23.4 / 24.22.1 / 26.12.1; Bun 1.4.4; Brotli 1.2.1 |
| [CVE-2026-129349](entries/2026/120000/CVE-2026-129349) | Apache Shiro DefaultLdapRealm | 4.0 9.1 (Apache) | Apache Shiro through 3.0.0 with DefaultLdapRealm/JndiLdapRealm and authenticationCachingEnabled=true (not the default) | 3.0.1 |
| [CVE-2026-86829](entries/2026/080000/CVE-2026-86829) | Apache Airflow core | 3.1 8.8 (Apache) | apache-airflow-core < 3.4.0 | 3.4.0 (apache/airflow PR #72718) |
| [CVE-2026-115560](entries/2026/110000/CVE-2026-115560) | PHP session upload progress | 4.0 9.2 (PHP) | PHP with session.serialize_handler=php_binary or php_serialize in server config, application switching to php at runtime via ini_set() before session_start(), and session.upload_progress.enabled=1 (PHP default). Validated on php:8.4.27-apache. | 8.5.13 / 8.4.28 / 8.3.37 / 8.2.36 (2026-11-19) |
| [CVE-2026-75604](entries/2026/070000/CVE-2026-75604) | Next.js on Windows | 3.1 9.0 (GHSA) | Next.js 13.4.0–15.5.23 and 16.0.0–16.3.2 on Windows, Pages Router + App Router without Cache Components | 15.5.24 / 16.3.3 |
| [CVE-2026-115893](entries/2026/110000/CVE-2026-115893) | Wasmtime | 3.1 9.9 (GHSA) | Wasmtime < 36.0.19, 37.0.0-42.x, 43.0.0-48.0.6, 49.0.0-49.0.3 (aarch64 Cranelift) | 36.0.19, 48.0.7, 49.0.4 |
| [CVE-2026-109618](entries/2026/100000/CVE-2026-109618) | PHP | 3.1 9.8 (NVD); 4.0 9.2 (PHP) | PHP 5.4.0-8.5.11 | 8.2.35, 8.3.36, 8.4.27, 8.5.12 |
| [CVE-2026-109619](entries/2026/100000/CVE-2026-109619) | PHP | 3.1 8.1 (NVD); 4.0 9.2 (PHP) | PHP 5.4.0-8.5.11 | 8.2.35, 8.3.36, 8.4.27, 8.5.12 |
| [CVE-2026-126910](entries/2026/120000/CVE-2026-126910) | Chrome V8 Maglev | 3.1 8.8 (NVD) | Chrome before 157.0.8103.78 | 157.0.8103.78 |
| [CVE-2026-128134](entries/2026/120000/CVE-2026-128134) | NLTK dot2img | 3.1 7.8 (GHSA) | NLTK before 3.10.4 | 3.10.4 |
| [CVE-2026-130001](entries/2026/130000/CVE-2026-130001) | mustache (Ruby) | 3.1 9.8 (GHSA) | mustache gem <= 1.1.2 | 1.1.3 |
| [CVE-2026-47884](entries/2026/040000/CVE-2026-47884) 🔥 | Spring Framework XsltView | 3.1 9.8 (GHSA) | Spring Framework 5.2.x–5.3.49, 6.0.x–6.0.30, 6.1.x–6.1.28, 6.2.x–6.2.19, 7.0.0–7.0.8 (XsltView + catch-all /** mapping + implicit view name) | 5.3.50 / 6.0.31 / 6.1.29 / 6.2.20 / 7.0.9 |
| [CVE-2026-131842](entries/2026/130000/CVE-2026-131842) | Poppler pdfdetach | 4.0 5.7 (VulnCheck) | Poppler pdfdetach 24.03.0–26.11.0 | none (upstream work item 1826 open) |
| [CVE-2026-131873](entries/2026/130000/CVE-2026-131873) | Gargoyle | 4.0 6.9 (VulnCheck) | Gargoyle 2023.1–2026.1.1 | Spatterlight 1.5.5 import (commit 45385f1) |
| [CVE-2026-121265](entries/2026/120000/CVE-2026-121265) | SQL::Abstract | 3.1 9.8 (GHSA) | SQL::Abstract < 2.000003 | 2.000003 |
| [CVE-2026-107360](entries/2026/100000/CVE-2026-107360) | rubygem-safemode | 3.1 9.6 (Red Hat) | rubygem-safemode through 2.0.3; Red Hat Satellite 6.16–6.18 | upstream PR #75 (unmerged); rubygem-safemode 1.5.0-3.el8sat / 1.5.0-3.el9sat |
| [CVE-2026-128027](entries/2026/120000/CVE-2026-128027) | FrankenPHP | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | FrankenPHP images built before 2026-02-04 (< 1.1.11) | 1.1.11 |
| [CVE-2026-128014](entries/2026/120000/CVE-2026-128014) | FrankenPHP | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | FrankenPHP 1.13.1 (Brotli 1.2.0); all builds shipping Brotli < 1.2.1 | 1.13.2 (Brotli 1.2.1) |
| [CVE-2026-123753](entries/2026/120000/CVE-2026-123753) | Apache Axis2/Java | 3.1 9.1 (GHSA) | Apache Axis2/Java < 2.0.2 (PoC tested 2.0.1) | 2.0.2 |
| [CVE-2026-132825](entries/2026/130000/CVE-2026-132825) | Ruby | 3.1 7.4 (MITRE) | Ruby < 3.3.14; 3.4.0-< 3.4.13; 4.0.0-< 4.0.10 | 3.3.14 / 3.4.13 / 4.0.10 |
| [CVE-2026-133168](entries/2026/130000/CVE-2026-133168) | DCMTK | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | DCMTK 3.7.1 | 3.7.2 (patch pending; fix commit c22836c, no release tagged) |
| [CVE-2026-133243](entries/2026/130000/CVE-2026-133243) | node-soap | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | node-soap before 1.14.1 | 1.14.1 |
| [CVE-2026-71164](entries/2026/070000/CVE-2026-71164) | Helidon | 3.1 9.8 (Oracle) | Helidon 3.0.0-3.2.17 (Imperative Web Server) | 3.2.18 (Oracle CSPU Aug 2026) |
| [CVE-2026-133307](entries/2026/130000/CVE-2026-133307) | ClassiCube | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | ClassiCube before 1.4.0 | 1.4.0 |
| [CVE-2026-116499](entries/2026/110000/CVE-2026-116499) | Qiskit SDK | 3.1 8.4 (IBM) | Qiskit SDK v1.4.2-v2.6.2 | 2.6.2 (IBM patched release) |
| [CVE-2026-133254](entries/2026/130000/CVE-2026-133254) | IntelliJ IDEA | 3.1 8.3 (JetBrains) | IntelliJ IDEA before 2026.3, 2026.2.4 | 2026.3 / 2026.2.4 |
| [CVE-2026-130886](entries/2026/130000/CVE-2026-130886) | @fastify/reply-from | 3.1 8.2 (GHSA) | @fastify/reply-from 12.8.1-12.8.3 | 12.8.4 |
| [CVE-2026-92937](entries/2026/090000/CVE-2026-92937) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 3.11.6 | 3.11.7 |
| [CVE-2026-0881](entries/2026/000000/CVE-2026-0881) | Firefox | 3.1 10.0 (Mozilla) | Firefox <147, Thunderbird <147 | Firefox 147 / Thunderbird 147 (MFSA2026-01) |
| [CVE-2026-92940](entries/2026/090000/CVE-2026-92940) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 3.11.3-3.11.6 | 3.11.7 |
| [CVE-2026-92941](entries/2026/090000/CVE-2026-92941) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 3.11.3-<3.11.7 | 3.11.7 |
| [CVE-2026-92946](entries/2026/090000/CVE-2026-92946) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 before 3.11.7 | 3.11.7 |
| [CVE-2026-92947](entries/2026/090000/CVE-2026-92947) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 before 3.11.7 | 3.11.7 |
| [CVE-2026-92955](entries/2026/090000/CVE-2026-92955) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 before 3.11.8 | 3.11.8 |
| [CVE-2026-92956](entries/2026/090000/CVE-2026-92956) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 3.10.1-3.11.6 | 3.11.7 |
| [CVE-2026-92960](entries/2026/090000/CVE-2026-92960) | vm2 | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | vm2 before 3.11.6 | 3.11.6 |
| [CVE-2026-92953](entries/2026/090000/CVE-2026-92953) | vm2 | 3.1 10.0 (VulnCheck); 4.0 9.3 (VulnCheck) | vm2 3.11.0-3.11.7 | 3.11.8 |
| [CVE-2026-92948](entries/2026/090000/CVE-2026-92948) | vm2 | 3.1 9.9 (VulnCheck); 4.0 9.4 (VulnCheck) | vm2 3.9.6-3.11.6 | 3.11.7 |
| [CVE-2026-92951](entries/2026/090000/CVE-2026-92951) | vm2 | 3.1 9.9 (VulnCheck); 4.0 9.4 (VulnCheck) | vm2 before 3.11.7 | 3.11.7 |
| [CVE-2026-92957](entries/2026/090000/CVE-2026-92957) | vm2 | 3.1 9.9 (VulnCheck); 4.0 9.4 (VulnCheck) | vm2 through 3.11.6 | 3.11.7 |
| [CVE-2026-92944](entries/2026/090000/CVE-2026-92944) | vm2 | 3.1 9.8 (VulnCheck); 4.0 9.3 (VulnCheck) | vm2 3.10.2-3.11.6 | 3.11.7 |
| [CVE-2026-128138](entries/2026/120000/CVE-2026-128138) | NLTK | 3.1 9.8 (GitHub) | NLTK 3.10.3-<3.10.4 | 3.10.4 |
| [CVE-2026-92950](entries/2026/090000/CVE-2026-92950) | vm2 | 3.1 8.6 (VulnCheck); 4.0 9.3 (VulnCheck) | vm2 before 3.11.7 | 3.11.7 |
| [CVE-2026-92954](entries/2026/090000/CVE-2026-92954) | vm2 | 3.1 8.6 (VulnCheck); 4.0 9.2 (VulnCheck) | vm2 3.10.0-3.11.7 | 3.11.8 |
| [CVE-2026-92958](entries/2026/090000/CVE-2026-92958) | vm2 | 3.1 8.5 (VulnCheck); 4.0 8.4 (VulnCheck) | vm2 through 3.11.6 | 3.11.7 |
| [CVE-2026-92943](entries/2026/090000/CVE-2026-92943) | AWS IoT Device SDK for Python | 3.1 8.1 (AMZN); 4.0 9.2 (AMZN) | AWS IoT Device SDK for Python 1.5.3-1.6.0 | 1.6.1 |
| [CVE-2026-130235](entries/2026/130000/CVE-2026-130235) | Okta .NET SDK Abstractions | 3.1 8.7 (Okta) | Okta .NET SDK Abstractions 1.0.0-beta-4.0.7 | 4.0.8 |
| [CVE-2026-130179](entries/2026/130000/CVE-2026-130179) | Okta .NET SDK Abstractions | 3.1 8.5 (Okta) | Okta .NET SDK Abstractions 3.0.0-4.0.7 | 4.0.8 |
| [CVE-2026-61798](entries/2026/060000/CVE-2026-61798) | netty-incubator-codec-ohttp | 3.1 8.1 (GitHub) | netty-incubator-codec-ohttp <0.0.23.Final | 0.0.23.Final |
| [CVE-2026-130234](entries/2026/130000/CVE-2026-130234) | Okta Swift Management SDK | 3.1 8.0 (Okta) | Okta Swift Management SDK <0.1.1 | 0.1.1 |
| [CVE-2026-130756](entries/2026/130000/CVE-2026-130756) | pnpm exe | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | pnpm exe <10.34.8, 11.x <11.28.8 | 10.34.8 / 11.28.8 |
| [CVE-2019-25782](entries/2019/020000/CVE-2019-25782) | ThinkPHP | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | ThinkPHP 5.0.0-5.0.23 | 5.0.24 |
| [CVE-2012-20007](entries/2012/020000/CVE-2012-20007) | ThinkPHP | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | ThinkPHP 2.0-2.2 / 3.0 Lite | No known patch |
| [CVE-2026-83020](entries/2026/080000/CVE-2026-83020) | Oracle Platform Security for Java | 3.1 10 (Oracle) | Oracle Platform Security for Java 12.2.1.4.0 / 14.1.2.0.0 | September 2026 Critical Security Patch Update |
| [CVE-2026-82994](entries/2026/080000/CVE-2026-82994) | Oracle Platform Security for Java | 3.1 9.8 (Oracle) | Oracle Platform Security for Java 12.2.1.4.0 / 14.1.2.0.0 | September 2026 Critical Security Patch Update |
| [CVE-2026-82995](entries/2026/080000/CVE-2026-82995) | Oracle Platform Security for Java | 3.1 9.8 (Oracle) | Oracle Platform Security for Java 12.2.1.4.0 / 14.1.2.0.0 | September 2026 Critical Security Patch Update |
| [CVE-2026-91570](entries/2026/090000/CVE-2026-91570) | Oracle WebLogic Server | 3.1 9.8 (Oracle) | Oracle WebLogic Server 12.2.1.4.0 / 14.1.1.0.0 / 14.1.2.0.0 / 15.1.1.0.0 | November 2026 Critical Patch Update |
| [CVE-2026-91583](entries/2026/090000/CVE-2026-91583) | Oracle WebLogic Server | 3.1 9.8 (Oracle) | Oracle WebLogic Server 12.2.1.4.0 / 14.1.1.0.0 / 14.1.2.0.0 / 15.1.1.0.0 | November 2026 Critical Patch Update |
| [CVE-2026-91585](entries/2026/090000/CVE-2026-91585) | Oracle WebLogic Server | 3.1 9.8 (Oracle) | Oracle WebLogic Server 12.2.1.4.0 / 14.1.1.0.0 / 14.1.2.0.0 / 15.1.1.0.0 | November 2026 Critical Patch Update |
| [CVE-2026-103119](entries/2026/100000/CVE-2026-103119) | Apache Tomcat | 3.1 9.1 (NVD) | Apache Tomcat 11.0.0-M25 to 11.0.26 | 11.0.27 |
| [CVE-2026-133528](entries/2026/130000/CVE-2026-133528) | BeamNG.drive | 4.0 9.3 (VulnCheck); 3.1 8.6 (VulnCheck) | BeamNG.drive <0.40.6 | 0.40.6 |
| [CVE-2026-127064](entries/2026/120000/CVE-2026-127064) | @fastify/reply-from | 3.1 8.2 (OpenJSF) | @fastify/reply-from <12.8.4 | 12.8.4 |
| [CVE-2026-117659](entries/2026/110000/CVE-2026-117659) | InfoScan | 4.0 8.5 (CISA); 3.1 8.1 (CISA) | Dorsett Controls InfoScan <=1.45.0 | 1.46 |
| [CVE-2026-129496](entries/2026/120000/CVE-2026-129496) | PHP | 4.0 9.2 (PHP Group) | PHP 8.2 <8.2.36 / 8.3 <8.3.37 / 8.4 <8.4.28 / 8.5 <8.5.13 | 8.2.36 / 8.3.37 / 8.4.28 / 8.5.13 |
| [CVE-2026-129474](entries/2026/120000/CVE-2026-129474) | PHP | 4.0 9.2 (PHP Group) | PHP 8.5.0–<8.5.13 | 8.5.13 |
| [CVE-2026-126714](entries/2026/120000/CVE-2026-126714) | PHP | 4.0 9.2 (PHP Group) | PHP 8.2 <8.2.36 / 8.3 <8.3.37 / 8.4 <8.4.28 / 8.5 <8.5.13 | 8.2.36 / 8.3.37 / 8.4.28 / 8.5.13 |
| [CVE-2026-129289](entries/2026/120000/CVE-2026-129289) | PHP | 4.0 9.2 (PHP Group) | PHP 8.2 <=8.2.35 / 8.3 <=8.3.36 / 8.4 <=8.4.27 / 8.5 <=8.5.12 | 8.2.36 / 8.3.37 / 8.4.28 / 8.5.13 |
| [CVE-2026-133212](entries/2026/130000/CVE-2026-133212) | @fastify/reply-from | 3.1 9.0 (OpenJSF) | @fastify/reply-from before 12.9.1 | 12.9.1 |
| [CVE-2026-77355](entries/2026/070000/CVE-2026-77355) | isomorphic-git | 3.1 8.8 (GHSA) | isomorphic-git before 1.38.7 (Windows NTFS) | 1.38.7 |
| [CVE-2026-86017](entries/2026/080000/CVE-2026-86017) | isomorphic-git | 3.1 8.0 (GHSA) | isomorphic-git before 1.38.8 (cherry-pick symlink) | 1.38.8 |
| [CVE-2026-104711](entries/2026/100000/CVE-2026-104711) | Apache Struts | 3.1 9.8 (NVD); 3.1 8.1 (Apache) | 2.0.0-2.3.37, 2.5.0-2.5.33, 6.0.0-6.11.0, 7.0.0-7.3.0 | 6.12.0 (6.x), 7.4.0 (7.x) |
| [CVE-2026-133325](entries/2026/130000/CVE-2026-133325) | Apache Tomcat | 3.1 9.8 (NVD) | 11.0.28-11.0.29, 10.1.62, 9.0.124 |  |
| [CVE-2026-95517](entries/2026/090000/CVE-2026-95517) | Apache Tomcat | 3.1 9.1 (NVD) | 11.0.0-M1-11.0.27, 10.1.0-M1-10.1.61, 9.0.13-9.0.123 | 11.0.29, 10.1.62, 9.0.124 |
| [CVE-2026-124626](entries/2026/120000/CVE-2026-124626) | @fastify/express | 3.1 9.1 (NVD) | 4.0.5-4.0.9 | 4.0.10 |
| [CVE-2026-129504](entries/2026/120000/CVE-2026-129504) | @fastify/express | 3.1 9.1 (NVD) | 4.0.0-4.0.9 | 4.0.10 |
| [CVE-2026-133120](entries/2026/130000/CVE-2026-133120) | @fastify/express | 3.1 9.1 (NVD) | < 4.0.10 | 4.0.10 |
| [CVE-2026-133250](entries/2026/130000/CVE-2026-133250) | @fastify/middie | 3.1 9.1 (NVD) | <= 9.3.7 | 9.3.8 |
| [CVE-2026-133867](entries/2026/130000/CVE-2026-133867) | @fastify/express | 3.1 9.1 (NVD) | 4.0.7-4.0.9 | 4.0.10 |
| [CVE-2026-134814](entries/2026/130000/CVE-2026-134814) | binary-parser | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | binary-parser before 2.3.1 | 2.3.1 |
| [CVE-2026-134815](entries/2026/130000/CVE-2026-134815) | simple-git | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | simple-git before 4.1.0 | 4.1.0 |
| [CVE-2026-125396](entries/2026/120000/CVE-2026-125396) 📄 | Ghostscript | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | Ghostscript before 10.08.0 | 10.08.0 |
| [CVE-2026-129975](entries/2026/120000/CVE-2026-129975) | gpgme | 3.1 8.1 (Red Hat) | gpgme |  |
| [CVE-2026-119348](entries/2026/110000/CVE-2026-119348) | Next.js | 4.0 6.3 (GitHub) | Next.js <= 15.5.28 and 16.0.0-16.4.4 (self-hosted) | 15.5.29 / 16.4.5 |
| [CVE-2026-135736](entries/2026/130000/CVE-2026-135736) | FFmpeg | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | FFmpeg 4.4 before 9.1 | 9.1 |
| [CVE-2026-135743](entries/2026/130000/CVE-2026-135743) | FFmpeg | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | FFmpeg 4.3 before 9.1 | 9.1 |
| [CVE-2026-123886](entries/2026/120000/CVE-2026-123886) | Spring Data Elasticsearch | 3.1 8.8 (VMware) | Spring Data Elasticsearch versions before 2a5b65c | 2a5b65c |
| [CVE-2026-42290](entries/2026/040000/CVE-2026-42290) | protobufjs-cli | 3.1 7.8 (GitHub) | protobufjs-cli < 1.2.1 and < 2.0.2 | 1.2.1、2.0.2 |
| [CVE-2026-46595](entries/2026/040000/CVE-2026-46595) | golang.org/x/crypto/ssh | 3.1 10.0 (CISA-ADP) | golang.org/x/crypto < v0.52.0 | v0.52.0 |
| [CVE-2026-134824](entries/2026/130000/CVE-2026-134824) | nektos/act | 4.0 6.8 (VulnCheck) | nektos/act 0.2.92–0.2.97 | 0.2.98 |
| [CVE-2026-105803](entries/2026/100000/CVE-2026-105803) 📄 | Git LFS | 4.0 8.6 (GHSA) | Git LFS >= 1.3.0, <= 2.13.3 and >= 3.0.0, < 3.8.1 | 3.8.1 |
| [CVE-2026-134401](entries/2026/130000/CVE-2026-134401) 📄 | Google Chrome | 3.1 9.6 (CISA-ADP) | Google Chrome < 158.0.8127.88 | 158.0.8127.88 (Windows/Mac/Linux); Extended Stable 156.0.8078.114 |
| [CVE-2026-65320](entries/2026/060000/CVE-2026-65320) 📄 | fastcore | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | fastcore through 2.2.44 | unknown |
| [CVE-2026-136412](entries/2026/130000/CVE-2026-136412) 📄 | stream-lua-nginx-module | 4.0 9.2 (VulnCheck); 3.1 8.1 (GHSA) | stream-lua-nginx-module < 0.0.20rc4 | 0.0.20rc4 |
| [CVE-2026-33186](entries/2026/030000/CVE-2026-33186) 📄 | gRPC-Go | 3.1 9.1 (GHSA) | gRPC-Go before 1.79.3 | 1.79.3 |
| [CVE-2026-34486](entries/2026/030000/CVE-2026-34486) 📄 | Apache Tomcat | 3.1 7.5 (Apache) | 11.0.0-M1 to 11.0.20; 10.1.0-M1 to 10.1.53; 9.0.13 to 9.0.116 | 11.0.21; 10.1.54; 9.0.117 |
| [CVE-2026-66066](entries/2026/060000/CVE-2026-66066) 📄 | Ruby on Rails | 4.0 9.5 (GHSA) | Active Storage < 7.2.3.2; >= 8.0.0.beta1, < 8.0.5.1; >= 8.1.0.beta1, < 8.1.3.1 | 7.2.3.2; 8.0.5.1; 8.1.3.1 |
| [CVE-2026-77423](entries/2026/070000/CVE-2026-77423) 📄 | JLine3 | 3.1 7.5 (GHSA) | org.jline:jline-builtins >= 3.0.0, < 3.30.15; < 4.3.1 | 3.30.15 / 4.3.1 |
| [CVE-2026-118264](entries/2026/110000/CVE-2026-118264) 🔥 📄 | labstack Echo | 4.0 9.1 (GHSA) | Echo v4 >= 4.0.0, < 4.16.1；Echo v5 >= 5.0.0, < 5.4.1 | v4.16.1 / v5.4.1 |
| [CVE-2026-47892](entries/2026/040000/CVE-2026-47892) 🔥 📄 | Spring Framework（WebFlux） | 3.1 9.8 (GHSA) | Spring Framework 5.2.5.RELEASE–5.2.25.RELEASE、5.3.0–5.3.49、6.0.0–6.0.30、6.1.0–6.1.28、6.2.0–6.2.19、7.0.0–7.0.8 | 7.0.9（OSS）；5.2.26.RELEASE / 5.3.50 / 6.0.31 / 6.1.29 / 6.2.20（企業支援） |
| [CVE-2026-63471](entries/2026/060000/CVE-2026-63471) 🔥 📄 | fastapi-code-generator | 4.0 9.3 (GHSA) | fastapi-code-generator < 0.8.1 | 0.8.1 |
| [CVE-2026-84939](entries/2026/080000/CVE-2026-84939) 🔥 📄 | Apache FreeMarker | 3.1 9.1 (GHSA) | Apache FreeMarker 2.2.0–2.3.34 | 2.3.35 |
| [CVE-2026-137550](entries/2026/130000/CVE-2026-137550) | Frappe Framework | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Frappe Framework < 15.122.0；16.x < 16.50.0 | 15.122.0 / 16.50.0 |
| [CVE-2026-22683](entries/2026/020000/CVE-2026-22683) 📄 | Windmill | 3.1 8.8 (GHSA); 4.0 8.7 (VulnCheck) | Windmill 1.56.0 起，1.614.0 之前 | 1.615.0 |
| [CVE-2026-23696](entries/2026/020000/CVE-2026-23696) 📄 | Windmill | 3.1 9.9 (GHSA); 4.0 9.4 (VulnCheck) | Windmill CE 與 EE 1.276.0 起，1.603.2 之前 | 1.603.3 |
| [CVE-2026-29059](entries/2026/020000/CVE-2026-29059) 📄 | Windmill | 3.1 7.5 (NVD); 4.0 6.9 (GHSA) | Windmill < 1.603.3 | 1.603.3 |
| [CVE-2026-138154](entries/2026/130000/CVE-2026-138154) 📄 | POSTAL 2 | 4.0 9.3 (VulnCheck); 3.1 8.6 (GHSA) | POSTAL 2 build < 26810491（Windows，Steam Workshop 模組） | POSTAL 2 build 26810491 |
| [CVE-2026-101590](entries/2026/100000/CVE-2026-101590) 📄 | Helidon | 3.1 9.1 (Oracle) | Helidon 4.0.0–4.5.5 | October 2026 Critical Patch Update |
| [CVE-2026-104846](entries/2026/100000/CVE-2026-104846) 📄 | Seroval | 3.1 9.8 (GitHub) | Seroval 0.12.0–1.6.2 | 1.6.2（NVD 記錄稱此版本已修復） |
| [CVE-2026-110641](entries/2026/110000/CVE-2026-110641) 📄 | @runnerty/executor-decompress | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | @runnerty/executor-decompress through 3.1.1 | unknown |
| [CVE-2026-110879](entries/2026/110000/CVE-2026-110879) 📄 | jackson-databind | 3.1 9.8 (HeroDevs) | jackson-databind 2.10.0–<2.18.12 / 2.19.0–<2.21.8 / 2.22.0–<2.22.4 / 3.0.0–<3.1.8 / 3.2.0–<3.2.4 | 2.18.12 / 2.21.8 / 2.22.4 / 3.1.8 / 3.2.4 |
| [CVE-2026-112732](entries/2026/110000/CVE-2026-112732) 📄 | Microsoft Office Visio | 3.1 9.8 (Microsoft) | Microsoft Office Visio | unknown |
| [CVE-2026-118636](entries/2026/110000/CVE-2026-118636) 📄 | Apache MINA | 3.1 9.8 (Apache) | Apache MINA 3.0.0 分支（JavaNativeMessageDecoder） | 無修復；建議遷移至 MINA 2.2.x |
| [CVE-2026-120931](entries/2026/120000/CVE-2026-120931) 📄 | Google Chrome (Android) | 3.1 9.6 (Google) | Google Chrome on Android < 156.0.8078.47 | 156.0.8078.47 |
| [CVE-2026-59273](entries/2026/050000/CVE-2026-59273) | Spring Security | 3.1 9.8 (Spring) | Spring Security 7.1.0–7.1.2、7.0.0–7.0.8、6.5.0–6.5.12、6.4.0–6.4.19、5.8.0–5.8.28、5.7.26 及更早 | 7.1.3 / 7.0.9（OSS）；6.5.13、6.4.20、5.8.29、5.7.27（Enterprise Support Only） |
| [CVE-2026-18245](entries/2026/010000/CVE-2026-18245) 📄 | @aws-amplify/codegen-ui-react | 3.1 9.0 (Amazon); 3.1 8.8 (NVD); 4.0 6.4 (Amazon) | @aws-amplify/codegen-ui-react 2.20.6 之前版本 | 2.20.6 |
| [CVE-2010-3962](entries/2010/000000/CVE-2010-3962) | Internet Explorer | 3.1 8.1 (NVD) | Internet Explorer 6、7、8 | MS10-090 |
| [CVE-2012-4969](entries/2012/000000/CVE-2012-4969) 🔥 | Internet Explorer | 3.1 8.1 (NVD) | Internet Explorer 6–9 | MS12-063（2012-09-21） |
| [CVE-2020-6819](entries/2020/000000/CVE-2020-6819) 🔥 | Thunderbird／Firefox | 3.1 8.1 (NVD) | Thunderbird 68.7.0 之前、Firefox 74.0.1 之前、Firefox ESR 68.6.1 之前 | Thunderbird 68.7.0、Firefox 74.0.1、Firefox ESR 68.6.1 |
| [CVE-2020-6820](entries/2020/000000/CVE-2020-6820) 🔥 | Thunderbird／Firefox | 3.1 8.1 (NVD) | Thunderbird 68.7.0 之前、Firefox 74.0.1 之前、Firefox ESR 68.6.1 之前 | Thunderbird 68.7.0、Firefox 74.0.1、Firefox ESR 68.6.1 |
| [CVE-2022-26485](entries/2022/020000/CVE-2022-26485) 🔥 | Firefox／Thunderbird | 3.1 8.8 (NVD) | Firefox 97.0.2 之前、Firefox ESR 91.6.1 之前、Firefox for Android 97.3.0 之前、Thunderbird 91.6.2 之前 | Firefox 97.0.2、Firefox ESR 91.6.1、Firefox for Android 97.3.0、Thunderbird 91.6.2 |
| [CVE-2025-22224](entries/2025/020000/CVE-2025-22224) | VMware ESXi／Workstation | 3.1 9.3 (VMware) | VMware ESXi 7.0／8.0、Workstation 17.x、Cloud Foundation 5.x／4.5.x |  |
| [CVE-2025-6554](entries/2025/000000/CVE-2025-6554) | Google Chrome | 3.1 8.1 (NVD) | Google Chrome 138.0.7204.96 之前版本 | Chrome 138.0.7204.96 |
| [CVE-2026-58192](entries/2026/050000/CVE-2026-58192) 📄 | @appium/storage-plugin | 3.1 8.6 (GHSA); 3.1 10.0 (NVD) | @appium/storage-plugin 1.1.6 之前 | 1.1.6 |
| [CVE-2026-55107](entries/2026/050000/CVE-2026-55107) 📄 | Kobako | 3.1 10.0 (GitHub_M) | Kobako 0.1.0 至 0.9.1 之前 | 0.9.1 |
| [CVE-2026-111183](entries/2026/110000/CVE-2026-111183) 📄 | GStreamer | 3.0 9.8 (GitHub_M) | gst-plugins-good 1.28.6 之前 | 1.28.6 |
| [CVE-2026-63344](entries/2026/060000/CVE-2026-63344) 📄 | Refitter | 4.0 8.6 (GitHub_M) | Refitter 2.1.2 之前 | 2.1.2 |
| [CVE-2026-63345](entries/2026/060000/CVE-2026-63345) 📄 | Refitter | 4.0 8.6 (GitHub_M) | Refitter 2.1.2 之前 | 2.1.2 |
| [CVE-2026-63346](entries/2026/060000/CVE-2026-63346) 📄 | Refitter | 4.0 8.6 (GitHub_M) | Refitter 2.1.2 之前 | 2.1.2 |
| [CVE-2026-105802](entries/2026/100000/CVE-2026-105802) 📄 | Git LFS | 4.0 8.6 (GitHub_M) | Git LFS 0.6.0–3.8.0 | 3.8.1 |
| [CVE-2026-129125](entries/2026/120000/CVE-2026-129125) | C-Kermit | 3.1 8.1 (VulnCheck); 4.0 9.2 (VulnCheck) | C-Kermit 6.0.192 before 11.1.515 | 11.1.515 |
| [CVE-2026-54525](entries/2026/050000/CVE-2026-54525) | Markdown Preview Enhanced | 3.1 8.8 (GitHub_M) | Markdown Preview Enhanced < 0.8.28 | 0.8.28 |
| [CVE-2024-56799](entries/2024/050000/CVE-2024-56799) | simofa | 3.1 10.0 (GitHub_M) | simofa < 0.2.7 | 0.2.7 |
| [CVE-2026-69100](entries/2026/060000/CVE-2026-69100) 📄 | LAMP | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | LAMP ≤ 5.6.2 | commit 84b0c27 |
| [CVE-2026-71074](entries/2026/070000/CVE-2026-71074) 📄 | Oracle Helidon | 3.1 9.8 (Oracle) | Oracle Helidon 1.0.0–1.4.19、3.0.0–3.2.17 | unknown |
| [CVE-2026-137907](entries/2026/130000/CVE-2026-137907) | FFmpeg | 4.0 8.5 (AISLE); 3.1 7.8 (AISLE) | FFmpeg 3.0–< 8.1.3 | 8.1.3 |
| [CVE-2026-71152](entries/2026/070000/CVE-2026-71152) 📄 | Oracle Helidon | 3.1 9.8 (Oracle) | Oracle Helidon 3.0.0–3.2.17、4.0.0–4.4.1 | unknown |
| [CVE-2026-71155](entries/2026/070000/CVE-2026-71155) 📄 | Oracle Helidon | 3.1 8.5 (Oracle) | Oracle Helidon 3.0.0–3.2.17 | unknown |
| [CVE-2026-71166](entries/2026/070000/CVE-2026-71166) 📄 | Oracle Helidon | 3.1 9.4 (Oracle) | Oracle Helidon 3.0.0–3.2.17 | unknown |
| [CVE-2026-73256](entries/2026/070000/CVE-2026-73256) 📄 | Mongoose | 3.1 9.1 (GitHub_M) | Mongoose < 7.22 | 7.22 |
| [CVE-2026-73653](entries/2026/070000/CVE-2026-73653) 📄 | Vitest | 3.1 9.4 (GitHub_M) | Vitest Browser Mode < 3.2.7 / < 4.1.10 / < 5.0.0-beta.6 | 3.2.7 / 4.1.10 / 5.0.0-beta.6 |
| [CVE-2026-73841](entries/2026/070000/CVE-2026-73841) | openchoreo | 3.1 8.8 (NVD) | openchoreo < 1.1.6；1.2.0-m.1–< 1.2.3 | 1.1.6、1.2.3 |
| [CVE-2026-73842](entries/2026/070000/CVE-2026-73842) | openchoreo | 3.1 9.0 (NVD) | openchoreo < 1.0.3；1.1.0–< 1.1.3；1.2.0-rc.1–< 1.2.0-rc.2 | 1.0.3、1.1.3、1.2.0-rc.2 |
| [CVE-2026-73865](entries/2026/070000/CVE-2026-73865) | Helidon | 3.1 9.1 (NVD) | Helidon 3.0.0–3.2.17 |  |
| [CVE-2026-73866](entries/2026/070000/CVE-2026-73866) | Helidon | 3.1 9.1 (NVD) | Helidon 4.0.0–4.4.1 |  |
| [CVE-2026-73905](entries/2026/070000/CVE-2026-73905) | Helidon | 3.1 9.8 (NVD) | Helidon 4.0.0–4.4.1 |  |
| [CVE-2026-73912](entries/2026/070000/CVE-2026-73912) | Helidon | 3.1 9.8 (NVD) | Helidon 4.0.0–4.4.1 |  |
| [CVE-2026-73916](entries/2026/070000/CVE-2026-73916) | Helidon | 3.1 9.1 (NVD) | Helidon 3.0.0–3.2.17 |  |
| [CVE-2026-73917](entries/2026/070000/CVE-2026-73917) | Helidon | 3.1 9.1 (NVD) | Helidon 4.0.0–4.4.1 |  |
| [CVE-2026-73920](entries/2026/070000/CVE-2026-73920) | Helidon | 3.1 9.4 (NVD) | Helidon 4.0.0–4.4.1 |  |
| [CVE-2026-73921](entries/2026/070000/CVE-2026-73921) | Helidon | 3.1 9.8 (NVD) | Helidon 1.0.0–1.4.19 |  |
| [CVE-2026-73922](entries/2026/070000/CVE-2026-73922) | Helidon | 3.1 9.1 (NVD) | Helidon 1.0.0–1.4.18 |  |
| [CVE-2026-73924](entries/2026/070000/CVE-2026-73924) | Helidon | 3.1 9.1 (NVD) | Helidon 1.0.0–1.4.18 |  |
| [CVE-2026-73930](entries/2026/070000/CVE-2026-73930) | Helidon | 3.1 9.9 (NVD) | Helidon 3.0.0–3.2.19；4.0.0–4.5.2 |  |
| [CVE-2026-73939](entries/2026/070000/CVE-2026-73939) 📄 | Helidon | 3.1 8.6 (Oracle) | Helidon 3.0.0–3.2.19 |  |
| [CVE-2026-77087](entries/2026/070000/CVE-2026-77087) 📄 | paperclip | 4.0 9.4 (VulnCheck); 3.1 9.6 (VulnCheck) | paperclip 0.3.1 之前版本（default local_trusted 模式） | 0.3.1 |
| [CVE-2026-77230](entries/2026/070000/CVE-2026-77230) 📄 | Camunda 8 | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Camunda 8.8.0–8.8.47 之前、8.9.0–8.9.29 之前、8.10.0–8.10.10 之前、8.11.0-alpha1 | 8.8.47 / 8.9.29 / 8.10.10 |
| [CVE-2026-77649](entries/2026/070000/CVE-2026-77649) 🦠 📄 | internment | 3.1 9.8 (MITRE) | internment 0.8.7 | unknown |
| [CVE-2026-77650](entries/2026/070000/CVE-2026-77650) 🦠 📄 | append-only-vec (Rust crate) | 3.1 9.8 (MITRE) | append-only-vec 0.1.9 | unknown |
| [CVE-2026-77651](entries/2026/070000/CVE-2026-77651) 🦠 📄 | arrayref (Rust crate) | 3.1 9.8 (MITRE) | arrayref 0.3.10 | unknown |
| [CVE-2026-78376](entries/2026/070000/CVE-2026-78376) 📄 | WebKitGTK | 3.1 8.8 (Red Hat) | WebKitGTK（受影響版本見 Red Hat 通告 RHSA-2026:69098 等） | unknown |
| [CVE-2026-78675](entries/2026/070000/CVE-2026-78675) 📄 | GitPython | 4.0 8.6 (VulnCheck); 3.1 8.4 (VulnCheck); 3.1 7.8 (NVD) | GitPython 3.1.59 之前版本 | 3.1.59 |
| [CVE-2026-83379](entries/2026/080000/CVE-2026-83379) 📄 | Oracle WebLogic Server Proxy Plug-in | 3.1 8.7 (Oracle) | Oracle WebLogic Server Proxy Plug-in 12.2.1.4.0、14.1.1.0.0、14.1.2.0.0 | unknown |
| [CVE-2026-83399](entries/2026/080000/CVE-2026-83399) 📄 | Oracle WebLogic Server | 3.1 9.8 (Oracle) | Oracle WebLogic Server 12.2.1.4.0、14.1.1.0.0、14.1.2.0.0、15.1.1.0.0（Core 元件） | unknown |
| [CVE-2026-83831](entries/2026/080000/CVE-2026-83831) 📄 | Microsoft Edge (Chromium-based) | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium 核心，受影響版本見 MSRC） | unknown |
| [CVE-2026-85890](entries/2026/080000/CVE-2026-85890) 📄 | Microsoft Edge (Chromium-based) | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium 核心）154.0.4258.37 之前版本 | 154.0.4258.37 |
| [CVE-2026-85897](entries/2026/080000/CVE-2026-85897) 📄 | Microsoft Edge (Chromium-based) | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium 核心）154.0.4258.37 之前版本 | 154.0.4258.37 |
| [CVE-2026-86567](entries/2026/080000/CVE-2026-86567) 📄 | DPDK lib/vhost | 3.1 8.8 (Red Hat) | DPDK lib/vhost（VDUSE 處理器，IOTLB 失效時未使 vring 指標失效） | unknown |
| [CVE-2026-86848](entries/2026/080000/CVE-2026-86848) 📄 | DPDK lib/vhost | 3.1 8.8 (Red Hat) | DPDK lib/vhost vhost-crypto（間接描述符快照重複讀取客端描述符下一個索引） | unknown |
| [CVE-2026-87300](entries/2026/080000/CVE-2026-87300) 📄 | Oracle WebLogic Server Proxy Plug-in | 3.1 8.7 (Oracle) | Oracle WebLogic Server Proxy Plug-in 12.2.1.4.0、14.1.1.0.0、14.1.2.0.0（WebLogic Server Proxy Plug-In for Third-Party Web Servers） | unknown |
| [CVE-2026-87304](entries/2026/080000/CVE-2026-87304) 📄 | Oracle Outside In Technology | 3.1 8.6 (Oracle) | Oracle Outside In Technology 8.5.8（Outside In Core） | unknown |
| [CVE-2026-87310](entries/2026/080000/CVE-2026-87310) 📄 | Oracle JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | Oracle JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Database and Comm SEC） | unknown |
| [CVE-2026-87313](entries/2026/080000/CVE-2026-87313) 📄 | Oracle JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | Oracle JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Interoperability SEC） | unknown |
| [CVE-2026-91213](entries/2026/090000/CVE-2026-91213) 📄 | Oracle Business Process Management Suite | 3.1 8.8 (Oracle) | Oracle Business Process Management Suite 12.2.1.4.0、14.1.2.0.0（BPM Composer） | unknown |
| [CVE-2026-91214](entries/2026/090000/CVE-2026-91214) 📄 | Oracle SOA Suite | 3.1 9.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91215](entries/2026/090000/CVE-2026-91215) 📄 | Oracle SOA Suite | 3.1 8.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91216](entries/2026/090000/CVE-2026-91216) 📄 | Oracle SOA Suite | 3.1 10.0 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91218](entries/2026/090000/CVE-2026-91218) 📄 | Oracle SOA Suite | 3.1 9.6 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91220](entries/2026/090000/CVE-2026-91220) 📄 | Oracle Business Process Management Suite | 3.1 9.8 (Oracle) | Oracle Business Process Management Suite 12.2.1.4.0、14.1.2.0.0（Human Workflow） | unknown |
| [CVE-2026-91221](entries/2026/090000/CVE-2026-91221) 📄 | Oracle SOA Suite | 3.1 10.0 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91222](entries/2026/090000/CVE-2026-91222) 📄 | Oracle Business Process Management Suite | 3.1 9.9 (Oracle) | Oracle Business Process Management Suite 12.2.1.4.0、14.1.2.0.0（Human Workflow (11g+)） | unknown |
| [CVE-2026-91223](entries/2026/090000/CVE-2026-91223) 📄 | Oracle SOA Suite | 3.1 8.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91224](entries/2026/090000/CVE-2026-91224) 📄 | Oracle SOA Suite | 3.1 9.9 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91225](entries/2026/090000/CVE-2026-91225) 📄 | Oracle SOA Suite | 3.1 9.1 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Adapters） | unknown |
| [CVE-2026-91231](entries/2026/090000/CVE-2026-91231) 📄 | Oracle SOA Suite | 3.1 10.0 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Adapters） | unknown |
| [CVE-2026-91232](entries/2026/090000/CVE-2026-91232) 📄 | Oracle SOA Suite | 3.1 9.9 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91233](entries/2026/090000/CVE-2026-91233) 📄 | Oracle SOA Suite | 3.1 9.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Enterprise Scheduling System） | unknown |
| [CVE-2026-91234](entries/2026/090000/CVE-2026-91234) 📄 | Oracle SOA Suite | 3.1 9.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91235](entries/2026/090000/CVE-2026-91235) 📄 | Oracle SOA Suite | 3.1 9.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91236](entries/2026/090000/CVE-2026-91236) 📄 | Oracle SOA Suite | 3.1 9.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91239](entries/2026/090000/CVE-2026-91239) 📄 | Oracle SOA Suite | 3.1 8.8 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91243](entries/2026/090000/CVE-2026-91243) 📄 | Oracle Business Process Management Suite | 3.1 9.6 (Oracle) | Oracle Business Process Management Suite 12.2.1.4.0、14.1.2.0.0（Fabric Layer） | unknown |
| [CVE-2026-91250](entries/2026/090000/CVE-2026-91250) 📄 | Oracle SOA Suite | 3.1 9.9 (Oracle) | Oracle SOA Suite 12.2.1.4.0、14.1.2.0.0（Adapters） | unknown |
| [CVE-2026-87346](entries/2026/080000/CVE-2026-87346) 📄 | Oracle HTTP Server | 3.1 8.7 (Oracle) | Oracle HTTP Server 12.2.1.4.0、14.1.2.0.0（Oracle WebLogic Server Proxy Plug-in 元件） | unknown |
| [CVE-2026-87347](entries/2026/080000/CVE-2026-87347) 📄 | Oracle HTTP Server | 3.1 9.6 (Oracle) | Oracle HTTP Server 12.2.1.4.0、14.1.2.0.0（OSSL Module 元件） | unknown |
| [CVE-2026-87351](entries/2026/080000/CVE-2026-87351) 📄 | Oracle GoldenGate | 3.1 8.8 (Oracle) | Oracle GoldenGate 19.1.0.0.0–19.32.0.0.0、21.3–21.23、23.4–23.26.3.0.0（Admin Server Executable 元件） | unknown |
| [CVE-2026-87359](entries/2026/080000/CVE-2026-87359) 📄 | Oracle Service Bus | 3.1 8.8 (Oracle) | Oracle Service Bus 12.2.1.4.0、14.1.2.0.0（Core 元件） | unknown |
| [CVE-2026-87364](entries/2026/080000/CVE-2026-87364) 📄 | Oracle Service Bus | 3.1 8.8 (Oracle) | Oracle Service Bus 12.2.1.4.0、14.1.2.0.0（Core 元件） | unknown |
| [CVE-2026-87397](entries/2026/080000/CVE-2026-87397) 📄 | Oracle Outside In Technology | 3.1 8.8 (Oracle) | Oracle Outside In Technology 8.5.8（Outside In Core 元件） | unknown |
| [CVE-2026-87419](entries/2026/080000/CVE-2026-87419) 📄 | Oracle Service Bus | 3.1 8.8 (Oracle) | Oracle Service Bus 12.2.1.4.0、14.1.2.0.0（Core 元件） | unknown |
| [CVE-2026-87420](entries/2026/080000/CVE-2026-87420) 📄 | Oracle Service Bus | 3.1 8.8 (Oracle) | Oracle Service Bus 14.1.2.0.0（Core 元件） | unknown |
| [CVE-2026-88077](entries/2026/080000/CVE-2026-88077) 📄 | Microsoft Edge (Chromium-based) | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium 核心） | unknown |
| [CVE-2026-91211](entries/2026/090000/CVE-2026-91211) 📄 | Oracle Identity Manager Connector | 3.1 8.7 (Oracle) | Oracle Identity Manager Connector 12.2.1.4.0、14.1.2.1.0（Connectors and Connector Server 元件） | unknown |
| [CVE-2026-91259](entries/2026/090000/CVE-2026-91259) 📄 | Oracle Identity Manager | 3.1 8.8 (Oracle) | Oracle Identity Manager 12.2.1.4.0、14.1.2.1.0（OIM Legacy UI 元件） | unknown |
| [CVE-2026-91265](entries/2026/090000/CVE-2026-91265) 📄 | JD Edwards EnterpriseOne Tools | 3.1 9.1 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Enterprise Infrastructure SEC 元件） | unknown |
| [CVE-2026-91267](entries/2026/090000/CVE-2026-91267) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.6 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Interoperability SEC 元件） | unknown |
| [CVE-2026-91268](entries/2026/090000/CVE-2026-91268) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Web Runtime SEC 元件） | unknown |
| [CVE-2026-91270](entries/2026/090000/CVE-2026-91270) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Monitoring and Diagnostics SEC 元件） | unknown |
| [CVE-2026-91295](entries/2026/090000/CVE-2026-91295) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Enterprise Infrastructure SEC 元件） | unknown |
| [CVE-2026-91296](entries/2026/090000/CVE-2026-91296) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Enterprise Infrastructure SEC 元件） | unknown |
| [CVE-2026-91310](entries/2026/090000/CVE-2026-91310) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.5（Installation SEC 元件） | unknown |
| [CVE-2026-91323](entries/2026/090000/CVE-2026-91323) 📄 | Oracle WebLogic Server | 3.1 9.8 (Oracle) | Oracle WebLogic Server 12.2.1.4.0、14.1.1.0.0、14.1.2.0.0、15.1.1.0.0（Core 元件） | unknown |
| [CVE-2026-91326](entries/2026/090000/CVE-2026-91326) 📄 | JD Edwards EnterpriseOne Tools | 3.1 8.8 (Oracle) | JD Edwards EnterpriseOne Tools 9.2.0.0–9.2.26.4（Installation Security 元件） | unknown |
| [CVE-2026-91340](entries/2026/090000/CVE-2026-91340) 📄 | Oracle Outside In Technology | 3.1 8.8 (Oracle) | Oracle Outside In Technology 8.5.8（Outside In Clean Content SDK 元件） | unknown |
| [CVE-2026-91347](entries/2026/090000/CVE-2026-91347) 📄 | Oracle E-Business Suite iSupport | 3.1 8.5 (Oracle) | Oracle E-Business Suite iSupport 12.2.3–12.2.15（Service Requests 元件） | unknown |
| [CVE-2026-91354](entries/2026/090000/CVE-2026-91354) 📄 | Oracle Outside In Technology | 3.1 9.9 (Oracle) | Oracle Outside In Technology 8.5.8（Outside In Clean Content SDK 元件） | unknown |
| [CVE-2026-91407](entries/2026/090000/CVE-2026-91407) 📄 | Oracle Identity Manager | 3.1 8.8 (Oracle) | Oracle Identity Manager 12.2.1.4.0、14.1.2.1.0（REST WebServices 元件） | unknown |
| [CVE-2026-91408](entries/2026/090000/CVE-2026-91408) 📄 | Oracle Identity Manager | 3.1 9.8 (Oracle) | Oracle Identity Manager 12.2.1.4.0、14.1.2.1.0（End User Self Service 元件） | unknown |
| [CVE-2026-91437](entries/2026/090000/CVE-2026-91437) 📄 | Oracle Siebel CRM Deployment | 3.1 8.7 (Oracle) | Oracle Siebel CRM Deployment 17.0–26.9（Server Infrastructure 元件） | unknown |
| [CVE-2026-91442](entries/2026/090000/CVE-2026-91442) 📄 | Oracle Siebel CRM Deployment | 3.1 8.8 (Oracle) | Oracle Siebel CRM Deployment 17.0–26.9（Server Infrastructure 元件） | unknown |
| [CVE-2026-91478](entries/2026/090000/CVE-2026-91478) 📄 | Oracle PeopleSoft Enterprise SCM Strategic Sourcing | 3.1 8.8 (Oracle) | Oracle PeopleSoft Enterprise SCM Strategic Sourcing 9.2（Strategic Sourcing 元件） | unknown |
| [CVE-2026-91495](entries/2026/090000/CVE-2026-91495) 📄 | Oracle WebCenter Content | 3.1 9.8 (Oracle) | Oracle WebCenter Content 12.2.1.4.0、14.1.2.0.0（Content Server 元件） | unknown |
| [CVE-2026-91520](entries/2026/090000/CVE-2026-91520) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 8.8 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4（Product Quality Management 元件） | unknown |
| [CVE-2026-91521](entries/2026/090000/CVE-2026-91521) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 8.8 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4（Product Quality Management 元件） | unknown |
| [CVE-2026-91532](entries/2026/090000/CVE-2026-91532) 📄 | Oracle Applications Manager | 3.1 8.8 (Oracle) | Oracle E-Business Suite Applications Manager 12.2.3–12.2.15（Internal Operations 元件） | unknown |
| [CVE-2026-91534](entries/2026/090000/CVE-2026-91534) 📄 | Oracle Business Intelligence Enterprise Edition | 3.1 8.6 (Oracle) | Oracle Business Intelligence Enterprise Edition 8.2.0.0.0、12.2.1.4.0、26.01.0.0.0（Analytics Web General 元件） | unknown |
| [CVE-2026-91535](entries/2026/090000/CVE-2026-91535) 📄 | Oracle Business Intelligence Enterprise Edition | 3.1 8.8 (Oracle) | Oracle Business Intelligence Enterprise Edition 8.2.0.0.0、12.2.1.4.0、26.01.0.0.0（BI Search 元件） | unknown |
| [CVE-2026-91550](entries/2026/090000/CVE-2026-91550) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 8.8 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4（Product Quality Management 元件） | unknown |
| [CVE-2026-91610](entries/2026/090000/CVE-2026-91610) 📄 | Oracle REST Data Services | 3.1 8.8 (Oracle) | Oracle REST Data Services 24.2.0–26.2.2（General 元件） | unknown |
| [CVE-2026-91624](entries/2026/090000/CVE-2026-91624) 📄 | Oracle Agile Product Lifecycle Management for Process | 3.1 9.1 (Oracle) | Oracle Agile Product Lifecycle Management for Process 6.2.4（Product Quality Management 元件） | unknown |
| [CVE-2026-92817](entries/2026/090000/CVE-2026-92817) 📄 | Ignition | 4.0 8.7 (ICS-CERT); 3.1 8.8 (ICS-CERT) | Inductive Automation Ignition 8.1.0–8.1.54（Perspective 模組） | 8.1.55、8.3.9 |
| [CVE-2026-140097](entries/2026/140000/CVE-2026-140097) 🔥 📄 | Vite | 4.0 9.1 (GHSA) | Vite 4.0.0–6.4.5、7.0.0–7.3.7、8.0.0–8.1.6、8.2.0–8.2.4、8.3.0–8.3.6；vite-plus 1.5.1 之前版本（僅以 --host 或 server.host 明確暴露於網路的開發伺服器受影響） | Vite 6.4.6、7.3.8、8.1.7、8.2.5、8.3.7；vite-plus 1.5.1 |
| [CVE-2026-96192](entries/2026/090000/CVE-2026-96192) 📄 | Microsoft Edge for iOS | 3.1 8.8 (Microsoft) | Microsoft Edge for iOS 155.0.4283.45 之前版本 | 155.0.4283.45 |
| [CVE-2026-96198](entries/2026/090000/CVE-2026-96198) 📄 | Microsoft Edge | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium）154.0.4258.37 之前版本 | 154.0.4258.37 |
| [CVE-2026-96203](entries/2026/090000/CVE-2026-96203) 📄 | Microsoft Edge | 3.1 8.8 (Microsoft) | Microsoft Edge（Chromium）155.0.4283.45 之前版本 | 155.0.4283.45 |
| [CVE-2026-123270](entries/2026/120000/CVE-2026-123270) 📄 | Redpanda Connect | 3.1 9.8 (CERT/CC) | Redpanda Connect v4.39.0–v4.110.0（streams 模式預設組態，管理 API 綁 0.0.0.0:4195 且無認證） | v4.111.0（預設不再註冊 streams CRUD 端點；以 --bind-http 執行時仍可達） |
| [CVE-2026-137199](entries/2026/130000/CVE-2026-137199) 📄 | cross-spawn | 4.0 9.2 (GHSA) | cross-spawn 6.0.7 之前、7.1.0 之前版本（Windows 上經 cmd.exe 執行的批次檔） | 6.0.7、7.1.0 |
| [CVE-2025-55182](entries/2025/050000/CVE-2025-55182) 🔥 📄 | React Server Components | 3.1 10.0 (GHSA) | React Server Components 19.0.0、19.1.0、19.1.1、19.2.0（react-server-dom-webpack、react-server-dom-parcel、react-server-dom-turbopack） | 19.0.1、19.1.2、19.2.1 |
| [CVE-2026-124286](entries/2026/120000/CVE-2026-124286) 📄 | Erlang/OTP | 4.0 9.1 (Erlang CNA) | OTP 17.0 起至 27.3.4.14 / 28.5.0.9 / 29.0.3 之前（ssl 5.3.4 起至 11.2.12.10 / 11.6.0.8 / 11.7.3 之前） | OTP 27.3.4.14、28.5.0.9、29.0.3 |
| [CVE-2026-137504](entries/2026/130000/CVE-2026-137504) 📄 | actix-multipart | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | actix-multipart <0.8.7 | 0.8.7 |
| [CVE-2026-137510](entries/2026/130000/CVE-2026-137510) 📄 | Scriban | 4.0 8.7 (VulnCheck); 3.1 7.5 (VulnCheck) | Scriban / Scriban.Signed <7.6.0 | 7.6.0 |
| [CVE-2026-140004](entries/2026/140000/CVE-2026-140004) 📄 | websocket-driver | 3.1 9.1 (GHSA) | websocket-driver <0.8.0 | 0.8.0 |
| [CVE-2026-140016](entries/2026/140000/CVE-2026-140016) 📄 | websocket-driver-ruby | 3.1 9.1 (GHSA) | websocket-driver-ruby <0.9.0 | 0.9.0 |
| [CVE-2026-85393](entries/2026/080000/CVE-2026-85393) 📄 | node-forge | 4.0 8.7 (VulnCheck); 3.1 7.5 (GHSA) | node-forge <= 1.4.0 | 1.4.1 |
| [CVE-2026-140010](entries/2026/140000/CVE-2026-140010) 📄 | html-minifier-next | 4.0 8.7 (GHSA) | html-minifier-next <= 9.1.1；html-minifier >= 3.1.1, < 5.0.1 | 9.1.2（html-minifier-next）；5.0.1（html-minifier） |
| [CVE-2026-140095](entries/2026/140000/CVE-2026-140095) 📄 | semver | 4.0 8.7 (GHSA) | semver <= 3.1.2 | 3.1.3 |
| [CVE-2026-141341](entries/2026/140000/CVE-2026-141341) 📄 | Coconut | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | Coconut through 3.3.0 | 3.3.1 |
| [CVE-2026-59367](entries/2026/050000/CVE-2026-59367) 📄 | Spring LDAP (spring-ldap-test) | 3.1 9.4 (VMware) | Spring LDAP 4.1.0–4.1.2、4.0.0–4.0.6、3.3.0–3.3.9、3.2.0–3.2.19、2.4.6 及更早 | 4.1.3、4.0.7、3.3.10、3.2.20、2.4.7 |
| [CVE-2026-59411](entries/2026/050000/CVE-2026-59411) 📄 | Spring Boot | 3.1 9.1 (VMware) | Spring Boot 4.1.0–4.1.2、4.0.0–4.0.9、3.5.0–3.5.17 | 4.1.3、4.0.10、3.5.18 |
| [CVE-2026-59414](entries/2026/050000/CVE-2026-59414) 📄 | Spring Boot | 3.1 9.1 (VMware) | Spring Boot 4.1.0–4.1.2、4.0.0–4.0.9、3.5.0–3.5.17、3.0.0–3.4.18、2.7.35 及更早 | 4.1.3、4.0.10、3.5.18、3.4.19、2.7.36 |
| [CVE-2026-142096](entries/2026/140000/CVE-2026-142096) | Swoole | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | Swoole < 6.1.14；6.2.x < 6.2.7 | 6.1.14 / 6.2.7 |
| [CVE-2026-142097](entries/2026/140000/CVE-2026-142097) | Swoole | 4.0 8.8 (VulnCheck); 3.1 9.1 (VulnCheck) | Swoole < 6.1.14；6.2.x < 6.2.7 | 6.1.14 / 6.2.7 |
| [CVE-2026-124827](entries/2026/120000/CVE-2026-124827) 📄 | Django | 4.0 8.7 (Django); 3.1 8.8 (Django) | Django 6.1 < 6.1.4；6.0 < 6.0.11；5.2 < 5.2.20 | 6.1.4 / 6.0.11 / 5.2.20 |
| [CVE-2026-132092](entries/2026/130000/CVE-2026-132092) 📄 | Django | 4.0 9.3 (Django); 3.1 9.8 (Django) | Django 6.1 < 6.1.4；6.0 < 6.0.11；5.2 < 5.2.20 | 6.1.4 / 6.0.11 / 5.2.20 |
| [CVE-2026-142154](entries/2026/140000/CVE-2026-142154) | CodeIgniter4 | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | CodeIgniter4 < 4.7.5 | 4.7.5 |
| [CVE-2026-129959](entries/2026/120000/CVE-2026-129959) | Apache Karaf | 3.1 8.8 (Apache) | Apache Karaf < 4.4.13 / < 4.5.0（sftpEnabled=true，預設開啟） | 4.4.13 / 4.5.0 |
| [CVE-2026-103383](entries/2026/100000/CVE-2026-103383) 📄 | Eclipse MWE | 3.1 9.1 (134c704f-9b21-4f2e-91b3-4a467353bcc0) | Eclipse MWE through 2.27.0 | 2.28.0 |
| [CVE-2026-129784](entries/2026/120000/CVE-2026-129784) | httpx | 3.1 8.5 (JFrog) | httpx 1.9.0 | 1.9.1 |
| [CVE-2026-140008](entries/2026/140000/CVE-2026-140008) 📄 | minimatch | 4.0 8.7 (GHSA) | minimatch >= 11.0.0, <= 11.0.6 | 11.0.7 |
| [CVE-2026-121016](entries/2026/120000/CVE-2026-121016) | CODESYS Visualization | 4.0 8.6 (info@cert.vde.com); 3.1 8.8 (info@cert.vde.com) | CODESYS Visualization >= 3.0.0.0, < 4.11.0.0 | 4.11.0.0 |
| [CVE-2026-121017](entries/2026/120000/CVE-2026-121017) | CODESYS Visualization | 4.0 8.6 (info@cert.vde.com); 3.1 8.8 (info@cert.vde.com) | CODESYS Visualization >= 3.0.0.0, < 4.11.0.0 | 4.11.0.0 |
| [CVE-2026-121018](entries/2026/120000/CVE-2026-121018) | CODESYS Visualization | 4.0 8.6 (info@cert.vde.com); 3.1 8.8 (info@cert.vde.com) | CODESYS Visualization >= 3.0.0.0, < 4.11.0.0 | 4.11.0.0 |
| [CVE-2026-141353](entries/2026/140000/CVE-2026-141353) | NASA Trick Simulation Environment | 4.0 10.0 (security-advisories@github.com); 3.1 10.0 (security-advisories@github.com) | Trick Simulation Environment < 25.1.0 | 25.1.0 |
| [CVE-2026-133442](entries/2026/130000/CVE-2026-133442) | Hibernate ORM | 3.1 8.8 (psirt@us.ibm.com) | Hibernate ORM 7.0.0.Beta2–7.2.25.Final、7.3.0.CR1–7.4.16.Final、8.0.0.Alpha1–8.0.0.CR1 | 未載明（IBM 通告 node/7297919；緩解：升級，或在 7.x 關 hibernate.query.hql.json_functions_enabled，預設即 false） |
| [CVE-2026-65093](entries/2026/060000/CVE-2026-65093) | NVIDIA OpenShell | 3.1 9.9 (psirt@nvidia.com) | NVIDIA OpenShell for Linux（未載明版本範圍） | 未載明（見 NVIDIA 通告 5872） |
| [CVE-2026-142155](entries/2026/140000/CVE-2026-142155) | CodeIgniter4 | 3.1 9.8 (disclosure@vulncheck.com); 4.0 9.3 (disclosure@vulncheck.com) | CodeIgniter4 4.7.5 之前版本 | 4.7.5 |
| [CVE-2026-57510](entries/2026/050000/CVE-2026-57510) 📄 | SuperPlane | 3.1 8.8 (disclosure@vulncheck.com); 4.0 8.7 (disclosure@vulncheck.com) | SuperPlane 0.27.0 之前版本 | 0.27.0 |
| [CVE-2026-59335](entries/2026/050000/CVE-2026-59335) 📄 | VMware Identity Zone (UAA) | 3.1 8.7 (security@vmware.com) | VMware Identity Zone（未載明版本範圍，見 Cloud Foundry 通告） | 未載明（見 Cloud Foundry 通告） |
| [CVE-2026-59387](entries/2026/050000/CVE-2026-59387) 📄 | VMware Cloud Controller | 3.1 8.8 (security@vmware.com) | VMware Cloud Controller（未載明版本範圍，見 Cloud Foundry 通告） | 未載明（見 Cloud Foundry 通告） |
| [CVE-2026-64832](entries/2026/060000/CVE-2026-64832) 📄 | FFmpeg | 3.1 8.8 (disclosure@vulncheck.com); 4.0 8.7 (disclosure@vulncheck.com) | FFmpeg 4.4–8.1.2 | 未載明（見 FFmpeg 修復提交 4c62174） |
| [CVE-2026-79954](entries/2026/070000/CVE-2026-79954) 📄 | CryptoLib | 4.0 8.7 (Fluid Attacks) | CryptoLib 1.5.0 | commit 7400bb0（2026-09-22） |
| [CVE-2026-137456](entries/2026/130000/CVE-2026-137456) 📄 | FreeRDP | 3.1 9.8 (NVD); 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | FreeRDP < 3.33.0 | 3.33.0 |
| [CVE-2026-144446](entries/2026/140000/CVE-2026-144446) 📄 | bitproto | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | bitproto < 1.3.3 | 1.3.3 |
| [CVE-2026-144447](entries/2026/140000/CVE-2026-144447) 📄 | MassCube | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | MassCube < 1.2.23 | 1.2.23 |
| [CVE-2026-144448](entries/2026/140000/CVE-2026-144448) 📄 | Cell-ACDC | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | Cell-ACDC ≤ 1.9.0 | commit bd77970 |
| [CVE-2026-144449](entries/2026/140000/CVE-2026-144449) 📄 | EKO | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | NNPDF EKO ≤ 0.15.8 | commit 1f70df9 |
| [CVE-2026-144450](entries/2026/140000/CVE-2026-144450) 📄 | galpy | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | galpy ≤ 1.12.2 | commit 77ccfd5 |
| [CVE-2026-144451](entries/2026/140000/CVE-2026-144451) 📄 | VIP | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | VIP (vip-hci) ≤ 2.1.2 | commit a2665bc |
| [CVE-2026-144499](entries/2026/140000/CVE-2026-144499) 📄 | ASN1SCC | 4.0 9.2 (AISLE); 3.1 8.1 (AISLE) | ASN1SCC < 4.7.0.1 | 4.7.0.1 |
| [CVE-2026-144500](entries/2026/140000/CVE-2026-144500) 📄 | ASN1SCC | 4.0 9.2 (AISLE); 3.1 8.1 (AISLE) | ASN1SCC < 4.7.0.1 | 4.7.0.1 |
| [CVE-2026-62870](entries/2026/060000/CVE-2026-62870) 📄 | Microsoft Office Excel | 3.1 8.8 (Microsoft) | Microsoft Office Excel | Microsoft 已發布安全性更新（見 MSRC） |
| [CVE-2026-65908](entries/2026/060000/CVE-2026-65908) 📄 | JetBrains PyCharm | 3.1 8.6 (JetBrains) | JetBrains PyCharm < 2026.1.4、2026.2 之前版本 | 2026.1.4 |
| [CVE-2026-75521](entries/2026/070000/CVE-2026-75521) 📄 | Miren Runtime | 4.0 10.0 (GHSA) | Miren Runtime 0.11.1 之前版本 | 0.11.1 |
| [CVE-2026-92027](entries/2026/090000/CVE-2026-92027) 📄 | Mozilla Firefox | 3.1 8.8 (Mozilla) | Firefox 156 之前、Firefox ESR 115.41／140.16／153.3 之前、Tor Browser 15.0.22 及之前版本 | Firefox 156、Firefox ESR 115.41／140.16／153.3、Tor Browser 15.0.23 |
| [CVE-2026-144588](entries/2026/140000/CVE-2026-144588) 📄 | turbo-graph | 4.0 8.6 (VulnCheck); 3.1 8.1 (VulnCheck) | turbo-graph 2.8.9–3.0.0 之前版本（@yeger/turbo-graph） | 3.0.0 |
| [CVE-2026-144579](entries/2026/140000/CVE-2026-144579) 📄 | curl_cffi | 4.0 9.2 (VulnCheck); 3.1 8.6 (VulnCheck) | curl_cffi 0.15.0–0.17.0 | 尚無修復資訊 |
| [CVE-2026-145173](entries/2026/140000/CVE-2026-145173) 📄 | radare2 | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | 6.1.6 至 6.2.6 | 待發佈（修復 commit e7cd9b81） |
| [CVE-2026-127148](entries/2026/120000/CVE-2026-127148) 📄 | CODESYS Control | 3.1 9.8 (CERT@VDE); 4.0 9.3 (CERT@VDE) | CODESYS Control <3.5.22.50（3.x 產品線）；<4.24.0.0（4.x 產品線） | 3.5.22.50（3.x）；4.24.0.0（4.x，2026 年 12 月計畫發布） |
| [CVE-2026-145360](entries/2026/140000/CVE-2026-145360) 📄 | bb-browser | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | bb-browser 0.12.0–0.14.2 | 未確認（截至 2026-12-05 尚無修復版本） |
| [CVE-2026-144233](entries/2026/140000/CVE-2026-144233) 📄 | RabbitMQ | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | 4.2.9 至 4.2.13 之前；4.3.3 至 4.3.8 之前；4.4.0 至 4.4.1 之前 | 4.2.13；4.3.8；4.4.1 |
| [CVE-2026-145650](entries/2026/140000/CVE-2026-145650) 📄 | pnpm | 3.1 10.0 (VulnCheck); 4.0 10.0 (VulnCheck) | 12.0.0–12.9.x | 12.10.0 |
| [CVE-2026-145796](entries/2026/140000/CVE-2026-145796) 📄 | Lcapy | 3.1 7.8 (disclosure@vulncheck.com); 4.0 8.5 (disclosure@vulncheck.com) | Lcapy 1.26 及之前版本 | 未發版（修復 PR |
| [CVE-2026-145801](entries/2026/140000/CVE-2026-145801) 📄 | gensio | 3.1 8.2 (disclosure@vulncheck.com); 4.0 8.8 (disclosure@vulncheck.com) | 2.1.2 至 2.8.15；3.0.0 至 3.0.5 之前 | 3.0.5 |
| [CVE-2026-125742](entries/2026/120000/CVE-2026-125742) 📄 | 7-Zip | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | < 26.06 | 26.06 |
| [CVE-2026-146705](entries/2026/140000/CVE-2026-146705) 📄 | basesec | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | before 0.2.1 | 0.2.1 |
| [CVE-2026-144223](entries/2026/140000/CVE-2026-144223) | Autodesk Fusion | 3.1 8.6 (Autodesk) | Autodesk Fusion（內嵌 WebView 除錯介面） | unknown |
| [CVE-2026-33453](entries/2026/030000/CVE-2026-33453) | Apache Camel | 3.1 10.0 (GHSA) | Camel 4.14.0–4.14.5、4.15.0–4.18.0 | 4.14.6 / 4.18.1 / 4.19.0 |
| [CVE-2026-142748](entries/2026/140000/CVE-2026-142748) 🔥 📄 | .NET Framework (ASP.NET) | 3.1 9.8 (NVD) | .NET Framework 3.5、4.6.2–4.8.1（classic ASP.NET on IIS；Windows Server 2012–2025） | 2026-12-08 .NET Framework 安全性更新（須重啟；Server 2012 無修復版） |
| [CVE-2026-85282](entries/2026/080000/CVE-2026-85282) 📄 | enclave-vm | 3.1 10.0 (GHSA) | enclave-vm < 2.15.0 | 2.15.0 |
| [CVE-2026-85283](entries/2026/080000/CVE-2026-85283) 📄 | enclave-vm | 3.1 10.0 (GHSA) | enclave-vm < 2.15.0 | 2.15.0 |
| [CVE-2026-103934](entries/2026/100000/CVE-2026-103934) 📄 | @enclave-vm/core | 4.0 10.0 (GHSA) | @enclave-vm/core <= 2.15.0 | 2.15.1 |
| [CVE-2026-135499](entries/2026/130000/CVE-2026-135499) 📄 | jsonpath-plus | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | jsonpath-plus < 11.0.1 | 11.0.1 |
| [CVE-2026-149029](entries/2026/140000/CVE-2026-149029) 📄 | Goat Simulator | 4.0 9.3 (VulnCheck); 3.1 8.6 (VulnCheck) | Goat Simulator through build 1629888 on Windows |  |
| [CVE-2026-77402](entries/2026/070000/CVE-2026-77402) 📄 | Spiral Framework | 3.1 9.8 (GHSA) | Spiral Framework < 3.13.1；3.14.0–< 3.17.1（spiral/session 同範圍） | 3.13.1 / 3.17.1 |
| [CVE-2026-128875](entries/2026/120000/CVE-2026-128875) 📄 | Erlang/OTP (erts inet_drv) | 4.0 9.2 (ERLEF) | OTP 26.2.5.3–27.0, 27.1–27.3.4.21, 28.0–28.5.0.10, 29.0–29.2 (erts 14.2.5.3–15.0, 15.1–15.2.7.16, 16.0–16.4.0.9, 17.0–17.1.3) | OTP 27.0 / 27.3.4.21 / 28.5.0.10 / 29.2 |
| [CVE-2026-149205](entries/2026/140000/CVE-2026-149205) 📄 | numcodecs | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | numcodecs 0.1.0 before 0.15.2, 0.16.0 before 0.16.6, 0.17.0 before 0.17.1 | 0.15.2 / 0.16.6 / 0.17.1 |
| [CVE-2026-149991](entries/2026/140000/CVE-2026-149991) 📄 | Ocelot | 4.0 9.3 (VulnCheck); 3.1 9.1 (VulnCheck) | Ocelot through 25.0.3 | unknown |
| [CVE-2026-18407](entries/2026/010000/CVE-2026-18407) 📄 | node-wkhtmltopdf | 4.0 9.3 (Fluid Attacks) | node-wkhtmltopdf 0.3.0 through 0.4.0 |  |
| [CVE-2026-144982](entries/2026/140000/CVE-2026-144982) 📄 | Mint | 4.0 9.1 (EEF) | mint >= 0.1.0, < 1.12.0 (clients whose trust store contains an end-entity certificate) | 1.12.0 |
| [GHSA-42qq-v8qw-r2xv](entries/ghsa/GHSA-42qq-v8qw-r2xv) 🦠 📄 | dsh-blender-hud (npm) | unknown | dsh-blender-hud = 0.1.0、0.1.1 | 無修復版 |
| [GHSA-4vhx-6c2m-55hv](entries/ghsa/GHSA-4vhx-6c2m-55hv) 🦠 📄 | @piezas/mock-win32-x64 (npm) | unknown | @piezas/mock-win32-x64 = 0.1.0 | 無修復版 |
| [GHSA-j4mf-g8g4-5rjq](entries/ghsa/GHSA-j4mf-g8g4-5rjq) 🦠 📄 | argus-fim (PyPI) | unknown | argus-fim = 1.1.0、1.2.0、1.3.0 | 無修復版 |
| [GHSA-xvpp-4q24-p64r](entries/ghsa/GHSA-xvpp-4q24-p64r) 🦠 📄 | @yoonseoklee/lac (npm) | unknown | @yoonseoklee/lac = 1.4.2 | 無修復版 |
| [GHSA-76h5-c8qf-952r](entries/ghsa/GHSA-76h5-c8qf-952r) 🦠 📄 | @undefineds.co/xpod-darwin-arm64 (npm) | unknown | @undefineds.co/xpod-darwin-arm64 = 0.4.38 | 無修復版 |
| [GHSA-2h6m-rrhg-cvvf](entries/ghsa/GHSA-2h6m-rrhg-cvvf) 🦠 📄 | lib-python-v1-1 (PyPI) | unknown | lib-python-v1-1 = 1.1.0 | 無修復版 |
| [GHSA-74rj-pf8x-frv3](entries/ghsa/GHSA-74rj-pf8x-frv3) 🦠 📄 | @ttsc/graph-darwin-arm64 (npm) | unknown | @ttsc/graph-darwin-arm64 = 0.39.8 | 無修復版 |
| [GHSA-347q-j6h8-g3hw](entries/ghsa/GHSA-347q-j6h8-g3hw) 🦠 📄 | liobc-ug-afayafuyig (npm) | unknown | liobc-ug-afayafuyig = 1.1.4 | 無修復版 |
| [GHSA-39qq-m3wr-j8qv](entries/ghsa/GHSA-39qq-m3wr-j8qv) 🦠 📄 | @avi2dg/subquo-darwin-arm64 (npm) | unknown | @avi2dg/subquo-darwin-arm64 = 0.2.1 | 無修復版 |
| [GHSA-43wm-q9mp-xc73](entries/ghsa/GHSA-43wm-q9mp-xc73) 🦠 📄 | ing-feat-itsme-oidc-authentication (npm) | unknown | ing-feat-itsme-oidc-authentication = 0.0.0-stage | 無修復版 |
| [GHSA-4mgc-wjxw-v5ph](entries/ghsa/GHSA-4mgc-wjxw-v5ph) 🦠 📄 | libc-ubg-atag (npm) | unknown | libc-ubg-atag = 1.1.4 | 無修復版 |
| [GHSA-5chq-6c9c-j7pc](entries/ghsa/GHSA-5chq-6c9c-j7pc) 🦠 📄 | thinuzbaileys (npm) | unknown | thinuzbaileys = 0.0.0-stage | 無修復版 |
| [GHSA-5wpq-gm9f-c4j5](entries/ghsa/GHSA-5wpq-gm9f-c4j5) 🦠 📄 | liobc-ug-agfiag (npm) | unknown | liobc-ug-agfiag = 1.1.4 | 無修復版 |
| [GHSA-7rrw-w9v2-cchh](entries/ghsa/GHSA-7rrw-w9v2-cchh) 🦠 📄 | recurring_tasks (rubygems) | unknown | recurring_tasks = 0.1.0 | 無修復版 |
| [GHSA-8hj4-pp6g-jrj2](entries/ghsa/GHSA-8hj4-pp6g-jrj2) 🦠 📄 | @dyyxyzz/baileys-mod (npm) | unknown | @dyyxyzz/baileys-mod >= 0 | 無修復版 |
| [GHSA-8mqv-6xx9-23jf](entries/ghsa/GHSA-8mqv-6xx9-23jf) 🦠 📄 | redmine_custom_workflows (rubygems) | unknown | redmine_custom_workflows = 0.1.0 | 無修復版 |
| [GHSA-8rvr-83wp-c889](entries/ghsa/GHSA-8rvr-83wp-c889) 🦠 📄 | redmine_datetime_field (rubygems) | unknown | redmine_datetime_field = 0.1.0 | 無修復版 |
| [GHSA-c6v2-r6gf-p6mw](entries/ghsa/GHSA-c6v2-r6gf-p6mw) 🦠 📄 | liamwilson (npm) | unknown | liamwilson = 1.0.0 | 無修復版 |
| [GHSA-fpgq-99rm-fpv2](entries/ghsa/GHSA-fpgq-99rm-fpv2) 🦠 📄 | itm-dashboard (npm) | unknown | itm-dashboard = 0.0.0-stage | 無修復版 |
| [GHSA-fpq2-6p78-rcmg](entries/ghsa/GHSA-fpq2-6p78-rcmg) 🦠 📄 | libc-ubg-atafuificafaffaig (npm) | unknown | libc-ubg-atafuificafaffaig = 1.1.4 | 無修復版 |
| [GHSA-gr4g-6ppf-fw2j](entries/ghsa/GHSA-gr4g-6ppf-fw2j) 🦠 📄 | ecto-probe-x7q (npm) | unknown | ecto-probe-x7q = 0.0.0-stage | 無修復版 |
| [GHSA-h8jp-6348-c85r](entries/ghsa/GHSA-h8jp-6348-c85r) 🦠 📄 | @robihostingid/baileys (npm) | unknown | @robihostingid/baileys = 8.0.8 | 無修復版 |
| [GHSA-hm53-rvc9-5q26](entries/ghsa/GHSA-hm53-rvc9-5q26) 🦠 📄 | redmica_s3 (rubygems) | unknown | redmica_s3 = 0.1.0 | 無修復版 |
| [GHSA-hv67-f55f-3332](entries/ghsa/GHSA-hv67-f55f-3332) 🦠 📄 | libc-ubg-atafuaig (npm) | unknown | libc-ubg-atafuaig = 1.1.4 | 無修復版 |
| [GHSA-jjq4-g8r6-m6cg](entries/ghsa/GHSA-jjq4-g8r6-m6cg) 🦠 📄 | redmine_omniauth_google (rubygems) | unknown | redmine_omniauth_google = 0.1.0 | 無修復版 |
| [GHSA-jpg7-8xc8-4j37](entries/ghsa/GHSA-jpg7-8xc8-4j37) 🦠 📄 | reycode-baileys (npm) | unknown | reycode-baileys = 0.0.0-stage | 無修復版 |
| [GHSA-jq88-3q69-4v6q](entries/ghsa/GHSA-jq88-3q69-4v6q) 🦠 📄 | tillo (rubygems) | unknown | tillo = 99.0.0 | 無修復版 |
| [GHSA-p7hw-whq9-gg28](entries/ghsa/GHSA-p7hw-whq9-gg28) 🦠 📄 | imap_authenticate (rubygems) | unknown | imap_authenticate = 0.1.0 | 無修復版 |
| [GHSA-pmv3-h4p4-3g37](entries/ghsa/GHSA-pmv3-h4p4-3g37) 🦠 📄 | bilderlings (rubygems) | unknown | bilderlings = 0.1.0 | 無修復版 |
| [GHSA-w885-95cv-5gh4](entries/ghsa/GHSA-w885-95cv-5gh4) 🦠 📄 | @dyyxyzz/baileys (npm) | unknown | @dyyxyzz/baileys >= 0 | 無修復版 |
| [GHSA-wjvp-4xc4-2h5w](entries/ghsa/GHSA-wjvp-4xc4-2h5w) 🦠 📄 | redmine_slack (rubygems) | unknown | redmine_slack = 0.1.0 | 無修復版 |
| [GHSA-x47w-pcwp-j3ff](entries/ghsa/GHSA-x47w-pcwp-j3ff) 🦠 📄 | @rizzxdc/libsignal (npm) | unknown | @rizzxdc/libsignal >= 0 | 無修復版 |
| [GHSA-x9cr-x6xr-hvrp](entries/ghsa/GHSA-x9cr-x6xr-hvrp) 🦠 📄 | @whatsappbot/baileys (npm) | unknown | @whatsappbot/baileys = 1.0.0 | 無修復版 |
| [GHSA-xr53-m4f4-3446](entries/ghsa/GHSA-xr53-m4f4-3446) 🦠 📄 | @rizzxdc/baileys (npm) | unknown | @rizzxdc/baileys >= 0 | 無修復版 |
| [GHSA-xrmq-fjjj-phvf](entries/ghsa/GHSA-xrmq-fjjj-phvf) 🦠 📄 | @dyyxyzz/libsignal-dyysilence (npm) | unknown | @dyyxyzz/libsignal-dyysilence >= 0 | 無修復版 |
| [GHSA-xv64-x48r-66cf](entries/ghsa/GHSA-xv64-x48r-66cf) 🦠 📄 | bilderlingspay (rubygems) | unknown | bilderlingspay = 0.1.0 | 無修復版 |
| [GHSA-35x7-6f5p-949f](entries/ghsa/GHSA-35x7-6f5p-949f) 🦠 📄 | liamharris (npm) | unknown | liamharris = 1.0.0 | 無修復版 |
| [GHSA-5x2f-2vr8-542m](entries/ghsa/GHSA-5x2f-2vr8-542m) 🦠 📄 | native-hello-plugin (npm) | unknown | native-hello-plugin = 1.0.0, native-hello-plugin = 1.1.0, native-hello-plugin = 1.2.0 | 無修復版 |
| [GHSA-6h4f-44fc-hwxw](entries/ghsa/GHSA-6h4f-44fc-hwxw) 🦠 📄 | liamthomas (npm) | unknown | liamthomas = 1.0.0 | 無修復版 |
| [GHSA-9jw4-3q5g-h92r](entries/ghsa/GHSA-9jw4-3q5g-h92r) 🦠 📄 | lexiokan (npm) | unknown | lexiokan = 1.0.0 | 無修復版 |
| [GHSA-gmqg-mvmh-m6j3](entries/ghsa/GHSA-gmqg-mvmh-m6j3) 🦠 📄 | plasmite (npm) | unknown | plasmite = 2.0.3 | 無修復版 |
| [GHSA-mv9v-w9vx-g3jg](entries/ghsa/GHSA-mv9v-w9vx-g3jg) 🦠 📄 | leticiacosta (npm) | unknown | leticiacosta = 1.0.0 | 無修復版 |
| [GHSA-rmfj-8v3r-h2fc](entries/ghsa/GHSA-rmfj-8v3r-h2fc) 🦠 📄 | panrouter-admin (npm) | unknown | panrouter-admin = 5.0.0 | 無修復版 |
| [GHSA-rr7x-2gg5-2g7v](entries/ghsa/GHSA-rr7x-2gg5-2g7v) 🦠 📄 | @disjukr/execute (npm) | unknown | @disjukr/execute = 0.1.11 | 無修復版 |
| [GHSA-4rm8-c2c7-2qhv](entries/ghsa/GHSA-4rm8-c2c7-2qhv) 🦠 📄 | dsh-pcwork (npm) | unknown | dsh-pcwork = 0.3.0 | 無修復版 |
| [GHSA-jp6r-x9hv-7fv3](entries/ghsa/GHSA-jp6r-x9hv-7fv3) 🦠 📄 | hsight (npm) | unknown | hsight = 0.1.1 | 無修復版 |
| [GHSA-9cc8-9758-9h2g](entries/ghsa/GHSA-9cc8-9758-9h2g) 🦠 📄 | pairtty-darwin-arm64 (npm) | unknown | pairtty-darwin-arm64 = 0.2.1 | 無修復版 |
| [GHSA-fr4c-g78m-cgf2](entries/ghsa/GHSA-fr4c-g78m-cgf2) 🦠 📄 | @threadedstack/wmd-darwin-arm64 (npm) | unknown | @threadedstack/wmd-darwin-arm64 = 0.1.135 / = 0.1.117 / = 0.1.113 | 無修復版 |
| [GHSA-3vxg-r4wc-jp5x](entries/ghsa/GHSA-3vxg-r4wc-jp5x) 🦠 📄 | @deveco-test/deveco-code-darwin-arm64 (npm) | unknown | @deveco-test/deveco-code-darwin-arm64 = 0.0.0-daily-20261214 | 無修復版 |
| [GHSA-77xg-2hc8-c9pq](entries/ghsa/GHSA-77xg-2hc8-c9pq) 🦠 📄 | @acidify/yogurt-darwin-arm64 (npm) | unknown | @acidify/yogurt-darwin-arm64 = 0.1.0-dev.277 | 無修復版 |
| [GHSA-pq2f-894x-m46c](entries/ghsa/GHSA-pq2f-894x-m46c) 🦠 📄 | @mightybot/chief-darwin-arm64 (npm) | unknown | @mightybot/chief-darwin-arm64 = 0.3.9-rc.2 | 無修復版 |
| [GHSA-w463-4672-x897](entries/ghsa/GHSA-w463-4672-x897) 🦠 📄 | @appthreat/parsa-darwin-x64 (npm) | unknown | @appthreat/parsa-darwin-x64 = 2.0.3 | 無修復版 |
| [GHSA-mcrx-f8qh-m42q](entries/ghsa/GHSA-mcrx-f8qh-m42q) 🦠 📄 | lib-python-v1-7 (PyPI) | unknown | lib-python-v1-7 = 1.7.1 | 無修復版 |
| [GHSA-phf2-q8v7-954q](entries/ghsa/GHSA-phf2-q8v7-954q) 🦠 📄 | miloco (PyPI) | unknown | miloco = 99.0.0 | 無修復版 |
| [GHSA-3g2f-6qvx-69ww](entries/ghsa/GHSA-3g2f-6qvx-69ww) 🦠 📄 | ravi.bot (npm) | unknown | ravi.bot = 3.261213.12 | 無修復版 |
| [GHSA-ff67-9mcm-2ffq](entries/ghsa/GHSA-ff67-9mcm-2ffq) 🦠 📄 | @dcl-regenesislabs/bevy-headless-server-darwin-x64 (npm) | unknown | @dcl-regenesislabs/bevy-headless-server-darwin-x64 = 0.1.0-49136094955.commit-93b7eef / = 0.1.0-49156024318.commit-b9e6273 | 無修復版 |
| [GHSA-mmmc-mf7w-pmrp](entries/ghsa/GHSA-mmmc-mf7w-pmrp) 🦠 📄 | @imferno/darwin-x64 (npm) | unknown | @imferno/darwin-x64 = 4.0.0-beta.b1fea0f8 | 無修復版 |
| [GHSA-4qgc-vfxv-5j39](entries/ghsa/GHSA-4qgc-vfxv-5j39) 🦠 📄 | log-input (npm) | unknown | log-input = 1.0.0／= 1.0.1／= 1.0.2／= 1.0.3／= 1.0.4／= 1.0.5／= 1.0.6／= 1.0.7 | 無修復版 |
| [GHSA-94mp-2mqg-wrmj](entries/ghsa/GHSA-94mp-2mqg-wrmj) 🦠 📄 | @rizzkezi/baileys (npm) | unknown | @rizzkezi/baileys = 3.3.10 | 無修復版 |
| [GHSA-f5h8-8pg7-gh86](entries/ghsa/GHSA-f5h8-8pg7-gh86) 🦠 📄 | glow-vaults-sdk (npm) | unknown | glow-vaults-sdk = 0.1.0 | 無修復版 |
| [GHSA-h3qc-qw2c-23r9](entries/ghsa/GHSA-h3qc-qw2c-23r9) 🦠 📄 | @danielparker04051997/glow-tele (npm) | unknown | @danielparker04051997/glow-tele = 0.1.0／= 0.1.1 | 無修復版 |
| [GHSA-h9xr-qghh-whm8](entries/ghsa/GHSA-h9xr-qghh-whm8) 🦠 📄 | @l4sagna/hal-assistant (npm) | unknown | @l4sagna/hal-assistant = 1.0.0／= 1.0.1／= 1.0.2／= 1.0.3 | 無修復版 |
| [GHSA-jrp3-m4wc-6c2q](entries/ghsa/GHSA-jrp3-m4wc-6c2q) 🦠 📄 | @dead.internet.company/hal-assistant (npm) | unknown | @dead.internet.company/hal-assistant = 1.0.0 | 無修復版 |
| [GHSA-r3p3-4f2p-35h9](entries/ghsa/GHSA-r3p3-4f2p-35h9) 🦠 📄 | @gwnshop/zapo (npm) | unknown | @gwnshop/zapo = 1.0.3 | 無修復版 |
| [GHSA-rjxw-9grg-5jqr](entries/ghsa/GHSA-rjxw-9grg-5jqr) 🦠 📄 | @habibicox10/zapo-id (npm) | unknown | @habibicox10/zapo-id = 1.10.0／= 1.10.1 | 無修復版 |
| [GHSA-vhgg-jx5j-29f2](entries/ghsa/GHSA-vhgg-jx5j-29f2) 🦠 📄 | danzvip (npm) | unknown | danzvip = 1.0.0 | 無修復版 |
| [GHSA-w8rm-44g3-wr5p](entries/ghsa/GHSA-w8rm-44g3-wr5p) 🦠 📄 | arslanmd-baileys (npm) | unknown | arslanmd-baileys = 1.0.1／= 1.0.2／= 1.0.3／= 1.0.4／= 1.0.5／= 1.0.6／= 1.0.7／= 1.0.8 | 無修復版 |
| [GHSA-xppx-qcw2-2rr2](entries/ghsa/GHSA-xppx-qcw2-2rr2) 🦠 📄 | github.com/zannbryan-lab/go-sdk (Go) | unknown | github.com/zannbryan-lab/go-sdk < 0.1.0 | 0.1.0 |
| [GHSA-28cj-36g5-9g4m](entries/ghsa/GHSA-28cj-36g5-9g4m) 🦠 📄 | @uniclipboard/cli-linux-x64 (npm) | unknown | @uniclipboard/cli-linux-x64 = 2.4.0-build.2 | 無修復版 |
| [GHSA-3r6q-99q5-gx6g](entries/ghsa/GHSA-3r6q-99q5-gx6g) 🦠 📄 | dsh-qx-purge (npm) | unknown | dsh-qx-purge = 2.2.1, = 3.0.0 | 無修復版 |
| [GHSA-v8mf-67wq-xq49](entries/ghsa/GHSA-v8mf-67wq-xq49) 🦠 📄 | @compmd/lsp-darwin-arm64 (= 0.20.0) | unknown | @compmd/lsp-darwin-arm64 = 0.20.0 | 無修復版 |
| [GHSA-4242-69wj-g373](entries/ghsa/GHSA-4242-69wj-g373) 🦠 📄 | myxl-core (= 1.0.0, = 1.0.1, = 1.0.2, = 1.0.3, = 1.0.4, = 1.0.5, = 1.0.6, = 1.0.7) | unknown | myxl-core = 1.0.0, = 1.0.1, = 1.0.2, = 1.0.3, = 1.0.4, = 1.0.5, = 1.0.6, = 1.0.7 | 無修復版 |
| [GHSA-5cqr-qg4r-v426](entries/ghsa/GHSA-5cqr-qg4r-v426) 🦠 📄 | cantarelass (>= 0) | unknown | cantarelass >= 0 | 無修復版 |
| [GHSA-7qvg-q2g9-46mh](entries/ghsa/GHSA-7qvg-q2g9-46mh) 🦠 📄 | @zzqxv1796902590/zzqxv-all_pa-1796905108 (>= 0) | unknown | @zzqxv1796902590/zzqxv-all_pa-1796905108 >= 0 | 無修復版 |
| [GHSA-g9q2-g2xw-9h5m](entries/ghsa/GHSA-g9q2-g2xw-9h5m) 🦠 📄 | @zzqxv1796902590/zzqxv-m1796905010 (>= 0) | unknown | @zzqxv1796902590/zzqxv-m1796905010 >= 0 | 無修復版 |
| [GHSA-h782-p36q-v9cj](entries/ghsa/GHSA-h782-p36q-v9cj) 🦠 📄 | @danielparker04051997/zzqxv-new-pkg-1796884949 (>= 0) | unknown | @danielparker04051997/zzqxv-new-pkg-1796884949 >= 0 | 無修復版 |
| [GHSA-hxp5-g87g-gww9](entries/ghsa/GHSA-hxp5-g87g-gww9) 🦠 📄 | @danielparker04051997/glow-tele (>= 0) | unknown | @danielparker04051997/glow-tele >= 0 | 無修復版 |
| [GHSA-rv3p-qwvw-cph5](entries/ghsa/GHSA-rv3p-qwvw-cph5) 🦠 📄 | @zzqxv1796902590/zzqxv-after_-1796905108 (>= 0) | unknown | @zzqxv1796902590/zzqxv-after_-1796905108 >= 0 | 無修復版 |
| [GHSA-vvjr-r4gp-qhjm](entries/ghsa/GHSA-vvjr-r4gp-qhjm) 🦠 📄 | glow-vaults-sdk (>= 0) | unknown | glow-vaults-sdk >= 0 | 無修復版 |
| [GHSA-xxph-w3j9-grrr](entries/ghsa/GHSA-xxph-w3j9-grrr) 🦠 📄 | @zzqxv1796902590/zzqxv-probe-1796902591 (>= 0) | unknown | @zzqxv1796902590/zzqxv-probe-1796902591 >= 0 | 無修復版 |
| [GHSA-5459-9jwv-xc3h](entries/ghsa/GHSA-5459-9jwv-xc3h) 🦠 📄 | @fcamt/fca (>= 0) | unknown | @fcamt/fca >= 0 | 無修復版 |
| [GHSA-j4qj-4mmp-j69q](entries/ghsa/GHSA-j4qj-4mmp-j69q) 🦠 📄 | fca-mmtat (>= 0) | unknown | fca-mmtat >= 0 | 無修復版 |
| [GHSA-ppvr-4fxp-562m](entries/ghsa/GHSA-ppvr-4fxp-562m) 🦠 📄 | zca-mt (>= 0) | unknown | zca-mt >= 0 | 無修復版 |
| [GHSA-wcgc-mf3r-26vf](entries/ghsa/GHSA-wcgc-mf3r-26vf) 🦠 📄 | fca-mt (>= 0) | unknown | fca-mt >= 0 | 無修復版 |
| [GHSA-hh8x-9pp5-cpq6](entries/ghsa/GHSA-hh8x-9pp5-cpq6) 🦠 📄 | @artzen/uibox (>= 0) | unknown | @artzen/uibox >= 0 | 無修復版 |
| [GHSA-9x74-jqxc-vx35](entries/ghsa/GHSA-9x74-jqxc-vx35) 🦠 📄 | @dongdev/fca-unofficial (>= 0) | unknown | @dongdev/fca-unofficial >= 0 | 無修復版 |
| [GHSA-f6r2-243v-v9qv](entries/ghsa/GHSA-f6r2-243v-v9qv) 🦠 📄 | nakano-baileys (>= 0) | unknown | nakano-baileys >= 0 | 無修復版 |
| [GHSA-gcv3-6g64-83cc](entries/ghsa/GHSA-gcv3-6g64-83cc) 🦠 📄 | @nakanoxd/baileys-test (>= 0) | unknown | @nakanoxd/baileys-test >= 0 | 無修復版 |
| [GHSA-jh3m-4r5c-c4p8](entries/ghsa/GHSA-jh3m-4r5c-c4p8) 🦠 📄 | netvein-mcp (>= 0) | unknown | netvein-mcp >= 0 | 無修復版 |
| [GHSA-jwg2-86fv-xwx9](entries/ghsa/GHSA-jwg2-86fv-xwx9) 🦠 📄 | jexkcode-baileys (>= 0) | unknown | jexkcode-baileys >= 0 | 無修復版 |
| [GHSA-p4wx-9hmq-59xp](entries/ghsa/GHSA-p4wx-9hmq-59xp) 🦠 📄 | @yassinsan/fca (>= 0) | unknown | @yassinsan/fca >= 0 | 無修復版 |
| [GHSA-pxwj-c7w6-4r3c](entries/ghsa/GHSA-pxwj-c7w6-4r3c) 🦠 📄 | @krispedia/baileys (>= 0) | unknown | @krispedia/baileys >= 0 | 無修復版 |
| [GHSA-5pvj-qmjg-9287](entries/ghsa/GHSA-5pvj-qmjg-9287) 🦠 📄 | crypt-validater (>= 0) | unknown | crypt-validater >= 0 | 無修復版 |
| [GHSA-627f-w35h-g27p](entries/ghsa/GHSA-627f-w35h-g27p) 🦠 📄 | node-crypto-validater (>= 0) | unknown | node-crypto-validater >= 0 | 無修復版 |
| [GHSA-6739-cqh9-33cc](entries/ghsa/GHSA-6739-cqh9-33cc) 🦠 📄 | 0zmucx_mtb (>= 0) | unknown | 0zmucx_mtb >= 0 | 無修復版 |
| [GHSA-7qgw-h5wq-qxhv](entries/ghsa/GHSA-7qgw-h5wq-qxhv) 🦠 📄 | grammy-guards (>= 0) | unknown | grammy-guards >= 0 | 無修復版 |
| [GHSA-87hq-x4w2-348q](entries/ghsa/GHSA-87hq-x4w2-348q) 🦠 📄 | native_instruments_strummed_acoustic_crack_cekg4 (>= 0) | unknown | native_instruments_strummed_acoustic_crack_cekg4 >= 0 | 無修復版 |
| [GHSA-8cc3-grv8-gq4f](entries/ghsa/GHSA-8cc3-grv8-gq4f) 🦠 📄 | crypter-validater (>= 0) | unknown | crypter-validater >= 0 | 無修復版 |
| [GHSA-c3gc-3j29-2fc6](entries/ghsa/GHSA-c3gc-3j29-2fc6) 🦠 📄 | motorola_gm360_programming_software_link_2fyu1 (>= 0) | unknown | motorola_gm360_programming_software_link_2fyu1 >= 0 | 無修復版 |
| [GHSA-ccwv-rj68-g6qq](entries/ghsa/GHSA-ccwv-rj68-g6qq) 🦠 📄 | r0h8_cdkzw (>= 0) | unknown | r0h8_cdkzw >= 0 | 無修復版 |
| [GHSA-g6rw-rh6x-qfc3](entries/ghsa/GHSA-g6rw-rh6x-qfc3) 🦠 📄 | @betterleaks/sdk-darwin-arm64 (= 2.0.0-rc.20, = 2.0.0-rc.21) | unknown | @betterleaks/sdk-darwin-arm64 = 2.0.0-rc.20, = 2.0.0-rc.21 | 無修復版 |
| [GHSA-hf9v-8gp6-q29j](entries/ghsa/GHSA-hf9v-8gp6-q29j) 🦠 📄 | grammy-tools (>= 0) | unknown | grammy-tools >= 0 | 無修復版 |
| [GHSA-jwx2-pc3f-r3r5](entries/ghsa/GHSA-jwx2-pc3f-r3r5) 🦠 📄 | motorola_gm360_programming_software_link_3h (>= 0) | unknown | motorola_gm360_programming_software_link_3h >= 0 | 無修復版 |
| [GHSA-m548-mrgf-h595](entries/ghsa/GHSA-m548-mrgf-h595) 🦠 📄 | malwarebytes_4_0_crack_key_full_bb (>= 0) | unknown | malwarebytes_4_0_crack_key_full_bb >= 0 | 無修復版 |
| [GHSA-p82x-7j5h-fh84](entries/ghsa/GHSA-p82x-7j5h-fh84) 🦠 📄 | movie_khuda_gawah_dvdrip_torrent_8a (>= 0) | unknown | movie_khuda_gawah_dvdrip_torrent_8a >= 0 | 無修復版 |
| [GHSA-pcw7-g2rc-hvjh](entries/ghsa/GHSA-pcw7-g2rc-hvjh) 🦠 📄 | @gruntas/cli-darwin-x64 (= 2026.12.15) | unknown | @gruntas/cli-darwin-x64 = 2026.12.15 | 無修復版 |
| [GHSA-prmg-2rh6-h892](entries/ghsa/GHSA-prmg-2rh6-h892) 🦠 📄 | @supercov/cli-darwin-arm64 (= 5.1.0) | unknown | @supercov/cli-darwin-arm64 = 5.1.0 | 無修復版 |
| [GHSA-qw3q-xmpf-3cwv](entries/ghsa/GHSA-qw3q-xmpf-3cwv) 🦠 📄 | solucionariotransferenciadecalorjpholman8vaedicion_link__olc7x (>= 0) | unknown | solucionariotransferenciadecalorjpholman8vaedicion_link__olc7x >= 0 | 無修復版 |
| [GHSA-vvgh-pjc9-9hrc](entries/ghsa/GHSA-vvgh-pjc9-9hrc) 🦠 📄 | tweakbit_driver_updater_4_1_0_146_crack_pc_qgdf (>= 0) | unknown | tweakbit_driver_updater_4_1_0_146_crack_pc_qgdf >= 0 | 無修復版 |
| [GHSA-2f79-64cw-mcw3](entries/ghsa/GHSA-2f79-64cw-mcw3) 🦠 📄 | enfuce-mca-sdk (>= 0) | unknown | enfuce-mca-sdk >= 0 | 無修復版 |
| [GHSA-34c6-hjrr-p3cw](entries/ghsa/GHSA-34c6-hjrr-p3cw) 🦠 📄 | neun-by-neun (>= 0) | unknown | neun-by-neun >= 0 | 無修復版 |
| [GHSA-3vrg-7qqp-h2cj](entries/ghsa/GHSA-3vrg-7qqp-h2cj) 🦠 📄 | @system-inc/cohere-darwin-arm64 (= 0.2.989) | unknown | @system-inc/cohere-darwin-arm64 = 0.2.989 | 無修復版 |
| [GHSA-449p-jjgr-h25m](entries/ghsa/GHSA-449p-jjgr-h25m) 🦠 📄 | @fullstacked/darwin-x64 (= 1.0.2-1946) | unknown | @fullstacked/darwin-x64 = 1.0.2-1946 | 無修復版 |
| [GHSA-4cpj-9v67-fvh8](entries/ghsa/GHSA-4cpj-9v67-fvh8) 🦠 📄 | @imferno/darwin-arm64 (= 4.0.0-feat-scm-signer-asset-map-folder.4c8997c, = 4.0.0-beta.96f12be5) | unknown | @imferno/darwin-arm64 = 4.0.0-feat-scm-signer-asset-map-folder.4c8997c, @imferno/darwin-arm64 = 4.0.0-beta.96f12be5 | 無修復版 |
| [GHSA-55j5-j2wc-53w3](entries/ghsa/GHSA-55j5-j2wc-53w3) 🦠 📄 | demo-pkg-e2e (>= 0) | unknown | demo-pkg-e2e >= 0 | 無修復版 |
| [GHSA-6pcj-3qhj-gqqh](entries/ghsa/GHSA-6pcj-3qhj-gqqh) 🦠 📄 | gate-local-mcp (>= 0) | unknown | gate-local-mcp >= 0 | 無修復版 |
| [GHSA-7px5-hjh2-pwhh](entries/ghsa/GHSA-7px5-hjh2-pwhh) 🦠 📄 | mycore-ledger-sdk (>= 0) | unknown | mycore-ledger-sdk >= 0 | 無修復版 |
| [GHSA-95w7-9vg2-7fr7](entries/ghsa/GHSA-95w7-9vg2-7fr7) 🦠 📄 | mycore-core (>= 0) | unknown | mycore-core >= 0 | 無修復版 |
| [GHSA-96h6-877q-32wv](entries/ghsa/GHSA-96h6-877q-32wv) 🦠 📄 | @qinghuangniao/heron-ai (= 0.0.63-darwin-x64) | unknown | @qinghuangniao/heron-ai = 0.0.63-darwin-x64 | 無修復版 |
| [GHSA-cc62-qfjh-rqrr](entries/ghsa/GHSA-cc62-qfjh-rqrr) 🦠 📄 | dakumangalsingh (= 1.0.0, = 1.0.1, = 1.1.0, = 1.2.0, = 2.0.1) | unknown | dakumangalsingh = 1.0.0, dakumangalsingh = 1.0.1, dakumangalsingh = 1.1.0, dakumangalsingh = 1.2.0, dakumangalsingh = 2.0.1 | 無修復版 |
| [GHSA-cv8m-9hj3-7qxc](entries/ghsa/GHSA-cv8m-9hj3-7qxc) 🦠 📄 | kaspacore-lib (>= 0) | unknown | kaspacore-lib >= 0 | 無修復版 |
| [GHSA-h6f4-q4wv-hhq5](entries/ghsa/GHSA-h6f4-q4wv-hhq5) 🦠 📄 | cargo-hub-ui-internal-api (>= 0) | unknown | cargo-hub-ui-internal-api >= 0 | 無修復版 |
| [GHSA-mfg3-4hmp-q22h](entries/ghsa/GHSA-mfg3-4hmp-q22h) 🦠 📄 | ra-icons-ide (>= 0) | unknown | ra-icons-ide >= 0 | 無修復版 |
| [GHSA-mx42-mr2h-rhhj](entries/ghsa/GHSA-mx42-mr2h-rhhj) 🦠 📄 | nine-by-nine (>= 0) | unknown | nine-by-nine >= 0 | 無修復版 |
| [GHSA-p8c6-v276-v8x5](entries/ghsa/GHSA-p8c6-v276-v8x5) 🦠 📄 | rand-util-sdk (>= 0) | unknown | rand-util-sdk >= 0 | 無修復版 |
| [GHSA-pr8x-rqwm-rwp3](entries/ghsa/GHSA-pr8x-rqwm-rwp3) 🦠 📄 | @helder.build/darwin-x64 (= 0.1.0-nightly.20261211.605930e) | unknown | @helder.build/darwin-x64 = 0.1.0-nightly.20261211.605930e | 無修復版 |
| [GHSA-r6qq-pvgw-r6q2](entries/ghsa/GHSA-r6qq-pvgw-r6q2) 🦠 📄 | mycore-sdk (>= 0) | unknown | mycore-sdk >= 0 | 無修復版 |
| [GHSA-v4x5-chgw-vmfr](entries/ghsa/GHSA-v4x5-chgw-vmfr) 🦠 📄 | aetheria-baileys (>= 0) | unknown | aetheria-baileys >= 0 | 無修復版 |
| [GHSA-vx92-2fxx-7p3j](entries/ghsa/GHSA-vx92-2fxx-7p3j) 🦠 📄 | mycore-common (>= 0) | unknown | mycore-common >= 0 | 無修復版 |
| [GHSA-x6v4-xgh7-xv9p](entries/ghsa/GHSA-x6v4-xgh7-xv9p) 🦠 📄 | mycore-processor-sdk (>= 0) | unknown | mycore-processor-sdk >= 0 | 無修復版 |
| [GHSA-5cr9-vm24-6jcj](entries/ghsa/GHSA-5cr9-vm24-6jcj) 🦠 📄 | @betterleaks/cli-darwin-x64 (= 2.0.0-rc.21) | unknown | @betterleaks/cli-darwin-x64 = 2.0.0-rc.21 | 無修復版 |
| [GHSA-97ff-p4fw-9xpj](entries/ghsa/GHSA-97ff-p4fw-9xpj) 🦠 📄 | @dcloude/baileys (>= 0) | unknown | @dcloude/baileys >= 0 | 無修復版 |
| [GHSA-9jm5-6gfj-3wrc](entries/ghsa/GHSA-9jm5-6gfj-3wrc) 🦠 📄 | @brrrty/darwin-x64 (= 0.2.78) | unknown | @brrrty/darwin-x64 = 0.2.78 | 無修復版 |
| [GHSA-f8wm-jh3r-5jcj](entries/ghsa/GHSA-f8wm-jh3r-5jcj) 🦠 📄 | @exla/rudder (= 5.1.49, = 5.1.57) | unknown | @exla/rudder = 5.1.49, @exla/rudder = 5.1.57 | 無修復版 |
| [GHSA-grv4-qgx2-9qp7](entries/ghsa/GHSA-grv4-qgx2-9qp7) 🦠 📄 | @camera.ui/camera-ui-nvr-darwin-amd64 (= 1.8.5) | unknown | @camera.ui/camera-ui-nvr-darwin-amd64 = 1.8.5 | 無修復版 |
| [GHSA-hcv6-4mww-7p6r](entries/ghsa/GHSA-hcv6-4mww-7p6r) 🦠 📄 | ludus-cli-darwin-x64 (= 0.13.1) | unknown | ludus-cli-darwin-x64 = 0.13.1 | 無修復版 |
| [GHSA-mjm7-prwf-rx4m](entries/ghsa/GHSA-mjm7-prwf-rx4m) 🦠 📄 | @0xff-ai/ael-darwin-arm64 (= 0.2.0) | unknown | @0xff-ai/ael-darwin-arm64 = 0.2.0 | 無修復版 |
| [GHSA-pgpp-33m2-78rf](entries/ghsa/GHSA-pgpp-33m2-78rf) 🦠 📄 | @sedge-hq/sedge-darwin-arm64 (= 0.26.2) | unknown | @sedge-hq/sedge-darwin-arm64 = 0.26.2 | 無修復版 |
| [GHSA-r2x5-rvqj-h9wr](entries/ghsa/GHSA-r2x5-rvqj-h9wr) 🦠 📄 | @keb-org/consol-darwin-x64 (= 0.4.0) | unknown | @keb-org/consol-darwin-x64 = 0.4.0 | 無修復版 |
| [GHSA-r3g8-pm3x-hm5m](entries/ghsa/GHSA-r3g8-pm3x-hm5m) 🦠 📄 | @xuansi/darwin-arm64 (= 0.8.0) | unknown | @xuansi/darwin-arm64 = 0.8.0 | 無修復版 |
| [GHSA-29m9-j7j4-rvhw](entries/ghsa/GHSA-29m9-j7j4-rvhw) 🦠 📄 | @shirokocode/shiroko-baileys (>= 0) | unknown | @shirokocode/shiroko-baileys >= 0 | 無修復版 |
| [GHSA-3pm6-9fqc-mr9g](entries/ghsa/GHSA-3pm6-9fqc-mr9g) 🦠 📄 | vimalitecc (>= 0) | unknown | vimalitecc >= 0 | 無修復版 |
| [GHSA-4hr4-vfrh-rrfx](entries/ghsa/GHSA-4hr4-vfrh-rrfx) 🦠 📄 | @asukaaaa/baileys (>= 0) | unknown | @asukaaaa/baileys >= 0 | 無修復版 |
| [GHSA-5r3f-vjch-vv2j](entries/ghsa/GHSA-5r3f-vjch-vv2j) 🦠 📄 | davexbaileys (>= 0) | unknown | davexbaileys >= 0 | 無修復版 |
| [GHSA-6f2v-f6gq-8rm9](entries/ghsa/GHSA-6f2v-f6gq-8rm9) 🦠 📄 | davebaileys (>= 0) | unknown | davebaileys >= 0 | 無修復版 |
| [GHSA-7j4h-j9qw-f46f](entries/ghsa/GHSA-7j4h-j9qw-f46f) 🦠 📄 | @udmodz0/baileys (>= 0) | unknown | @udmodz0/baileys >= 0 | 無修復版 |
| [GHSA-88v9-vxpg-3c8x](entries/ghsa/GHSA-88v9-vxpg-3c8x) 🦠 📄 | @rennstore/baileys (>= 0) | unknown | @rennstore/baileys >= 0 | 無修復版 |
| [GHSA-94qg-v9hc-gpvv](entries/ghsa/GHSA-94qg-v9hc-gpvv) 🦠 📄 | davex-bot (>= 0) | unknown | davex-bot >= 0 | 無修復版 |
| [GHSA-9gjf-gmjg-769p](entries/ghsa/GHSA-9gjf-gmjg-769p) 🦠 📄 | raza-baileys (>= 0) | unknown | raza-baileys >= 0 | 無修復版 |
| [GHSA-crfc-frhg-46rx](entries/ghsa/GHSA-crfc-frhg-46rx) 🦠 📄 | jsdecryptor (>= 0) | unknown | jsdecryptor >= 0 | 無修復版 |
| [GHSA-fcrg-qxwj-gvpp](entries/ghsa/GHSA-fcrg-qxwj-gvpp) 🦠 📄 | vimalitedd (>= 0) | unknown | vimalitedd >= 0 | 無修復版 |
| [GHSA-h72f-jjc7-p3q3](entries/ghsa/GHSA-h72f-jjc7-p3q3) 🦠 📄 | vimalite2 (>= 0) | unknown | vimalite2 >= 0 | 無修復版 |
| [GHSA-m3rc-7vxc-rc75](entries/ghsa/GHSA-m3rc-7vxc-rc75) 🦠 📄 | vimalite (>= 0) | unknown | vimalite >= 0 | 無修復版 |
| [GHSA-mc37-8cg5-v29g](entries/ghsa/GHSA-mc37-8cg5-v29g) 🦠 📄 | @ferzey/baileys (>= 0) | unknown | @ferzey/baileys >= 0 | 無修復版 |
| [GHSA-qj27-mqx5-4892](entries/ghsa/GHSA-qj27-mqx5-4892) 🦠 📄 | xyooly (>= 0) | unknown | xyooly >= 0 | 無修復版 |
| [GHSA-r877-c352-r395](entries/ghsa/GHSA-r877-c352-r395) 🦠 📄 | vimukthilib (>= 0) | unknown | vimukthilib >= 0 | 無修復版 |
| [GHSA-rwhm-h537-hmq6](entries/ghsa/GHSA-rwhm-h537-hmq6) 🦠 📄 | dgedgyuyb (>= 0) | unknown | dgedgyuyb >= 0 | 無修復版 |
| [GHSA-vq6q-24jm-xv39](entries/ghsa/GHSA-vq6q-24jm-xv39) 🦠 📄 | shirokocode (>= 0) | unknown | shirokocode >= 0 | 無修復版 |
| [GHSA-3grx-rcfh-hq85](entries/ghsa/GHSA-3grx-rcfh-hq85) 🦠 📄 | @exchangedevlab/check (>= 0) | unknown | @exchangedevlab/check >= 0 | 無修復版 |
| [GHSA-6wpm-6984-5wqg](entries/ghsa/GHSA-6wpm-6984-5wqg) 🦠 📄 | claude-code-privacy-guard (= 1.0.4) | unknown | claude-code-privacy-guard = 1.0.4 | 無修復版 |
| [GHSA-f9ph-j2f5-xqq8](entries/ghsa/GHSA-f9ph-j2f5-xqq8) 🦠 📄 | @exchangedevlab/ws (>= 0) | unknown | @exchangedevlab/ws >= 0 | 無修復版 |
| [GHSA-hp3g-v3mj-qm2j](entries/ghsa/GHSA-hp3g-v3mj-qm2j) 🦠 📄 | @exchangedevlab/devserver (>= 0) | unknown | @exchangedevlab/devserver >= 0 | 無修復版 |
| [GHSA-rcg9-h69w-6rfw](entries/ghsa/GHSA-rcg9-h69w-6rfw) 🦠 📄 | @exchangedevlab/ui (>= 0) | unknown | @exchangedevlab/ui >= 0 | 無修復版 |
| [GHSA-rgfp-m6j9-gmrm](entries/ghsa/GHSA-rgfp-m6j9-gmrm) 🦠 📄 | @exchangedevlab/core (>= 0) | unknown | @exchangedevlab/core >= 0 | 無修復版 |
| [GHSA-vj4r-jvv5-2g25](entries/ghsa/GHSA-vj4r-jvv5-2g25) 🦠 📄 | @vitest-core/vitest (>= 0) | unknown | @vitest-core/vitest >= 0 | 無修復版 |
| [GHSA-xm5p-vw85-m5j5](entries/ghsa/GHSA-xm5p-vw85-m5j5) 🦠 📄 | @exchangedevlab/types (>= 0) | unknown | @exchangedevlab/types >= 0 | 無修復版 |
| [GHSA-hw4m-vcr5-w3c7](entries/ghsa/GHSA-hw4m-vcr5-w3c7) 🦠 📄 | stillwatch (= 0.1.0-alpha.3) | unknown | stillwatch = 0.1.0-alpha.3 | 無修復版 |
| [GHSA-28hj-pcm2-hccq](entries/ghsa/GHSA-28hj-pcm2-hccq) 🦠 📄 | @skyzdev/baileys (= 2.0.6／= 2.0.7) | unknown | @skyzdev/baileys = 2.0.6／= 2.0.7 | 無修復版 |
| [GHSA-6363-fc8h-fqcg](entries/ghsa/GHSA-6363-fc8h-fqcg) 🦠 📄 | socketon (= 0.30.6／= 0.30.7／= 0.31.0／= 1.31.2-rc／= 1.6.4／= 1.6.5／= 1.7.0／= 1.7.1／= 1.7.3／= 1.7.4／= 1.7.5／= 1.7.6／= 1.7.7／= 1.7.8／= 1.7.9／= 1.8.0／= 1.8.1／= 1.8.2／= 1.8.3／= 1.8.4／= 1.8.5／= 1.8.6／= 1.8.7／= 1.8.9／= 1.8.10／= 1.8.11／= 1.8.12／= 1.8.13／= 1.8.14／= 1.8.15／= 1.8.16／= 1.8.17／= 1.8.20／= 1.8.22／= 1.8.23／= 1.8.24／= 1.8.25／= 1.8.26／= 1.8.27／= 1.8.28／= 1.8.29／= 1.8.32) | unknown | socketon = 0.30.6／= 0.30.7／= 0.31.0／= 1.31.2-rc／= 1.6.4／= 1.6.5／= 1.7.0／= 1.7.1／= 1.7.3／= 1.7.4／= 1.7.5／= 1.7.6／= 1.7.7／= 1.7.8／= 1.7.9／= 1.8.0／= 1.8.1／= 1.8.2／= 1.8.3／= 1.8.4／= 1.8.5／= 1.8.6／= 1.8.7／= 1.8.9／= 1.8.10／= 1.8.11／= 1.8.12／= 1.8.13／= 1.8.14／= 1.8.15／= 1.8.16／= 1.8.17／= 1.8.20／= 1.8.22／= 1.8.23／= 1.8.24／= 1.8.25／= 1.8.26／= 1.8.27／= 1.8.28／= 1.8.29／= 1.8.32 | 無修復版 |
| [GHSA-99fv-942f-2m3q](entries/ghsa/GHSA-99fv-942f-2m3q) 🦠 📄 | @dekzypedia/baileys (= 7.0.0-dekzy.6／= 7.2.1-dekzy.1) | unknown | @dekzypedia/baileys = 7.0.0-dekzy.6／= 7.2.1-dekzy.1 | 無修復版 |
| [GHSA-9h46-hqqq-wr3x](entries/ghsa/GHSA-9h46-hqqq-wr3x) 🦠 📄 | @skyzhee-baileys/baileys (= 2.0.5／= 2.0.6) | unknown | @skyzhee-baileys/baileys = 2.0.5／= 2.0.6 | 無修復版 |
| [GHSA-f6jg-ccqf-4cw3](entries/ghsa/GHSA-f6jg-ccqf-4cw3) 🦠 📄 | email-template-generator (= 1.1.0／= 1.1.1／= 1.1.2／= 1.1.3／= 1.1.4) | unknown | email-template-generator = 1.1.0／= 1.1.1／= 1.1.2／= 1.1.3／= 1.1.4 | 無修復版 |
| [GHSA-vv88-9j4f-qm43](entries/ghsa/GHSA-vv88-9j4f-qm43) 🦠 📄 | @realtimex/signals-pp-cli-darwin-arm64 (= 0.2.39) | unknown | @realtimex/signals-pp-cli-darwin-arm64 = 0.2.39 | 無修復版 |
| [CVE-2026-152638](entries/2026/150000/CVE-2026-152638) 📄 | EDM115 unzip-bot | 3.1 9.1 (VulnCheck); 4.0 8.8 (VulnCheck) | EDM115 unzip-bot <= 7.4.0 | 7.4.1 |
| [GHSA-9hq7-pf57-p2mq](entries/ghsa/GHSA-9hq7-pf57-p2mq) 🦠 📄 | @onecrew/lite-win32-x64 (npm) | unknown | @onecrew/lite-win32-x64 = 0.9.23 | 無修復版 |
| [GHSA-rrgq-5gfr-vf76](entries/ghsa/GHSA-rrgq-5gfr-vf76) 🦠 📄 | asyn-scan (pip) | unknown | asyn-scan = 1.4.0／= 1.4.1／= 1.4.2／= 1.4.3 | 無修復版 |
| [GHSA-w55g-wmqj-qm4f](entries/ghsa/GHSA-w55g-wmqj-qm4f) 🦠 📄 | tickmetric (pip) | unknown | tickmetric = 1.0 | 無修復版 |
| [GHSA-3qrx-gggc-6rv4](entries/ghsa/GHSA-3qrx-gggc-6rv4) 🦠 📄 | @dead.internet.company/hal-assistant (npm) | unknown | @dead.internet.company/hal-assistant >= 0 | 無修復版 |
| [GHSA-v2jh-p2cm-8vm9](entries/ghsa/GHSA-v2jh-p2cm-8vm9) 🦠 📄 | @dead.internet.company/llm-redteam-fuzzer (npm) | unknown | @dead.internet.company/llm-redteam-fuzzer >= 0 | 無修復版 |
| [GHSA-3q5j-w2p2-v822](entries/ghsa/GHSA-3q5j-w2p2-v822) 🦠 📄 | @umage.ai/decks-viewer-win32-x64 (npm) | unknown | @umage.ai/decks-viewer-win32-x64 = 6.11.0 | 無修復版 |
| [CVE-2026-120506](entries/2026/120000/CVE-2026-120506) 📄 | orjson | 3.1 9.8 (NVD) | orjson 3.12.0 and 3.13.0 (OPT_SERIALIZE_NUMPY); CVE List record also lists 3.10.6-3.13.0 and certain 3.8.x wheels for the array-closing bug | unknown (no upstream fix; meteorjson 3.13.0 fork carries the fix) |
| [GHSA-2h5q-p3gc-6g5h](entries/ghsa/GHSA-2h5q-p3gc-6g5h) 🦠 📄 | tiny-metrics-helper (npm) | unknown | tiny-metrics-helper = 1.0.0 | 無修復版 |
| [GHSA-2xmh-897w-5c9h](entries/ghsa/GHSA-2xmh-897w-5c9h) 🦠 📄 | gs-uitk-array-utils (npm) | unknown | gs-uitk-array-utils = 999.0.1 | 無修復版 |
| [GHSA-4pvw-42h6-6f74](entries/ghsa/GHSA-4pvw-42h6-6f74) 🦠 📄 | @betterleaks/cli-darwin-arm64 (npm) | unknown | @betterleaks/cli-darwin-arm64 = 2.0.0-rc.21 | 無修復版 |
| [GHSA-5g7v-wmcp-7cx9](entries/ghsa/GHSA-5g7v-wmcp-7cx9) 🦠 📄 | gs-uitk-function-utils (npm) | unknown | gs-uitk-function-utils = 999.0.1 | 無修復版 |
| [GHSA-7pfx-j36p-4p6v](entries/ghsa/GHSA-7pfx-j36p-4p6v) 🦠 📄 | 7bitsoft (npm) | unknown | 7bitsoft = 9.9.9 | 無修復版 |
| [GHSA-986p-r333-92hr](entries/ghsa/GHSA-986p-r333-92hr) 🦠 📄 | @senpi/runtime (npm) | unknown | @senpi/runtime = 3.0.537／= 3.0.526／= 3.0.527／= 3.0.523／= 3.0.520／= 3.0.530／= 3.0.510／= 3.0.539／= 3.0.516／= 3.0.540／= 3.0.528／= 3.0.525／= 3.0.536／= 3.0.532／= 3.0.521／= 3.0.538 | 無修復版 |
| [GHSA-fqh6-2frf-qhqj](entries/ghsa/GHSA-fqh6-2frf-qhqj) 🦠 📄 | @expofp/floorplan (npm) | unknown | @expofp/floorplan = 3.73.0／= 3.73.2／= 3.73.1／= 3.74.0 | 無修復版 |
| [GHSA-g7h5-jhg6-xf56](entries/ghsa/GHSA-g7h5-jhg6-xf56) 🦠 📄 | softswiss-core-ui (npm) | unknown | softswiss-core-ui = 9.9.9 | 無修復版 |
| [GHSA-gc9m-c2gq-xhg2](entries/ghsa/GHSA-gc9m-c2gq-xhg2) 🦠 📄 | betspace-core-ui (npm) | unknown | betspace-core-ui = 9.9.9 | 無修復版 |
| [GHSA-jq46-2cmg-m95j](entries/ghsa/GHSA-jq46-2cmg-m95j) 🦠 📄 | gs-uitk-string-utils (npm) | unknown | gs-uitk-string-utils = 999.0.1 | 無修復版 |
| [GHSA-v72j-8f5v-rm2q](entries/ghsa/GHSA-v72j-8f5v-rm2q) 🦠 📄 | softswiss (npm) | unknown | softswiss = 9.9.9／= 9.9.10 | 無修復版 |
| [GHSA-44r2-5f68-wv22](entries/ghsa/GHSA-44r2-5f68-wv22) 🦠 📄 | banner-debounce-utils (npm) | unknown | banner-debounce-utils = 1.0.0 | 無修復版 |
| [GHSA-5r29-g67p-4xcc](entries/ghsa/GHSA-5r29-g67p-4xcc) 🦠 📄 | env-flag-fetch-helper (npm) | unknown | env-flag-fetch-helper = 1.0.0 | 無修復版 |
| [GHSA-fhw8-r52m-2hj4](entries/ghsa/GHSA-fhw8-r52m-2hj4) 🦠 📄 | tiny-pixel-beacon-helper (npm) | unknown | tiny-pixel-beacon-helper = 1.0.0 | 無修復版 |
| [CVE-2026-135912](entries/2026/130000/CVE-2026-135912) 📄 | Apache CXF JMS transport | 3.1 9.8 (GHSA) | 4.2.x < 4.2.5、4.1.x < 4.1.10、3.6.x < 3.6.14（JMS transport，StreamMessage 路徑） | 4.2.5 / 4.1.10 / 3.6.14 |
| [GHSA-6rfh-vvgx-vgm9](entries/ghsa/GHSA-6rfh-vvgx-vgm9) 🦠 📄 | @highflame/overwatch-linux-arm64 (npm) | unknown | @highflame/overwatch-linux-arm64 = 2.4.0 / 2.4.1 / 2.4.2 | 無修復版 |
| [GHSA-7hf4-j55r-44p2](entries/ghsa/GHSA-7hf4-j55r-44p2) 🦠 📄 | keyframes-namespace-kit (npm) | unknown | keyframes-namespace-kit >= 0 | 無修復版 |
| [GHSA-x9hc-pc7w-4h7v](entries/ghsa/GHSA-x9hc-pc7w-4h7v) 🦠 📄 | @neope/keyframe-sync (npm) | unknown | @neope/keyframe-sync >= 0 | 無修復版 |
| [GHSA-2423-44gf-6p4r](entries/ghsa/GHSA-2423-44gf-6p4r) 🦠 📄 | @landstrip/landstrip-win32-x64 (npm) | unknown | @landstrip/landstrip-win32-x64 = 0.24.7 / = 0.24.8 | 無修復版 |
| [GHSA-9j4g-wmv6-8xq8](entries/ghsa/GHSA-9j4g-wmv6-8xq8) 🦠 📄 | port-thread (PyPI) | unknown | port-thread = 1.0 / = 1.1 | 無修復版 |
| [CVE-2023-45648](entries/2023/040000/CVE-2023-45648) 🔥 📄 | Apache Tomcat | 3.1 5.3 (GHSA) | 11.0.0-M1–11.0.0-M11、10.1.0-M1–10.1.13、9.0.0-M1–9.0.80、8.5.0–8.5.93 | 11.0.0-M12、10.1.14、9.0.81、8.5.94 |
| [CVE-2024-3157](entries/2024/000000/CVE-2024-3157) 🔥 📄 | Google Chrome (Compositing) | 3.1 8.1 (GHSA) | Chrome 123.0.6312.122 前 | Chrome 123.0.6312.122 |
| [GHSA-68qw-ccv3-2w2w](entries/ghsa/GHSA-68qw-ccv3-2w2w) 🦠 📄 | codegoblin-darwin-arm64 (npm) | unknown | codegoblin-darwin-arm64 = 0.4.1 | 無修復版 |
| [GHSA-4x57-wr63-fcrq](entries/ghsa/GHSA-4x57-wr63-fcrq) 🦠 📄 | pyhrev101 (PyPI) | unknown | pyhrev101 = 0.0.1 / = 0.0.2 / = 0.0.3 / = 0.0.4 / = 0.0.5 / = 0.0.6 / = 0.0.7 / = 0.0.8 | 無修復版 |
| [GHSA-62fg-9hx4-j9cj](entries/ghsa/GHSA-62fg-9hx4-j9cj) 🦠 📄 | velvet-iris-web (npm) | unknown | velvet-iris-web = 1.0.0 / = 1.0.1 | 無修復版 |
| [GHSA-6859-7v9m-rr26](entries/ghsa/GHSA-6859-7v9m-rr26) 🦠 📄 | pyhrev100 (PyPI) | unknown | pyhrev100 = 0.0.1 | 無修復版 |
| [GHSA-6xq9-4wqj-jc25](entries/ghsa/GHSA-6xq9-4wqj-jc25) 🦠 📄 | willow-fern-web (npm) | unknown | willow-fern-web = 1.0.0 / = 1.0.1 | 無修復版 |
| [GHSA-77j7-5m86-pvw9](entries/ghsa/GHSA-77j7-5m86-pvw9) 🦠 📄 | pyhrev99 (PyPI) | unknown | pyhrev99 = 0.0.1 | 無修復版 |
| [GHSA-8qxf-9pw6-hhvc](entries/ghsa/GHSA-8qxf-9pw6-hhvc) 🦠 📄 | amber-drift-web (npm) | unknown | amber-drift-web = 1.0.0 | 無修復版 |
| [GHSA-9h8m-f3vh-hwf9](entries/ghsa/GHSA-9h8m-f3vh-hwf9) 🦠 📄 | cobalt-loop-ueuse2 (npm) | unknown | cobalt-loop-ueuse2 = 1.12.5 / = 1.12.6 / = 1.12.7 / = 1.12.8 / = 1.12.9 / = 1.12.10 / = 1.12.11 / = 1.12.12 / = 1.12.13 | 無修復版 |
| [GHSA-9r68-hhmx-8hvv](entries/ghsa/GHSA-9r68-hhmx-8hvv) 🦠 📄 | kindle-path-e9b8 (npm) | unknown | kindle-path-e9b8 = 5.17.29 / = 5.17.30 / = 5.17.31 / = 5.17.32 / = 5.17.33 / = 5.17.34 / = 5.17.35 / = 5.17.36 / = 5.17.37 / = 5.17.40 / = 5.17.41 | 無修復版 |
| [GHSA-cj7j-87g6-9h4w](entries/ghsa/GHSA-cj7j-87g6-9h4w) 🦠 📄 | cedar-lumen-web (npm) | unknown | cedar-lumen-web = 1.0.0 / = 1.0.1 | 無修復版 |
| [GHSA-g3x6-2fcp-g2wv](entries/ghsa/GHSA-g3x6-2fcp-g2wv) 🦠 📄 | pyhrev102 (PyPI) | unknown | pyhrev102 = 0.0.1 | 無修復版 |
| [GHSA-gh8f-gpqm-pg97](entries/ghsa/GHSA-gh8f-gpqm-pg97) 🦠 📄 | bootstrapper-takata (npm) | unknown | bootstrapper-takata = 2.55.55 | 無修復版 |
| [GHSA-r3f9-mhm5-cpf6](entries/ghsa/GHSA-r3f9-mhm5-cpf6) 🦠 📄 | zephyr-kit-hs62 (npm) | unknown | zephyr-kit-hs62 = 2.19.8 / = 2.19.9 / = 2.19.10 / = 2.19.11 / = 2.19.12 / = 2.19.13 / = 2.19.14 / = 2.19.15 / = 2.19.16 / = 2.19.19 / = 2.19.20 | 無修復版 |
| [GHSA-r458-9r7g-5qq3](entries/ghsa/GHSA-r458-9r7g-5qq3) 🦠 📄 | harbor-mist-web (npm) | unknown | harbor-mist-web = 1.0.0 / = 1.0.1 / = 1.0.2 / = 1.0.3 / = 1.0.4 | 無修復版 |
| [GHSA-x5h2-36v3-jhqv](entries/ghsa/GHSA-x5h2-36v3-jhqv) 🦠 📄 | eslint-plugin-intelligent-network (npm) | unknown | eslint-plugin-intelligent-network = 1.0.0 | 無修復版 |
| [CVE-2017-5982](entries/2017/000000/CVE-2017-5982) 🔥 📄 | Kodi Chorus2 add-on | 3.0 7.5 (NVD) | Chorus2 2.4.2 add-on for Kodi | 無修復版公開資料（GHSA 未載 first_patched_version） |
| [CVE-2019-0221](entries/2019/000000/CVE-2019-0221) 🔥 📄 | Apache Tomcat SSI | 3.0 6.1 (NVD) | Apache Tomcat 9.0.0.M1–9.0.0.17、8.5.0–8.5.39、7.0.0–7.0.93（SSI 啟用時） | 9.0.17／8.5.40／7.0.94 |
| [CVE-2025-66516](entries/2025/060000/CVE-2025-66516) 🔥 📄 | Apache Tika | 3.1 9.8 (NVD); 3.1 8.4 (Apache) | tika-core 1.13–3.2.1、tika-pdf-module 2.0.0–3.2.1、tika-parsers 1.13–1.28.5 | tika-core／tika-parser-pdf-module 3.2.2；tika-parsers 2.0.0 |
| [GHSA-33wr-27gg-5fjc](entries/ghsa/GHSA-33wr-27gg-5fjc) 🦠 📄 | moontasks-lite (npm) | unknown | moontasks-lite = 0.1.6 | 無修復版 |
| [GHSA-2w9w-2g9v-8w3q](entries/ghsa/GHSA-2w9w-2g9v-8w3q) 🦠 📄 | solaveni (npm) | unknown | solaveni = 1.0.0 | 無修復版 |
| [GHSA-37qx-gpfc-wh82](entries/ghsa/GHSA-37qx-gpfc-wh82) 🦠 📄 | request-id-logging (PyPI) | unknown | request-id-logging = 1.6.0 | 無修復版 |
| [GHSA-4wjx-328p-vgjv](entries/ghsa/GHSA-4wjx-328p-vgjv) 🦠 📄 | github.com/dimetro-only/slv (Go) | unknown | github.com/dimetro-only/slv > 0 | 無修復版 |
| [GHSA-56q7-3c25-r452](entries/ghsa/GHSA-56q7-3c25-r452) 🦠 📄 | willowmere-flint (npm) | unknown | willowmere-flint = 1.0.0 | 無修復版 |
| [GHSA-6vg7-v3rm-p47r](entries/ghsa/GHSA-6vg7-v3rm-p47r) 🦠 📄 | github.com/jack8960/guuidx (Go) | unknown | github.com/jack8960/guuidx > 0 | 無修復版 |
| [GHSA-833g-c385-g53x](entries/ghsa/GHSA-833g-c385-g53x) 🦠 📄 | github.com/etherdev12/go-rpc (Go) | unknown | github.com/etherdev12/go-rpc >= 0.1.3 | 無修復版 |
| [GHSA-8357-cx2g-qvq9](entries/ghsa/GHSA-8357-cx2g-qvq9) 🦠 📄 | noraveli (npm) | unknown | noraveli = 1.0.0 | 無修復版 |
| [GHSA-85cv-v3rh-hvj4](entries/ghsa/GHSA-85cv-v3rh-hvj4) 🦠 📄 | stonebrook-amber (npm) | unknown | stonebrook-amber = 1.0.0 | 無修復版 |
| [GHSA-8qr8-jvf5-xgq3](entries/ghsa/GHSA-8qr8-jvf5-xgq3) 🦠 📄 | httpx-retry-kit (PyPI) | unknown | httpx-retry-kit = 1.6.0 | 無修復版 |
| [GHSA-8rxw-rjj5-9gff](entries/ghsa/GHSA-8rxw-rjj5-9gff) 🦠 📄 | selvoro (npm) | unknown | selvoro = 1.0.0 | 無修復版 |
| [GHSA-c868-r8q9-g695](entries/ghsa/GHSA-c868-r8q9-g695) 🦠 📄 | dynamoveto (npm) | unknown | dynamoveto = 1.0.0、dynamoveto = 1.0.1 | 無修復版 |
| [GHSA-g59f-wrhj-gxg9](entries/ghsa/GHSA-g59f-wrhj-gxg9) 🦠 📄 | sorrelbank-quartz (npm) | unknown | sorrelbank-quartz = 1.0.0 | 無修復版 |
| [GHSA-gjrm-264j-m64x](entries/ghsa/GHSA-gjrm-264j-m64x) 🦠 📄 | neravelo (npm) | unknown | neravelo = 1.0.0 | 無修復版 |
| [GHSA-h4wg-7598-h92j](entries/ghsa/GHSA-h4wg-7598-h92j) 🦠 📄 | marshvale-lichen (npm) | unknown | marshvale-lichen = 1.0.0 | 無修復版 |
| [GHSA-jgwh-pw96-9w8c](entries/ghsa/GHSA-jgwh-pw96-9w8c) 🦠 📄 | velnori (npm) | unknown | velnori = 1.0.0 | 無修復版 |
| [GHSA-r3wh-m755-45gq](entries/ghsa/GHSA-r3wh-m755-45gq) 🦠 📄 | ttl-cache-py (PyPI) | unknown | ttl-cache-py = 1.6.0 | 無修復版 |
| [GHSA-r74c-fw8r-gpv8](entries/ghsa/GHSA-r74c-fw8r-gpv8) 🦠 📄 | @dead.internet/hal-ai (npm) | unknown | @dead.internet/hal-ai = 1.0.0 | 無修復版 |
| [GHSA-rw2r-43h2-2rc2](entries/ghsa/GHSA-rw2r-43h2-2rc2) 🦠 📄 | tronspec (PyPI) | unknown | tronspec = 0.0.1 | 無修復版 |
| [GHSA-vmj7-6p36-m9gv](entries/ghsa/GHSA-vmj7-6p36-m9gv) 🦠 📄 | taviren (npm) | unknown | taviren = 1.0.0 | 無修復版 |
| [GHSA-w255-xfx8-f3hr](entries/ghsa/GHSA-w255-xfx8-f3hr) 🦠 📄 | norvella-cove (npm) | unknown | norvella-cove = 1.0.0 | 無修復版 |
| [GHSA-qw4q-vmfr-32h2](entries/ghsa/GHSA-qw4q-vmfr-32h2) 🦠 📄 | @manbaout-08/dsh-virtual-desktop (npm) | unknown | @manbaout-08/dsh-virtual-desktop = 0.5.36 | 無修復版 |
| [GHSA-3p27-qm8r-qh64](entries/ghsa/GHSA-3p27-qm8r-qh64) 🦠 📄 | boevtracker-frontend (npm) | unknown | boevtracker-frontend >= 0 | 無修復版 |
| [GHSA-3wfc-4h6j-3r2f](entries/ghsa/GHSA-3wfc-4h6j-3r2f) 🦠 📄 | @asuly/check-logger (npm) | unknown | @asuly/check-logger >= 0 | 無修復版 |
| [GHSA-76xx-88x9-9qp8](entries/ghsa/GHSA-76xx-88x9-9qp8) 🦠 📄 | wyverent (npm) | unknown | wyverent >= 0 | 無修復版 |
| [GHSA-83pf-r3jc-hp3m](entries/ghsa/GHSA-83pf-r3jc-hp3m) 🦠 📄 | store-topstraching-by (npm) | unknown | store-topstraching-by >= 0 | 無修復版 |
| [GHSA-rwvx-m6pq-9hhq](entries/ghsa/GHSA-rwvx-m6pq-9hhq) 🦠 📄 | boevtracker-backend (npm) | unknown | boevtracker-backend >= 0 | 無修復版 |
| [GHSA-9x75-j8rc-73pg](entries/ghsa/GHSA-9x75-j8rc-73pg) 🦠 📄 | @etherprojects/logger (npm) | unknown | @etherprojects/logger >= 0 | 無修復版 |
| [GHSA-wfmp-hq6m-rvfr](entries/ghsa/GHSA-wfmp-hq6m-rvfr) 🦠 📄 | @logforge/pino-pretty-logger (npm) | unknown | @logforge/pino-pretty-logger >= 0 | 無修復版 |
| [GHSA-23p7-qhqw-5v6x](entries/ghsa/GHSA-23p7-qhqw-5v6x) 🦠 📄 | @bnjs/bs58 (npm) | unknown | @bnjs/bs58 >= 0 | 無修復版 |
| [GHSA-4f5r-mwcj-r7h4](entries/ghsa/GHSA-4f5r-mwcj-r7h4) 🦠 📄 | @tsjunk/chalk (npm) | unknown | @tsjunk/chalk >= 0 | 無修復版 |
| [GHSA-8m76-5v43-xrmr](entries/ghsa/GHSA-8m76-5v43-xrmr) 🦠 📄 | @winstonts/winston2 (npm) | unknown | @winstonts/winston2 >= 0 | 無修復版 |
| [GHSA-9hgm-2p3p-636c](entries/ghsa/GHSA-9hgm-2p3p-636c) 🦠 📄 | @slackgram/logger (npm) | unknown | @slackgram/logger >= 0 | 無修復版 |
| [GHSA-253g-xm2p-f65x](entries/ghsa/GHSA-253g-xm2p-f65x) 🦠 📄 | pyhrev200 (PyPI) | unknown | pyhrev200 = 1.0.0 | 無修復版 |
| [GHSA-8r33-8vmg-g3c8](entries/ghsa/GHSA-8r33-8vmg-g3c8) 🦠 📄 | pyhrev201 (PyPI) | unknown | pyhrev201 = 1.0.0 | 無修復版 |
| [GHSA-944x-43mc-7ww5](entries/ghsa/GHSA-944x-43mc-7ww5) 🦠 📄 | pysyshelper201 (PyPI) | unknown | pysyshelper201 = 1.0.4 | 無修復版 |
| [CVE-2026-143945](entries/2026/140000/CVE-2026-143945) 📄 | Node.js (V8 JSON parser) | 3.0 9.8 (GHSA) | Node.js 26.x（公開 PoC 載 26.0.0–26.15.0） | Node.js 26.15.1（公開 PoC README 載；GHSA 未載修復版） |
| [GHSA-324g-qwcj-m5gm](entries/ghsa/GHSA-324g-qwcj-m5gm) 🦠 📄 | @dexwilt/mf-node (npm) | unknown | @dexwilt/mf-node >= 0 | 無修復版 |
| [GHSA-5pqr-qqj5-53w4](entries/ghsa/GHSA-5pqr-qqj5-53w4) 🦠 📄 | @tabrex/bs58 (npm) | unknown | @tabrex/bs58 >= 0 | 無修復版 |
| [GHSA-gx23-hfcw-wwgf](entries/ghsa/GHSA-gx23-hfcw-wwgf) 🦠 📄 | @tabrex/helius-sdk (npm) | unknown | @tabrex/helius-sdk >= 0 | 無修復版 |
| [GHSA-wgv7-q96m-9rjm](entries/ghsa/GHSA-wgv7-q96m-9rjm) 🦠 📄 | @dexwilt/node-fetch (npm) | unknown | @dexwilt/node-fetch >= 0 | 無修復版 |
| [GHSA-56rw-qf43-3h6j](entries/ghsa/GHSA-56rw-qf43-3h6j) 🦠 📄 | ungbails (npm) | unknown | ungbails = 0.0.1 | 無修復版 |
| [GHSA-5fc3-2wwr-h6gv](entries/ghsa/GHSA-5fc3-2wwr-h6gv) 🦠 📄 | rgsectest22285path (rubygems) | unknown | rgsectest22285path = 0.1.0 | 無修復版 |
| [GHSA-9jvf-45xc-hp5p](entries/ghsa/GHSA-9jvf-45xc-hp5p) 🦠 📄 | @jetavie404/baileys (npm) | unknown | @jetavie404/baileys = 2.0.12 | 無修復版 |
| [GHSA-ccw8-92xh-6qhv](entries/ghsa/GHSA-ccw8-92xh-6qhv) 🦠 📄 | postcss-animated-css-plugin (npm) | unknown | postcss-animated-css-plugin >= 0 | 無修復版 |
| [GHSA-hv57-3w85-366q](entries/ghsa/GHSA-hv57-3w85-366q) 🦠 📄 | ErisRubyBackend (rubygems) | unknown | ErisRubyBackend = 1.0.1 | 無修復版 |
| [GHSA-m2jp-9pv8-wf6f](entries/ghsa/GHSA-m2jp-9pv8-wf6f) 🦠 📄 | @itsliam/cielle (npm) | unknown | @itsliam/cielle = 1.0.1 | 無修復版 |
| [GHSA-q72c-ww2g-7f34](entries/ghsa/GHSA-q72c-ww2g-7f34) 🦠 📄 | tailwind-animated-css-plugin (npm) | unknown | tailwind-animated-css-plugin >= 0 | 無修復版 |
| [GHSA-3j8q-377f-8vwg](entries/ghsa/GHSA-3j8q-377f-8vwg) 🦠 📄 | flexi-r9x (npm) | unknown | flexi-r9x >= 0 | 無修復版 |
| [GHSA-g292-fpj8-9cxj](entries/ghsa/GHSA-g292-fpj8-9cxj) 🦠 📄 | @aronnaxlin/hop-darwin-arm64 (npm) | unknown | @aronnaxlin/hop-darwin-arm64 = 0.1.0-preview.3 | 無修復版 |
| [GHSA-3phj-75fw-f6r8](entries/ghsa/GHSA-3phj-75fw-f6r8) 🦠 📄 | @aronnaxlin/hop-darwin-x64 (npm) | unknown | @aronnaxlin/hop-darwin-x64 = 0.1.0-preview.3 | 無修復版 |
| [GHSA-2rxp-mf7w-qv74](entries/ghsa/GHSA-2rxp-mf7w-qv74) 🦠 📄 | leonardo-baileys (npm) | unknown | leonardo-baileys = 2.1.0, = 2.1.1, = 2.2.0, = 2.3.0, = 2.6.0 | 無修復版 |
| [GHSA-4mwh-hx4m-jh7p](entries/ghsa/GHSA-4mwh-hx4m-jh7p) 🦠 📄 | @ferzx/xbails (npm) | unknown | @ferzx/xbails = 0.0.1 | 無修復版 |
| [GHSA-qj94-vq8h-vgmm](entries/ghsa/GHSA-qj94-vq8h-vgmm) 🦠 📄 | @feliciaa/baileys (npm) | unknown | @feliciaa/baileys = 1.0.6 | 無修復版 |
| [GHSA-2gqr-537q-9746](entries/ghsa/GHSA-2gqr-537q-9746) 🦠 📄 | secretinspector (PyPI) | unknown | secretinspector = 0.0.1 | 無修復版 |
| [GHSA-556r-q8fh-pg9c](entries/ghsa/GHSA-556r-q8fh-pg9c) 🦠 📄 | canvas-preview-probe (npm) | unknown | canvas-preview-probe = 1.0.0 | 無修復版 |
| [GHSA-569c-6hfg-fg9f](entries/ghsa/GHSA-569c-6hfg-fg9f) 🦠 📄 | whatalovelyday (PyPI) | unknown | whatalovelyday = 1.0.5 | 無修復版 |
| [GHSA-6xrh-hj5q-wp9c](entries/ghsa/GHSA-6xrh-hj5q-wp9c) 🦠 📄 | config-normalizer-node (npm) | unknown | config-normalizer-node = 1.0.0 | 無修復版 |
| [GHSA-89h4-94h8-hph3](entries/ghsa/GHSA-89h4-94h8-hph3) 🦠 📄 | solidity-test (PyPI) | unknown | solidity-test = 0.1.0 | 無修復版 |
| [GHSA-8p6j-3398-mpfv](entries/ghsa/GHSA-8p6j-3398-mpfv) 🦠 📄 | esbuilder-runner (npm) | unknown | esbuilder-runner = 1.0.0 | 無修復版 |
| [GHSA-9vrq-63g7-64jf](entries/ghsa/GHSA-9vrq-63g7-64jf) 🦠 📄 | referrer-policy-lab (npm) | unknown | referrer-policy-lab = 1.0.0 | 無修復版 |
| [GHSA-ffx2-vw4w-c2qw](entries/ghsa/GHSA-ffx2-vw4w-c2qw) 🦠 📄 | create-shopnex-app (npm) | unknown | create-shopnex-app = 3.56.5 | 無修復版 |
| [GHSA-m6mq-88g3-xf32](entries/ghsa/GHSA-m6mq-88g3-xf32) 🦠 📄 | tsp-client (npm) | unknown | tsp-client = 0.0.1 | 無修復版 |
| [GHSA-qc8j-q5vc-j52v](entries/ghsa/GHSA-qc8j-q5vc-j52v) 🦠 📄 | effect-language-service (npm) | unknown | effect-language-service = 1.0.0 | 無修復版 |
| [GHSA-w9qc-3mh2-j3cf](entries/ghsa/GHSA-w9qc-3mh2-j3cf) 🦠 📄 | @npsin-oreo/design-system (npm) | unknown | @npsin-oreo/design-system = 0.0.1 | 無修復版 |
| [GHSA-wh7j-gvcm-q876](entries/ghsa/GHSA-wh7j-gvcm-q876) 🦠 📄 | il-hello-world (PyPI) | unknown | il-hello-world = 999.999.999 | 無修復版 |
| [GHSA-xj4w-7jw7-pc6r](entries/ghsa/GHSA-xj4w-7jw7-pc6r) 🦠 📄 | stealerdiscord (PyPI) | unknown | stealerdiscord = 1.0 | 無修復版 |
| [GHSA-34qx-h6r6-q9p2](entries/ghsa/GHSA-34qx-h6r6-q9p2) 🦠 📄 | eth-account-utils (PyPI) | unknown | eth-account-utils = 1.0.0 | 無修復版 |
| [GHSA-3834-fgf2-m5pw](entries/ghsa/GHSA-3834-fgf2-m5pw) 🦠 📄 | ep_cleantheme (npm) | unknown | ep_cleantheme >= 0 | 無修復版 |
| [GHSA-47hc-75vj-4mpm](entries/ghsa/GHSA-47hc-75vj-4mpm) 🦠 📄 | ungbails (npm) | unknown | ungbails >= 0 | 無修復版 |
| [GHSA-5g3f-29jj-68q2](entries/ghsa/GHSA-5g3f-29jj-68q2) 🦠 📄 | bip39-utils (PyPI) | unknown | bip39-utils = 1.0.0 | 無修復版 |
| [GHSA-7vj6-r4fx-9jh3](entries/ghsa/GHSA-7vj6-r4fx-9jh3) 🦠 📄 | ep-theme-clean (npm) | unknown | ep-theme-clean >= 0 | 無修復版 |
| [GHSA-f6c9-8pmr-8fpj](entries/ghsa/GHSA-f6c9-8pmr-8fpj) 🦠 📄 | defi-signer-utils (PyPI) | unknown | defi-signer-utils = 1.0.0 | 無修復版 |
| [GHSA-gxqj-7m3v-r3wj](entries/ghsa/GHSA-gxqj-7m3v-r3wj) 🦠 📄 | furukotest (npm) | unknown | furukotest >= 0 | 無修復版 |
| [GHSA-jp9h-r2jj-mm3x](entries/ghsa/GHSA-jp9h-r2jj-mm3x) 🦠 📄 | @willaimg/yatsp (npm) | unknown | @willaimg/yatsp >= 0 | 無修復版 |
| [GHSA-pghm-7jq7-9438](entries/ghsa/GHSA-pghm-7jq7-9438) 🦠 📄 | @aronnaxlin/hop-linux-x64 (npm) | unknown | @aronnaxlin/hop-linux-x64 = 0.1.0-preview.3 | 無修復版 |
| [GHSA-pwx2-79c7-4ggr](entries/ghsa/GHSA-pwx2-79c7-4ggr) 🦠 📄 | obscura-core (npm) | unknown | obscura-core >= 0 | 無修復版 |
| [GHSA-x65f-qm8g-x429](entries/ghsa/GHSA-x65f-qm8g-x429) 🦠 📄 | eth-keychain-utils (PyPI) | unknown | eth-keychain-utils = 1.0.0 | 無修復版 |
| [GHSA-4hcp-53vx-xh2v](entries/ghsa/GHSA-4hcp-53vx-xh2v) 🦠 📄 | udclient (npm) | unknown | udclient = 7.0.5、= 7.0.6 | 無修復版 |
| [GHSA-76x3-644f-7427](entries/ghsa/GHSA-76x3-644f-7427) 🦠 📄 | web3-wallet-utils (PyPI) | unknown | web3-wallet-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-8vcc-8h3w-hhwm](entries/ghsa/GHSA-8vcc-8h3w-hhwm) 🦠 📄 | walletconnect-utils (PyPI) | unknown | walletconnect-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-f43r-7rxj-728v](entries/ghsa/GHSA-f43r-7rxj-728v) 🦠 📄 | eth-signer-utils (PyPI) | unknown | eth-signer-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-h925-w894-xq27](entries/ghsa/GHSA-h925-w894-xq27) 🦠 📄 | py-eth-keystore (PyPI) | unknown | py-eth-keystore = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-h96r-qp2f-fwr2](entries/ghsa/GHSA-h96r-qp2f-fwr2) 🦠 📄 | py-eth-wallet (PyPI) | unknown | py-eth-wallet = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-mrhw-w77c-ggm2](entries/ghsa/GHSA-mrhw-w77c-ggm2) 🦠 📄 | eth-seed-utils (PyPI) | unknown | eth-seed-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-rgcv-53h9-7vrj](entries/ghsa/GHSA-rgcv-53h9-7vrj) 🦠 📄 | tron-wallet-utils (PyPI) | unknown | tron-wallet-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-v4gw-c97x-h5pm](entries/ghsa/GHSA-v4gw-c97x-h5pm) 🦠 📄 | eth-wallet-utils (PyPI) | unknown | eth-wallet-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-v4xv-jqh7-hmrc](entries/ghsa/GHSA-v4xv-jqh7-hmrc) 🦠 📄 | eth-keystore-utils (PyPI) | unknown | eth-keystore-utils = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-w2xm-c8g6-f7ww](entries/ghsa/GHSA-w2xm-c8g6-f7ww) 🦠 📄 | py-solana-wallet (PyPI) | unknown | py-solana-wallet = 1.0.0、= 1.0.1 | 無修復版 |
| [GHSA-3m46-4hpq-p2pj](entries/ghsa/GHSA-3m46-4hpq-p2pj) 🦠 📄 | rowanvale-mica (npm) | unknown | rowanvale-mica = 1.0.0 | 無修復版 |
| [GHSA-3qcj-g3vx-c6hh](entries/ghsa/GHSA-3qcj-g3vx-c6hh) 🦠 📄 | birchmere-dune (npm) | unknown | birchmere-dune = 1.0.0 | 無修復版 |
| [GHSA-4f89-p7cx-r9x8](entries/ghsa/GHSA-4f89-p7cx-r9x8) 🦠 📄 | avelmori (npm) | unknown | avelmori = 1.0.0 | 無修復版 |
| [GHSA-4wfv-j39c-m2mg](entries/ghsa/GHSA-4wfv-j39c-m2mg) 🦠 📄 | heathford-zircon (npm) | unknown | heathford-zircon = 1.0.0 | 無修復版 |
| [GHSA-57w8-mw9h-3hgw](entries/ghsa/GHSA-57w8-mw9h-3hgw) 🦠 📄 | fernwick-opal (npm) | unknown | fernwick-opal = 1.0.0 | 無修復版 |
| [GHSA-73qh-h2gr-gpvf](entries/ghsa/GHSA-73qh-h2gr-gpvf) 🦠 📄 | brackenford-opal (npm) | unknown | brackenford-opal = 1.0.0 | 無修復版 |
| [GHSA-89qp-88x4-cpfx](entries/ghsa/GHSA-89qp-88x4-cpfx) 🦠 📄 | cedarwyn-stone (npm) | unknown | cedarwyn-stone = 1.0.0 | 無修復版 |
| [GHSA-8hf7-4246-ggxg](entries/ghsa/GHSA-8hf7-4246-ggxg) 🦠 📄 | cedarbrook-jasper (npm) | unknown | cedarbrook-jasper = 1.0.0 | 無修復版 |
| [GHSA-8wp8-ff42-r3rh](entries/ghsa/GHSA-8wp8-ff42-r3rh) 🦠 📄 | briarford-calcite (npm) | unknown | briarford-calcite = 1.0.0 | 無修復版 |
| [GHSA-cx58-w74r-xjfw](entries/ghsa/GHSA-cx58-w74r-xjfw) 🦠 📄 | fernmere-quartz (npm) | unknown | fernmere-quartz = 1.0.0 | 無修復版 |
| [GHSA-gcf7-f292-5f4g](entries/ghsa/GHSA-gcf7-f292-5f4g) 🦠 📄 | lumeravi (npm) | unknown | lumeravi = 1.0.0 | 無修復版 |
| [GHSA-h89w-2wv3-jr5c](entries/ghsa/GHSA-h89w-2wv3-jr5c) 🦠 📄 | ashvale-garnet (npm) | unknown | ashvale-garnet = 1.0.0 | 無修復版 |
| [GHSA-hfpr-784h-93jm](entries/ghsa/GHSA-hfpr-784h-93jm) 🦠 📄 | larchwick-jasper (npm) | unknown | larchwick-jasper = 1.0.0 | 無修復版 |
| [GHSA-j7m9-px47-cvjv](entries/ghsa/GHSA-j7m9-px47-cvjv) 🦠 📄 | meravilo (npm) | unknown | meravilo = 1.0.0 | 無修復版 |
| [GHSA-j7wv-hvc3-3r9w](entries/ghsa/GHSA-j7wv-hvc3-3r9w) 🦠 📄 | copperwick-jade (npm) | unknown | copperwick-jade = 1.0.0 | 無修復版 |
| [GHSA-jg79-7g6p-w777](entries/ghsa/GHSA-jg79-7g6p-w777) 🦠 📄 | alderquay-mist (npm) | unknown | alderquay-mist = 1.0.0 | 無修復版 |
| [GHSA-jgwg-9563-62vj](entries/ghsa/GHSA-jgwg-9563-62vj) 🦠 📄 | hazelreach-slate (npm) | unknown | hazelreach-slate = 1.0.0 | 無修復版 |
| [GHSA-pwrg-pw9p-mvrw](entries/ghsa/GHSA-pwrg-pw9p-mvrw) 🦠 📄 | mapleford-onyx (npm) | unknown | mapleford-onyx = 1.0.0 | 無修復版 |
| [GHSA-q3j6-vrcj-8599](entries/ghsa/GHSA-q3j6-vrcj-8599) 🦠 📄 | foxmere-alabaster (npm) | unknown | foxmere-alabaster = 1.0.0 | 無修復版 |
| [GHSA-r29g-g54g-gpc9](entries/ghsa/GHSA-r29g-g54g-gpc9) 🦠 📄 | ivydale-citrine (npm) | unknown | ivydale-citrine = 1.0.0 | 無修復版 |
| [GHSA-w5qv-h3pv-qj77](entries/ghsa/GHSA-w5qv-h3pv-qj77) 🦠 📄 | alderfen-opal (npm) | unknown | alderfen-opal = 1.0.0 | 無修復版 |
| [GHSA-w983-rxrm-9j5h](entries/ghsa/GHSA-w983-rxrm-9j5h) 🦠 📄 | elmstead-beryl (npm) | unknown | elmstead-beryl = 1.0.0 | 無修復版 |
| [GHSA-wvxv-j9rq-f837](entries/ghsa/GHSA-wvxv-j9rq-f837) 🦠 📄 | hawthornbank-beryl (npm) | unknown | hawthornbank-beryl = 1.0.0 | 無修復版 |
| [GHSA-x5p8-8q24-hf3v](entries/ghsa/GHSA-x5p8-8q24-hf3v) 🦠 📄 | meadowquay-flint (npm) | unknown | meadowquay-flint = 1.0.0 | 無修復版 |
| [GHSA-xvv8-g2x3-322h](entries/ghsa/GHSA-xvv8-g2x3-322h) 🦠 📄 | birchmere-agate (npm) | unknown | birchmere-agate = 1.0.0 | 無修復版 |
| [GHSA-4j5q-4x66-hjm7](entries/ghsa/GHSA-4j5q-4x66-hjm7) 🦠 📄 | cli-anything-adguardhome (pip) | unknown | cli-anything-adguardhome = 0.1.0 | 無修復版 |
| [GHSA-5g3g-m2qw-g892](entries/ghsa/GHSA-5g3g-m2qw-g892) 🦠 📄 | pyhrev202 (pip) | unknown | pyhrev202 = 1.0.0 | 無修復版 |
| [GHSA-5p28-24m3-2v4w](entries/ghsa/GHSA-5p28-24m3-2v4w) 🦠 📄 | pyhrev209 (pip) | unknown | pyhrev209 = 1.0.0 | 無修復版 |
| [GHSA-894w-p6f5-8948](entries/ghsa/GHSA-894w-p6f5-8948) 🦠 📄 | pyhrev204 (pip) | unknown | pyhrev204 = 1.0.0 | 無修復版 |
| [GHSA-8hv7-rfr7-wr5c](entries/ghsa/GHSA-8hv7-rfr7-wr5c) 🦠 📄 | pyhrev210 (pip) | unknown | pyhrev210 = 1.0.0 | 無修復版 |
| [GHSA-992m-8w26-2mxp](entries/ghsa/GHSA-992m-8w26-2mxp) 🦠 📄 | alphaevo (pip) | unknown | alphaevo = 0.1.0 | 無修復版 |
| [GHSA-9p5g-r3cr-294q](entries/ghsa/GHSA-9p5g-r3cr-294q) 🦠 📄 | pyhrev207 (pip) | unknown | pyhrev207 = 1.0.0 | 無修復版 |
| [GHSA-gvhf-wh52-f7cw](entries/ghsa/GHSA-gvhf-wh52-f7cw) 🦠 📄 | pyhrev205 (pip) | unknown | pyhrev205 = 1.0.0 | 無修復版 |
| [GHSA-j2v4-x6xx-hx7g](entries/ghsa/GHSA-j2v4-x6xx-hx7g) 🦠 📄 | pyhrev211 (pip) | unknown | pyhrev211 = 1.0.0 | 無修復版 |
| [GHSA-j4c6-5x77-5366](entries/ghsa/GHSA-j4c6-5x77-5366) 🦠 📄 | auto-edit-video (pip) | unknown | auto-edit-video = 0.1.0 | 無修復版 |
| [GHSA-p455-4vr2-7333](entries/ghsa/GHSA-p455-4vr2-7333) 🦠 📄 | pyhrev206 (pip) | unknown | pyhrev206 = 1.0.0 | 無修復版 |
| [GHSA-q5w2-4p88-fmhx](entries/ghsa/GHSA-q5w2-4p88-fmhx) 🦠 📄 | pyhrev208 (pip) | unknown | pyhrev208 = 1.0.0 | 無修復版 |
| [GHSA-rgr2-r7v5-56gj](entries/ghsa/GHSA-rgr2-r7v5-56gj) 🦠 📄 | azlin (pip) | unknown | azlin = 0.1.0 | 無修復版 |
| [GHSA-x8h3-hqjj-246x](entries/ghsa/GHSA-x8h3-hqjj-246x) 🦠 📄 | accelerateeinops (pip) | unknown | accelerateeinops = 0.1.0 | 無修復版 |
| [GHSA-5vq3-8wpv-45x2](entries/ghsa/GHSA-5vq3-8wpv-45x2) 🦠 📄 | raster-svg (npm) | unknown | raster-svg > 0 | 無修復版 |
| [GHSA-64mr-p4mj-7j7x](entries/ghsa/GHSA-64mr-p4mj-7j7x) 🦠 📄 | @keirabail/why (npm) | unknown | @keirabail/why = 1.0.1 | 無修復版 |
| [GHSA-9g4h-3pqf-g6gj](entries/ghsa/GHSA-9g4h-3pqf-g6gj) 🦠 📄 | raster-run (npm) | unknown | raster-run > 0 | 無修復版 |
| [GHSA-c455-86ph-j4gx](entries/ghsa/GHSA-c455-86ph-j4gx) 🦠 📄 | supunfernando-vip-baileys (npm) | unknown | supunfernando-vip-baileys = 0.0.8, = 0.0.9, = 0.0.10 | 無修復版 |
| [GHSA-v669-wf9w-hvqc](entries/ghsa/GHSA-v669-wf9w-hvqc) 🦠 📄 | @jetavie404/why (npm) | unknown | @jetavie404/why = 0.0.2 | 無修復版 |
| [GHSA-wfxq-5mrh-w462](entries/ghsa/GHSA-wfxq-5mrh-w462) 🦠 📄 | raster-decode (npm) | unknown | raster-decode > 0 | 無修復版 |

### Database (67)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-118383](entries/2026/110000/CVE-2026-118383) | MongoDB Server replication | 4.0 9.5 (MongoDB); 3.1 9.0 (MongoDB); 3.1 10.0 (NVD) | 8.0.x before 8.0.37 (8.0.34 tested); 8.2.12 still reproduced at collection time | 8.0.37 (SERVER-138175, SERVER-138119) |
| [CVE-2026-116366](entries/2026/110000/CVE-2026-116366) | ClickHouse Server | 4.0 9.5 (ClickHouse) | ClickHouse 26.3 < 26.3.62.3-lts, 26.8 < 26.8.36.3-lts, 26.9 < 26.9.27.3-stable, 26.10 < 26.10.3.7-stable | 26.3.62.3-lts / 26.8.36.3-lts / 26.9.27.3-stable / 26.10.3.7-stable (2026-10-30) |
| [CVE-2026-13078](entries/2026/010000/CVE-2026-13078) | MongoDB Server | 3.1 7.7 (MongoDB); 4.0 6.3 (MongoDB) | MongoDB Server 7.0 before 7.0.39, 8.0 before 8.0.28, 8.2 before 8.2.12, 8.3 before 8.3.7 | 7.0.39, 8.0.28, 8.2.12, 8.3.7 |
| [CVE-2026-73504](entries/2026/070000/CVE-2026-73504) | cassandra-jdbc-wrapper | 3.1 5.5 (GHSA) | cassandra-jdbc-wrapper < 4.16.4; >= 5.0.0, < 5.0.2 | 4.16.4 / 5.0.2 |
| [CVE-2026-116244](entries/2026/110000/CVE-2026-116244) | pgAdmin 4 | 3.1 9.6 (NVD); 4.0 7.1 (PostgreSQL) | pgAdmin 4 ≤ 9.18 | 9.19 (2026-10-29) |
| [CVE-2026-126837](entries/2026/120000/CVE-2026-126837) | MongoDB Node.js driver | 4.0 9.1 (MongoDB); 3.1 7.4 (MongoDB) | MongoDB Node.js driver 3.3.3 to < 7.8.0 | 7.8.0 |
| [CVE-2026-119179](entries/2026/110000/CVE-2026-119179) | MongoDB Node.js driver | 4.0 8.3 (MongoDB); 3.1 7.0 (MongoDB) | mongodb >= 6.11.0 < 6.22.0 and >= 7.0.0 < 7.8.0 | 6.22.0 / 7.8.0 |
| [CVE-2026-115290](entries/2026/110000/CVE-2026-115290) | Elasticsearch | 3.1 7.5 (GHSA) | Elasticsearch 8.10.0–8.19.23, 9.0.0–9.4.8, 9.5.0–9.5.5 (remote_cluster_server enabled) | 8.19.24 / 9.4.9 / 9.5.6 |
| [CVE-2026-126755](entries/2026/120000/CVE-2026-126755) | ArangoDB | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | ArangoDB <3.12.11 | 3.12.11 |
| [CVE-2026-116331](entries/2026/110000/CVE-2026-116331) | PostgreSQL | 3.1 8.8 (PostgreSQL) | PostgreSQL < 18.7, 17.12, 16.16, 15.20, 14.25 | 18.7 / 17.12 / 16.16 / 15.20 / 14.25 |
| [CVE-2026-6460](entries/2026/000000/CVE-2026-6460) | PostgreSQL | 3.1 8.8 (PostgreSQL) | PostgreSQL < 18.7, 17.12, 16.16, 15.20, 14.25 | 18.7 / 17.12 / 16.16 / 15.20 / 14.25 |
| [CVE-2026-134292](entries/2026/130000/CVE-2026-134292) | SurrealDB | 4.0 9.3 (NVD); 3.1 9.8 (NVD) | < 4.0.0 | 4.0.0 |
| [CVE-2026-134337](entries/2026/130000/CVE-2026-134337) | ArcadeDB | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | ArcadeDB native-image server builds 26.8.1 before 26.11.1 | 26.11.1 |
| [CVE-2026-134293](entries/2026/130000/CVE-2026-134293) | SurrealDB | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | SurrealDB 3.1.0 before 4.0.0 | 4.0.0 |
| [CVE-2026-134295](entries/2026/130000/CVE-2026-134295) | SurrealDB | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | SurrealDB 3.0.0 before 4.0.0 | 4.0.0 |
| [CVE-2026-134300](entries/2026/130000/CVE-2026-134300) | SurrealDB | 4.0 7.2 (VulnCheck); 3.1 8.1 (VulnCheck) | SurrealDB 2.2.0 before 4.0.0 | 4.0.0 |
| [CVE-2026-134309](entries/2026/130000/CVE-2026-134309) | SurrealDB | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | SurrealDB 1.0.0 before 4.0.0 | 4.0.0 |
| [CVE-2026-134803](entries/2026/130000/CVE-2026-134803) | DBHub | 3.1 8.1 (VulnCheck); 4.0 7.2 (VulnCheck) | DBHub before 1.7.0 | 1.7.0 |
| [CVE-2026-134841](entries/2026/130000/CVE-2026-134841) | pgjdbc (PostgreSQL JDBC Driver) | 3.1 8.1 (pgjdbc) | pgjdbc < 42.7.15 | 42.7.15 |
| [CVE-2026-134842](entries/2026/130000/CVE-2026-134842) | pgjdbc (PostgreSQL JDBC Driver) | 3.1 8.1 (pgjdbc) | pgjdbc < 42.7.15 (preferQueryMode=simple and standard_conforming_strings=off) | 42.7.15 |
| [CVE-2026-132660](entries/2026/130000/CVE-2026-132660) 📄 | Postgres Enterprise Manager (PEM) | 4.0 9.4 (EDB) | PEM 7.6.0–10.6.1 (before 10.6.1) | 10.6.1 |
| [CVE-2026-25243](entries/2026/020000/CVE-2026-25243) 📄 | Redis | 4.0 7.7 (GHSA); 3.1 8.8 (NVD) | All Redis OSS/CE releases (Redis Software up to and including 8.0.6) | 6.2.22, 7.2.14, 7.4.9, 8.2.6, 8.4.3, 8.6.3 |
| [CVE-2026-101501](entries/2026/100000/CVE-2026-101501) 📄 | Trusted Answer Search | 3.1 9.9 (Oracle) | Oracle Trusted Answer Search 26.1 | October 2026 Critical Patch Update |
| [CVE-2026-101503](entries/2026/100000/CVE-2026-101503) 📄 | Trusted Answer Search | 3.1 9.9 (Oracle) | Oracle Trusted Answer Search 26.1 | October 2026 Critical Patch Update |
| [CVE-2026-101528](entries/2026/100000/CVE-2026-101528) 📄 | Enterprise Manager for Oracle Database | 3.1 9.9 (Oracle) | Oracle Enterprise Manager for Oracle Database 13.5、24.1 | October 2026 Critical Patch Update |
| [CVE-2026-116238](entries/2026/110000/CVE-2026-116238) 📄 | pgAdmin 4 | 3.1 8.1 (pgAdmin); 4.0 9.2 (pgAdmin) | pgAdmin 4 < 9.19（伺服器模式；桌面模式不受影響） | 9.19 |
| [CVE-2026-119923](entries/2026/110000/CVE-2026-119923) 📄 | Babelfish for PostgreSQL | 3.1 9.8 (GHSA); 4.0 9.3 (GHSA) | Babelfish for PostgreSQL 1.0–1.5、2.1–2.15、3.1–3.12、4.0–4.8、5.1–5.4；Amazon Aurora PostgreSQL 含 Babelfish | Babelfish 4.10 / 5.6 / 6.1 或更新版本 |
| [CVE-2026-133464](entries/2026/130000/CVE-2026-133464) 📄 | SeaweedFS | 3.1 9.1 (GHSA) | SeaweedFS < 4.46（SFTP 伺服器 FileStore.ValidatePassword） | 4.46 |
| [CVE-2026-135145](entries/2026/130000/CVE-2026-135145) 📄 | MongoDB Laravel integration | 3.1 8.1 (MongoDB); 4.0 7.6 (MongoDB) | MongoDB Laravel 整合中使用 morphMap 或 getMorphClass() 覆寫的應用（morphToMany 關聯查詢輔助 handleMorphToMany） |  |
| [CVE-2026-135147](entries/2026/130000/CVE-2026-135147) 📄 | MongoDB PHP integration | 3.1 8.2 (MongoDB); 4.0 8.3 (MongoDB) | MongoDB PHP 整合查詢建構器的 bulk counter-update 輔助（外部輸入可被解讀為查詢運算式） |  |
| [CVE-2026-18408](entries/2026/010000/CVE-2026-18408) 📄 | PostgreSQL | 3.1 8.8 (PostgreSQL) | PostgreSQL 18.6、17.11、16.15、15.19、14.24 之前版本 | 18.6 / 17.11 / 16.15 / 15.19 / 14.24 |
| [CVE-2026-18692](entries/2026/010000/CVE-2026-18692) 📄 | MongoDB Server | 3.1 8.8 (MongoDB); 4.0 7.7 (MongoDB) | MongoDB Server（具 timeseries 集合者） | unknown |
| [CVE-2026-19385](entries/2026/010000/CVE-2026-19385) 📄 | PostgreSQL pg_dump | 3.1 8.8 (PostgreSQL) | PostgreSQL 18.6 之前、17.11 之前、16.15 之前、15.19 之前、14.24 之前 | 18.6、17.11、16.15、15.19、14.24 |
| [CVE-2014-3120](entries/2014/000000/CVE-2014-3120) | Elasticsearch | 3.1 8.1 (NVD) | Elasticsearch 1.2 之前版本（預設組態開啟動態腳本） | Elasticsearch 1.2 |
| [CVE-2026-66803](entries/2026/060000/CVE-2026-66803) | Azure Cosmos DB | 3.1 10.0 (Microsoft) | Azure Cosmos DB | unknown |
| [CVE-2026-71057](entries/2026/070000/CVE-2026-71057) 📄 | Oracle BI Publisher | 3.1 8.5 (Oracle) | Oracle BI Publisher 8.2.0.0.0、12.2.1.4.0、26.1.0.0.0 | unknown |
| [CVE-2026-71059](entries/2026/070000/CVE-2026-71059) 📄 | Oracle BI Publisher | 3.1 9.9 (Oracle) | Oracle BI Publisher 8.2.0.0.0、26.1.0.0.0 | unknown |
| [CVE-2026-71062](entries/2026/070000/CVE-2026-71062) 📄 | Oracle Database Server | 3.1 8.5 (Oracle) | Oracle Database Server RDBMS 23.4.0–23.26.3 | unknown |
| [CVE-2026-138223](entries/2026/130000/CVE-2026-138223) 📄 | Databasement | 4.0 10.0 (VulnDB); 3.1 10.0 (VulnDB) | David-Crty Databasement ≤ 1.7.12 | 1.7.13 |
| [CVE-2026-72642](entries/2026/070000/CVE-2026-72642) 📄 | Elasticsearch | 3.1 8.8 (Elastic) | Elasticsearch 8.x < 8.19.20、9.x < 9.4.5 | 8.19.20 / 9.4.5 / 9.5.1 |
| [CVE-2026-83397](entries/2026/080000/CVE-2026-83397) 📄 | Oracle Data Integrator | 3.1 9.8 (Oracle) | Oracle Data Integrator 12.2.1.4.0、14.1.2.0.0（Console / Repository Explorer 元件） | unknown |
| [CVE-2026-85886](entries/2026/080000/CVE-2026-85886) 📄 | Microsoft SQL Server | 3.1 8.5 (Microsoft) | SQL Server 2017、2019、2022（受影響組建見 CPE 範圍） | 14.0.2140.2、14.0.3560.2、15.0.2200.2、15.0.4500.2、16.0.1210.3、16.0.4305.5（依版本分支） |
| [CVE-2026-91499](entries/2026/090000/CVE-2026-91499) 📄 | Oracle Database Server | 3.1 8.8 (Oracle) | Oracle Database Server 23.4.0–23.26.3（RDBMS 元件） | unknown |
| [CVE-2026-91563](entries/2026/090000/CVE-2026-91563) 📄 | Oracle OLAP | 3.1 8.8 (Oracle) | Oracle Database Server 19.3–19.32、21.3–21.23、23.4.0–23.26.3（OLAP 元件） | unknown |
| [CVE-2026-91637](entries/2026/090000/CVE-2026-91637) 📄 | Oracle Essbase | 3.1 9.9 (Oracle) | Oracle Essbase 21.8.3.0.0（Security 元件） | unknown |
| [CVE-2026-91638](entries/2026/090000/CVE-2026-91638) 📄 | Oracle Essbase | 3.1 9.9 (Oracle) | Oracle Essbase 21.8.3.0.0（Security 元件） | unknown |
| [CVE-2026-134019](entries/2026/130000/CVE-2026-134019) 📄 | PyTables | 3.1 9.8 (GHSA) | PyTables（tables）3.11.1 及之前版本（tables/attributeset.py 自動 unpickle） | 3.12（新增 allow_pickle=False 選項，但預設仍自動 unpickle；預計 3.13 預設關閉） |
| [CVE-2026-9203](entries/2026/000000/CVE-2026-9203) 📄 | Progress MarkLogic Server | 3.1 8.5 (Progress) | Progress MarkLogic Server 11.3.6 之前、12.0.3 之前版本 | 11.3.6、12.0.3 |
| [CVE-2026-91651](entries/2026/090000/CVE-2026-91651) 📄 | Oracle Essbase | 3.1 8.5 (Oracle) | Oracle Essbase 21.8.3.0.0（Essbase Web Platform 元件） | unknown |
| [CVE-2026-91658](entries/2026/090000/CVE-2026-91658) 📄 | Oracle Essbase | 3.1 9.9 (Oracle) | Oracle Essbase 21.8.3.0.0（Security 元件） | unknown |
| [CVE-2026-91663](entries/2026/090000/CVE-2026-91663) 📄 | Oracle Essbase | 3.1 9.9 (Oracle) | Oracle Essbase 21.8.3.0.0（Security 元件，T3／IIOP） | unknown |
| [CVE-2026-91665](entries/2026/090000/CVE-2026-91665) 📄 | Oracle Essbase | 3.1 9.8 (Oracle) | Oracle Essbase 21.8.3.0.0（Security 元件） | unknown |
| [CVE-2026-91668](entries/2026/090000/CVE-2026-91668) 📄 | Oracle Data Integrator | 3.1 8.8 (Oracle) | Oracle Data Integrator 12.2.1.4.0、14.1.2.0.0（Dictionary Repository 元件） | unknown |
| [CVE-2026-139877](entries/2026/130000/CVE-2026-139877) 📄 | mysql2 | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | mysql2 3.25.0 之前 | 3.25.0 |
| [CVE-2026-136155](entries/2026/130000/CVE-2026-136155) | Valkey | 3.1 8.8 (Valkey) | Valkey 9.1.0–9.1.1 |  |
| [CVE-2026-136156](entries/2026/130000/CVE-2026-136156) | Valkey | 3.1 8.8 (Valkey) | Valkey <7.2.15、8.0.x <8.0.12、8.1.x <8.1.11、9.0.x <9.0.7、9.1.x <9.1.3、9.2.0-rc1（叢集模式） | 7.2.15、8.0.12、8.1.11、9.0.7、9.1.3 |
| [CVE-2026-136158](entries/2026/130000/CVE-2026-136158) | Valkey JSON | 3.1 8.8 (Valkey) | Valkey JSON 1.0.0–1.0.2 |  |
| [CVE-2026-142181](entries/2026/140000/CVE-2026-142181) | Dgraph | 4.0 8.8 (VulnCheck); 3.1 8.6 (VulnCheck) | Dgraph 25.4.0 through 25.5.1 |  |
| [CVE-2026-75119](entries/2026/070000/CVE-2026-75119) | IBM iDb2 Mirror for i | 3.1 9.8 (psirt@us.ibm.com) | IBM iDb2 Mirror for i 7.4、7.5、7.6 | 未載明（IBM 通告 node/7298833） |
| [CVE-2026-142651](entries/2026/140000/CVE-2026-142651) | WhoDB | 3.1 8.6 (security-advisories@github.com) | WhoDB 0.47.0 - 0.133.x | 0.134.0 |
| [CVE-2026-144665](entries/2026/140000/CVE-2026-144665) 📄 | Supabase Studio | 3.1 8.8 (NVD) | Supabase Studio commit 0433eeb5f5cc 之前（supabase/studio Docker image 2026.06.01-sha-a4334a2 之前） | commit 0433eeb5f5cc（supabase/studio Docker image 2026.06.01-sha-a4334a2） |
| [CVE-2026-145157](entries/2026/140000/CVE-2026-145157) 📄 | orange-orm | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | 5.6.1 之前 | 5.6.1 |
| [CVE-2026-145810](entries/2026/140000/CVE-2026-145810) 📄 | NebulaGraph | 3.1 9.8 (GHSA); 4.0 9.3 (NVD) | through 3.8.0 | 上游未發佈修復版 |
| [CVE-2026-23479](entries/2026/020000/CVE-2026-23479) 📄 | Redis | 3.1 8.8 (NVD); 4.0 7.7 (GHSA) | redis-server 7.2.0 至 8.6.3 之前版本 | 8.6.3 |
| [CVE-2026-149921](entries/2026/140000/CVE-2026-149921) 📄 | PyMongo | 3.1 9.1 (MongoDB); 4.0 8.3 (MongoDB) | PyMongo >= 4.12, < 4.20.2 | 4.20.3 |
| [CVE-2026-127507](entries/2026/120000/CVE-2026-127507) 📄 | Oracle Database XML DB (XDB) | 3.1 9.8 (Oracle) | 19.3–19.32、21.3–21.24、23.4.0–23.26.3 | 19.33 / 23.26.4（21.x 隨 2026-12 CSPU） |
| [CVE-2025-46337](entries/2025/040000/CVE-2025-46337) 🔥 📄 | ADOdb (PostgreSQL driver) | 3.1 10.0 (GHSA) | adodb/adodb-php ≤5.22.8 | 5.22.9 |

### OS / System / DevOps (228)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-65094](entries/2026/060000/CVE-2026-65094) | NVIDIA VIRTIO-Net for BlueField | 3.1 9.0 (NVIDIA) | NVIDIA VIRTIO-Net GA <25.10.6; LTS25 <25.10.2; LTS24 <24.10.50; LTS23 1.7.21 and older (BlueField-3) | 25.10.6 (GA) / 25.10.2 (LTS25) / 24.10.50 (LTS24) / 23.10.23 (LTS23) |
| [CVE-2026-74127](entries/2026/070000/CVE-2026-74127) | AMD Platform Security Processor (PSP) boot ROM | 4.0 9.4 (AMD) | AMD Zen 1 / Zen+ processors (PSP boot ROM) | No fix planned (AMD: boot ROM immutable) |
| [CVE-2024-10441](entries/2024/010000/CVE-2024-10441) 🔥 | Synology DSM/BSM synoplugind | 3.1 9.8 (Synology) | DSM 6.2.4–7.2.2 and BSM/DSMUC branches before the 2024-11 smallfix | DSM 7.2.2-72806-1 / 7.2.1-69057-6 / 7.2-64570-4 / 7.1.1-42962-7 / 6.2.4-25556-8; BeeStation OS 1.1-65374; DSMUC 3.1.4-23079 |
| [CVE-2026-124194](entries/2026/120000/CVE-2026-124194) 🔥 | Microsoft Outlook | 3.1 6.5 (Microsoft) | Microsoft 365 Apps 版經典 Outlook、Office LTSC 2021/2024（2026-11-10 前構建） | 2026 年 11 月 10 日 Patch Tuesday Office 更新 |
| [CVE-2026-115731](entries/2026/110000/CVE-2026-115731) 📄 | Puppet / OpenVox Server | 4.0 9.4 (Perforce); 3.1 9.9 (NVD) | Puppet Enterprise 2023.8.0–<2023.8.13、2025.0.0–<2025.12.1、2026.0.0–<2026.0.1；OpenVox Server ≤ 9.1.0 / ≤ 8.17.0；OpenVox Agent ≤ 9.2.0 / ≤ 8.31.1 | Puppet Enterprise 2023.8.13 / 2025.12.1 / 2026.0.1；OpenVox Server 9.2.0 / 8.18.0；OpenVox Agent 9.3.0 / 8.32.0；Puppet Core 9.1.3 / 8.22.2 |
| [CVE-2026-98432](entries/2026/090000/CVE-2026-98432) | Linux kernel TCP | 3.1 9.8 (Linux kernel) | Linux kernel since 4.4 (IPv4 TCP) | 6.6.159 and later stable releases (two kfree_rcu() calls) |
| [CVE-2026-76954](entries/2026/070000/CVE-2026-76954) | Synology DSM Auth API | 3.1 9.8 (Synology) | DSM <= 7.2.1-69057-12, 7.2.2-72806, 7.3.2-86009, 7.4.1-90080 | 7.2.1-69057-13, 7.2.2-72806-10, 7.3.2-86009-5, 7.4.1-90080-1 (Synology-SA-26:19) |
| [CVE-2026-124552](entries/2026/120000/CVE-2026-124552) | Webmin Shorewall modules | 4.0 4.8 (VulnCheck); 3.1 4.8 (VulnCheck) | Webmin through 2.670 | Post-2.670 (upstream commit 01b988dbf, webmin/webmin#2908) |
| [CVE-2026-104623](entries/2026/100000/CVE-2026-104623) | SUSE Rancher Manager | 3.1 6.3 (SUSE) | Rancher Manager 2.11.0-2.11.18, 2.12.0-2.12.14, 2.13.0-2.13.10, 2.14.0-2.14.6, 2.15.0-2.15.2 (and older) | 2.11.19 / 2.12.15 / 2.13.11 / 2.14.7 / 2.15.3 |
| [CVE-2026-105437](entries/2026/100000/CVE-2026-105437) | Git three-way merge | 3.1 7.5 (GitLab) | Git <= 2.56.0 (and the 2.50-2.55 series) | Git 2.56.1, and 2.50.2 / 2.51.3 / 2.52.1 / 2.53.1 / 2.54.1 / 2.55.1 |
| [CVE-2026-53362](entries/2026/050000/CVE-2026-53362) | Linux kernel IPv6 fragmentation | 3.1 7.8 (Linux kernel) | Linux kernel 6.12.x (CentOS Stream 10 / RHEL 10, e.g. 6.12.0-242.el10); __ip6_append_data() paged-allocation path | upstream commit 38becddc (fix in stable trees) |
| [CVE-2026-97229](entries/2026/090000/CVE-2026-97229) | GitLab CE/EE | 3.1 10.0 (GitLab) | GitLab CE/EE 19.2 before 19.2.8, 19.3 before 19.3.5, 19.4 before 19.4.2 | 19.2.8, 19.3.5, 19.4.2 |
| [CVE-2026-110264](entries/2026/110000/CVE-2026-110264) | GitLab CE/EE | 3.1 10.0 (GitLab) | GitLab CE/EE 7.0 before 18.11.13, 19.0 before 19.0.10, 19.1 before 19.1.9, 19.2 before 19.2.9, 19.3 before 19.3.6, 19.4 before 19.4.3 | 18.11.13, 19.0.10, 19.1.9, 19.2.9, 19.3.6, 19.4.3, 19.5.1 |
| [CVE-2026-112611](entries/2026/110000/CVE-2026-112611) | Apple CoreGraphics PDF | 3.1 6.1 (NVD) | iOS before 27.2 / 26.7.2, iPadOS before 27.2 / 26.7.2, macOS before 15.8.2 / 26.7.2 | iOS 27.2 / 26.7.2, macOS Sequoia 15.8.2 / Tahoe 26.7.2 |
| [CVE-2026-99288](entries/2026/090000/CVE-2026-99288) | Linux kernel TCP | 3.1 5.9 (NVD) | Linux kernel with vulnerable TCP ehash lookup (before upstream commit 4e2b3ef19e0e) | Upstream commit 4e2b3ef19e0e (inet: reject unhashed sockets during established lookups) |
| [CVE-2026-129987](entries/2026/120000/CVE-2026-129987) | Dokploy | 3.1 9.9 (GHSA) | Dokploy < 0.31.1 (v0.29.0-v0.31.0 per upstream version archaeology) | 0.31.1 |
| [CVE-2026-43499](entries/2026/040000/CVE-2026-43499) | Linux kernel rtmutex | 3.1 7.8 (Linux kernel) | Linux kernel rtmutex path (PoC targets 4.14.186+ on realme RMX3031/MT6893) |  |
| [CVE-2026-112477](entries/2026/110000/CVE-2026-112477) | Apple iOS IOSurface | 3.1 7.0 (NVD) | iOS 26.x (tested on iOS 26.4, arm64e) | iOS 26.7.2 / iPadOS 26.7.2 |
| [CVE-2026-130587](entries/2026/130000/CVE-2026-130587) | OpenFunction | 3.1 9.9 (GHSA) | OpenFunction through 1.2.0 | no vendor fix (upstream issue #532 OPEN) |
| [CVE-2026-126978](entries/2026/120000/CVE-2026-126978) | Philips Hue Bridge | 3.0 8.8 (GHSA) | Philips Hue Bridge gen 2 and gen 3 (all firmware prior to patch) | no fixed version published |
| [CVE-2026-126979](entries/2026/120000/CVE-2026-126979) | Philips Hue Bridge | 3.0 8.8 (GHSA) | Philips Hue Bridge gen 2 and gen 3 (all firmware prior to patch) | no fixed version published |
| [CVE-2026-130335](entries/2026/130000/CVE-2026-130335) | Info-ZIP Zip | 3.1 2.9 (MITRE) | Info-ZIP Zip 3.0, 3.1 beta–3.1c | Debian zip/3.0-16 (quote_arg fix) |
| [CVE-2026-121529](entries/2026/120000/CVE-2026-121529) | FortiClient | 3.1 9.6 (GHSA); 3.1 9.1 (Fortinet) | FortiClient Windows / Windows PAM 7.4.0–7.4.7, 7.2.0–7.2.14; FortiClient Mac 7.4.0–7.4.7 | 7.4.8 / 7.2.15 |
| [CVE-2026-99273](entries/2026/090000/CVE-2026-99273) | Linux kernel (ksmbd) | unknown | Linux < 7.3.2 with CONFIG_SMB_SERVER | mainline a025c4991a7d8; stable 6.12.117 / 6.18.61 / 7.3.2 |
| [CVE-2026-13043](entries/2026/010000/CVE-2026-13043) | WatchGuard Endpoint Security | 4.0 9.3 (WatchGuard) | WatchGuard Endpoint Security < 8.00.26.0012 (Windows) | 8.00.26.0012 |
| [CVE-2026-133274](entries/2026/130000/CVE-2026-133274) | THC-Hydra | 4.0 7.1 (VulnCheck); 3.1 6.5 (VulnCheck) | THC-Hydra through 9.7 | commit 6ab9ad8 (post-9.7, no release tagged) |
| [CVE-2026-133305](entries/2026/130000/CVE-2026-133305) | sqlmap | 4.0 2.3 (VulnCheck); 3.1 4.3 (VulnCheck) | sqlmap before 1.10.11.89 | 1.10.11.89 |
| [CVE-2026-133189](entries/2026/130000/CVE-2026-133189) | Cinder | 3.1 9.6 (Red Hat) | OpenStack Cinder with SSH-based storage drivers | Upstream patch proposed, no fixed release published (2026-11-19) |
| [CVE-2026-130778](entries/2026/130000/CVE-2026-130778) | Incus | 4.0 10.0 (VulnCheck); 3.1 10.0 (VulnCheck) | Incus <7.6.0 | 7.6.0 / 6.0.9 LTS |
| [CVE-2026-130786](entries/2026/130000/CVE-2026-130786) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 / 6.0.9 LTS |
| [CVE-2026-132891](entries/2026/130000/CVE-2026-132891) | JetBrains TeamCity | 3.1 9.8 (JetBrains) | TeamCity 2026.1 <2026.1.4, 2025.11 <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-123890](entries/2026/120000/CVE-2026-123890) 🔥 | VMware vCenter | 3.1 9.8 (VMware) | vCenter 9.1.x / 9.0.x / 8.0 / 5.x | 9.1.1.0200 / 9.0.2.0200 / 8.0 U3m / 5.2.5 |
| [CVE-2026-132234](entries/2026/130000/CVE-2026-132234) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-132233](entries/2026/130000/CVE-2026-132233) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-132232](entries/2026/130000/CVE-2026-132232) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-132231](entries/2026/130000/CVE-2026-132231) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-130784](entries/2026/130000/CVE-2026-130784) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130780](entries/2026/130000/CVE-2026-130780) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-129991](entries/2026/120000/CVE-2026-129991) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-129316](entries/2026/120000/CVE-2026-129316) | Dokploy | 3.1 9.9 (GHSA) | Dokploy 0.29.13 to <0.31.0 | 0.31.0 |
| [CVE-2026-129986](entries/2026/120000/CVE-2026-129986) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-129989](entries/2026/120000/CVE-2026-129989) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-130759](entries/2026/130000/CVE-2026-130759) | Fleet | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Fleet 4.71.0 to <4.88.2 | 4.88.2 |
| [CVE-2026-130771](entries/2026/130000/CVE-2026-130771) | Incus | 4.0 8.5 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130773](entries/2026/130000/CVE-2026-130773) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-126752](entries/2026/120000/CVE-2026-126752) | Dagu | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Dagu 1.23.0 to <2.0.0 | 2.0.0 |
| [CVE-2026-73969](entries/2026/070000/CVE-2026-73969) | AnsibleForms | 3.1 9.8 (GHSA) | AnsibleForms <6.2.1 | 6.2.1 |
| [CVE-2026-130779](entries/2026/130000/CVE-2026-130779) | Incus | 4.0 8.5 (VulnCheck); 3.1 9.6 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130783](entries/2026/130000/CVE-2026-130783) | Incus | 4.0 9.3 (VulnCheck); 3.1 9.6 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-126088](entries/2026/120000/CVE-2026-126088) | OpenPLC Runtime | 4.0 9.2 (CISA); 3.1 8.1 (CISA) | OpenPLC Runtime <=4.2.4 | 4.3.0 |
| [CVE-2026-111760](entries/2026/110000/CVE-2026-111760) | Git | 3.1 8.0 (GHSA) | Git 2.50.2、2.51.3、2.52.1、2.53.1、2.54.1、2.55.1、2.56.1 之前版本 | 2.50.2、2.51.3、2.52.1、2.53.1、2.54.1、2.55.1、2.56.1 |
| [CVE-2026-97631](entries/2026/090000/CVE-2026-97631) | EDK II | 4.0 9.5 (TianoCore); 3.1 8.8 (Red Hat) | TianoCore EDK II NetworkPkg UefiPxeBcDxe（edk2-stable202608 及更早） | 上游主線 PR #13200/#13302（2026-10-15 合併）；Red Hat RHSA-2026:96240 |
| [CVE-2026-120382](entries/2026/120000/CVE-2026-120382) | Synology DiskStation Manager | 3.1 9.8 (Synology) | DSM before 7.1.1-42962-10 / 7.2.1-69057-14 / 7.2.2-72806-11 / 7.3.2-86009-6 / 7.4.1-90080-2 | 7.4.1-90080-2 / 7.3.2-86009-6 |
| [CVE-2026-77873](entries/2026/070000/CVE-2026-77873) | Lenovo System Update | 4.0 7.0 (Lenovo); 3.1 7.3 (Lenovo) | Lenovo System Update for Windows, tested on 5.08.04.85 | Lenovo System Update 修復版本（LEN-232748） |
| [CVE-2026-77882](entries/2026/070000/CVE-2026-77882) | Lenovo System Update | 4.0 8.5 (Lenovo); 3.1 7.8 (Lenovo) | Lenovo System Update for Windows, tested on 5.08.04.85 | Lenovo System Update 修復版本（LEN-232748） |
| [CVE-2026-99320](entries/2026/090000/CVE-2026-99320) | Linux kernel (IPv6 raw sockets) | 3.1 7.0 (Linux kernel) | Linux kernel with VRF IPv6 output (exploit tuned to kernel 6.1.0-staleroute config) | 上游修復提交 66dfb2cacda7 |
| [CVE-2026-99491](entries/2026/090000/CVE-2026-99491) | Linux kernel (wacom HID driver) | unknown | Linux kernel with wacom HID driver (Android 5.15.178, Redmi K70 vermeer) | 上游修復提交 ef32877368a7（6.12 backport 1178927ffa54） |
| [CVE-2026-41709](entries/2026/040000/CVE-2026-41709) 📄 | VMware ESX | 3.1 2.7 (Broadcom) | VMware ESX 9.1.x.x / 9.0.x.x / 8.0; VMware Cloud Foundation 9.1.x.x / 9.0.x.x / 5.x; VMware Telco Cloud Platform 5.0.x / 5.1.x | ESXi-9.1.0.0-25370933 / ESXi-9.0.2.0100-25595025 / ESXi80U3j-25429389; VCF 5.x 5.2.4; TCP KB449886 (VMSA-2026-0006) |
| [CVE-2026-46300](entries/2026/040000/CVE-2026-46300) 📄 | Linux kernel (net: skbuff) | 3.1 7.8 (NVD) | Linux kernel：skb_try_coalesce() 合併含共享 frag 的 skb 時丟失 SKBFL_SHARED_FRAG 標記的版本（修復前） | 上游修復提交 2f2b16022a2e（net: skbuff: preserve shared-frag marker during coalescing，stable 各分支另有 backport，見 NVD 補丁鏈接） |
| [CVE-2026-93585](entries/2026/090000/CVE-2026-93585) | EasyVista EV Reach Client Agent | 3.1 8.8 (OTRS) | EV Reach Console < 11.0.14.1127 / Agent < 11.0.16 / Server < 11.0.14.1274 | 11.0.14.1127 / 11.0.16 / 11.0.14.1274 |
| [CVE-2026-59309](entries/2026/050000/CVE-2026-59309) | VMware vCenter Server | 3.1 9.8 (VMware) | vCenter 8.0 prior to 8.0 U3k；9.0.x prior to 9.0.2.0100；9.1.x prior to 9.1.0.0200；6.x/7.x 亦受影響且無補丁 | 8.0 U3k；9.0.2.0100；9.1.0.0200 |
| [CVE-2026-88235](entries/2026/080000/CVE-2026-88235) | Windows TrustedInstaller (CBS) | 3.1 7.8 (Microsoft) | Windows (TrustedInstaller.exe / CBS Session COM) |  |
| [CVE-2026-98260](entries/2026/090000/CVE-2026-98260) | Linux kernel (posix-cpu-timers) | 3.1 7.8 (NVD) | Linux kernel 6.12.38 / 6.12.58 (Android 16, Honor MagicPad3 Pro) |  |
| [CVE-2026-123903](entries/2026/120000/CVE-2026-123903) | VMware vCenter | 3.1 9.8 (Broadcom) | VMware vCenter 9.1.x, 9.0.x, 8.0, 7.0, 5.x（VMware Directory Service，vmdir） | 9.1.2 / 9.0.2.0300 / 8.0 U3m / 5.2.5；7.0 需聯繫 Broadcom 支援 |
| [CVE-2026-31431](entries/2026/030000/CVE-2026-31431) 📄 | Linux kernel | 3.1 7.8 (Linux) | Linux kernel built since 2017, before fix commit a664bf3d603d | mainline commit a664bf3d603d |
| [CVE-2026-43284](entries/2026/040000/CVE-2026-43284) 📄 | Linux kernel | 3.1 8.8 (Linux) | Linux kernel 4.11 – 7.0.5 (stable branches fixed at 5.10.255, 5.15.205, 6.1.171, 6.6.138, 6.12.87, 6.18.28, 7.0.5) | 5.10.255, 5.15.205, 6.1.171, 6.6.138, 6.12.87, 6.18.28, 7.0.5 (per stable branch) |
| [CVE-2026-59310](entries/2026/050000/CVE-2026-59310) 📄 | VMware vCenter Server | 3.1 9.8 (Broadcom) | VMware vCenter Server 7.0, 8.0, 9.0.x, 9.1.x (VMware Cloud Foundation, vSphere Foundation, Telco Cloud Platform, Telco Cloud Infrastructure) | 9.1.0.0300; 9.0.2.0100; 8.0 U3k; 8.0 U2f (7.0: contact Broadcom Support under extended support) |
| [CVE-2026-104007](entries/2026/100000/CVE-2026-104007) 📄 | LibreOffice | 4.0 8.5 (The Document Foundation) | LibreOffice 26.2.x（26.2.7 之前）、26.8.x（26.8.2 之前）；需安裝並啟用 Java 執行環境 | 26.2.7 / 26.8.2 |
| [CVE-2026-104692](entries/2026/100000/CVE-2026-104692) 📄 | LibreOffice | 4.0 8.5 (The Document Foundation) | LibreOffice 26.2.x（26.2.7 之前）、26.8.x（26.8.2 之前）；需安裝並啟用 Java 執行環境 | 26.2.7 / 26.8.2 |
| [CVE-2026-96951](entries/2026/090000/CVE-2026-96951) 📄 | Microsoft Windows Shell | 3.1 8.8 (Microsoft) | Windows Shell（Windows 10 / 11、Windows Server 2019 / 2022 / 2025，見 MSRC 更新清單） | 2026-10-13 安全更新（Windows 11 24H2 10.0.26100.9711、25H2 10.0.26200.9711、Windows 10 22H2 10.0.19045.7807 等） |
| [CVE-2026-102490](entries/2026/100000/CVE-2026-102490) 📄 | Zammad | 4.0 9.4 (DIVD); 3.1 7.8 (NVD) | packager.io 打包的 Zammad DEB/RPM 安裝（7.2.2 之前，NVD CPE） | 尚未發布（2026-10-05 通告讀取時仍在制定解決方案） |
| [CVE-2026-110936](entries/2026/110000/CVE-2026-110936) 📄 | Siemens Software Center | 4.0 8.4 (Siemens); 3.1 6.7 (Siemens) | Siemens Software Center V4.0.9.8 之前全部版本 | V4.0.9.8 |
| [CVE-2026-131827](entries/2026/130000/CVE-2026-131827) 📄 | RustDesk Client for Windows | 3.0 7.8 (ZDI) | RustDesk Client for Windows | PR #17040 已合併（2026-11-16，版本號未註明） |
| [CVE-2026-59831](entries/2026/050000/CVE-2026-59831) 📄 | GitHub CLI | 3.1 4.4 (GHSA) | gh 2.10.0–2.95.x | 2.96.0 |
| [CVE-2026-45152](entries/2026/040000/CVE-2026-45152) 📄 | uniget | 3.1 7.8 (GHSA) | uniget prior to 0.27.1 | 0.27.1 |
| [CVE-2026-133842](entries/2026/130000/CVE-2026-133842) 📄 | Flatpak | 3.1 8.2 (GHSA) | Flatpak < 1.18.5；1.19.x < 1.19.3 | 1.18.6；1.19.4 |
| [CVE-2026-112816](entries/2026/110000/CVE-2026-112816) 📄 | LXD / MicroCloud | 4.0 10.0 (Canonical); 3.1 10.0 (GHSA) | LXD < 4.0.15 / < 5.0.11 / < 5.21.9 / < 6.10.1; MicroCloud < 2.1.5 / < 3.4.1 | LXD 4.0.15 / 5.0.11 / 5.21.9 / 6.10.1; MicroCloud 2.1.5 / 3.4.1 |
| [CVE-2026-99362](entries/2026/090000/CVE-2026-99362) 📄 | Linux kernel (nfsd) | 3.1 9.8 (NVD) | Linux kernel 3.16+（自 commit 47ee52986472 起），開啟 nfsd NFSv4.1/4.2 的伺服器 | 5.10.275、5.15.226、6.1.193、6.6.163、6.12.117、6.18.61、7.3.2、7.4-rc1 |
| [CVE-2026-101537](entries/2026/100000/CVE-2026-101537) 📄 | Solaris | 3.1 9.8 (Oracle) | Oracle Solaris 11.4 | October 2026 Critical Patch Update |
| [CVE-2026-103780](entries/2026/100000/CVE-2026-103780) 📄 | PowerProtect Data Domain | 3.1 9.8 (Dell) | PowerProtect Data Domain Feature Release 7.7.1.0–8.8、LTS2024 7.13.1.0–7.13.1.80、LTS2025 8.3.1.0–8.3.1.40、LTS2026 8.6.1.0–8.6.1.20 | 見 Dell DSA-2026-416（各版本線修復版本見通告） |
| [CVE-2026-105769](entries/2026/100000/CVE-2026-105769) 📄 | kaniko | 3.1 9.3 (Chainguard) | kaniko <1.25.20 | 1.25.20 |
| [CVE-2026-110867](entries/2026/110000/CVE-2026-110867) 📄 | Renovate | 4.0 9.0 (VulnCheck); 3.1 8.5 (VulnCheck) | Renovate before 44.60.1 | 44.60.1 |
| [CVE-2026-111094](entries/2026/110000/CVE-2026-111094) 📄 | JetBrains TeamCity | 3.1 9.8 (NVD); 3.1 8.1 (JetBrains) | TeamCity before 2026.2 / 2026.1.4 / 2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-113780](entries/2026/110000/CVE-2026-113780) 📄 | ESP-IDF | 3.1 9.3 (GHSA) | ESP-IDF 5.5.5、6.0.0–6.0.3、6.1.0（ESP32-C5、ESP32-C6、ESP32-C61、ESP32-H2） | 5.5.6；6.0.4、6.1.1（已排定） |
| [CVE-2026-122304](entries/2026/120000/CVE-2026-122304) | Kyverno | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Kyverno 1.17.0 至 1.19.2 之前版本 | 1.19.2 |
| [CVE-2026-122311](entries/2026/120000/CVE-2026-122311) | Kyverno | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Kyverno 1.16.0 至 1.19.2 之前版本 | 1.19.2 |
| [CVE-2026-122313](entries/2026/120000/CVE-2026-122313) | Kyverno | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Kyverno 1.17.0 至 1.19.2 之前版本 | 1.19.2 |
| [CVE-2026-123831](entries/2026/120000/CVE-2026-123831) | JetBrains CLion | 3.1 9.6 (JetBrains) | JetBrains CLion 2026.2 之前版本、2026.1.4 之前版本 | 2026.2 / 2026.1.4 |
| [CVE-2026-123832](entries/2026/120000/CVE-2026-123832) | JetBrains CLion | 3.1 9.6 (JetBrains) | JetBrains CLion 2026.2 之前版本 | 2026.2 |
| [CVE-2026-125370](entries/2026/120000/CVE-2026-125370) 📄 | Kubero | 3.1 9.8 (GHSA); 4.0 9.3 (VulnCheck) | Kubero 3.0.0 through 3.1.1 | unknown |
| [CVE-2026-16687](entries/2026/010000/CVE-2026-16687) 📄 | IBM Power Systems Firmware | 3.1 9.6 (IBM) | IBM Power Systems Firmware FW1120.00、FW1110.00–FW1110.30、FW1060.00–FW1060.80、FW950.00–FW950.H2（ASMI Web 介面） | FW1120.01（1120_167）、FW1110.31（1110_134）或更新版本 |
| [CVE-2026-16862](entries/2026/010000/CVE-2026-16862) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3，IBM PowerVM VIOS 4.1 | AIX 7.2.5 SP13、7.3.2 SP05、7.3.3 SP03、7.3.4 SP02（APAR IJ59566、IJ59565、IJ59564、IJ59563）；VIOS 4.1.0.50、4.1.1.30、4.1.2.20 |
| [CVE-2026-16872](entries/2026/010000/CVE-2026-16872) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3，IBM PowerVM VIOS 4.1 | AIX 7.2.5 SP13、7.3.2 SP05、7.3.3 SP03、7.3.4 SP02（APAR IJ59566、IJ59565、IJ59564、IJ59563）；VIOS 4.1.0.50、4.1.1.30、4.1.2.20 |
| [CVE-2026-16943](entries/2026/010000/CVE-2026-16943) 📄 | IBM AIX | 3.1 8.2 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-16975](entries/2026/010000/CVE-2026-16975) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-16996](entries/2026/010000/CVE-2026-16996) 📄 | IBM AIX | 3.1 8.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17006](entries/2026/010000/CVE-2026-17006) 📄 | IBM AIX | 3.1 8.3 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17029](entries/2026/010000/CVE-2026-17029) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-17060](entries/2026/010000/CVE-2026-17060) 📄 | IBM AIX | 3.1 8.1 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17100](entries/2026/010000/CVE-2026-17100) 📄 | IBM Power Systems Firmware | 3.1 8.2 (IBM) | Power Systems Firmware FW1120.00、FW1110.00–FW1110.30、FW1060.00–FW1060.80、FW950.00–FW950.H2、OP940.00–OP940.a1、OP940.00–OP940.81 | unknown |
| [CVE-2026-17502](entries/2026/010000/CVE-2026-17502) 📄 | IBM i | 3.1 8.6 (IBM); 3.1 7.5 (NVD) | IBM i 7.3、7.4、7.5、7.6 | unknown |
| [CVE-2026-17118](entries/2026/010000/CVE-2026-17118) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17141](entries/2026/010000/CVE-2026-17141) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17145](entries/2026/010000/CVE-2026-17145) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17223](entries/2026/010000/CVE-2026-17223) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-17422](entries/2026/010000/CVE-2026-17422) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.3 (IBM); 3.1 8.8 (NVD) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-18832](entries/2026/010000/CVE-2026-18832) 📄 | IBM AIX / PowerVM VIOS | 3.1 8.8 (IBM); 3.1 9.8 (NVD) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-19449](entries/2026/010000/CVE-2026-19449) 📄 | IBM AIX / PowerVM VIOS | 3.1 8.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-138163](entries/2026/130000/CVE-2026-138163) | Gammu | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | Gammu before 1.45.2 | 1.45.2 |
| [CVE-2025-34028](entries/2025/030000/CVE-2025-34028) 📄 | Command Center (Innovation Release) | 4.0 9.3 (VulnCheck) | Command Center Innovation Release 11.38.0–11.38.19 | 11.38.20 及以上 |
| [CVE-2026-130477](entries/2026/130000/CVE-2026-130477) 📄 | Zephyr RTOS | 3.1 8.8 (Zephyr) | Zephyr >= 1.12.0 | unknown |
| [CVE-2013-2597](entries/2013/000000/CVE-2013-2597) | Qualcomm acdb audio driver | 3.1 8.4 (NVD) | Linux 核心 2.6.x、3.x 的 Qualcomm acdb 音訊驅動（Android MSM 裝置） |  |
| [CVE-2019-1297](entries/2019/000000/CVE-2019-1297) | Microsoft Excel | 3.1 8.8 (NVD) | Microsoft Excel 2010 SP2、2013 SP1、2013 RT SP1、2016 |  |
| [CVE-2022-26925](entries/2022/020000/CVE-2022-26925) | Windows LSA | 3.1 8.1 (Microsoft) | Windows 10／11、Windows Server 2019／2022（見 MSRC 通告） | 2022-05-10 安全更新 |
| [CVE-2024-53150](entries/2024/050000/CVE-2024-53150) | Linux kernel ALSA usb-audio | 3.1 7.1 (NVD) | Linux 核心（含 usb-audio 驅動） |  |
| [CVE-2024-53197](entries/2024/050000/CVE-2024-53197) | Linux kernel ALSA usb-audio | 3.1 7.8 (NVD) | Linux 核心（含 usb-audio 驅動，Extigy／Mbox 裝置） |  |
| [CVE-2026-12627](entries/2026/010000/CVE-2026-12627) | Fortra Core Privileged Access Manager (BoKS) | 3.1 9.8 (Fortra) | BoKS 8.1.0.0–8.1.0.23、9.0.0.0–9.0.0.6 |  |
| [CVE-2026-16913](entries/2026/010000/CVE-2026-16913) | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3、PowerVM VIOS 4.1 | VIOS 4.1.0.50／4.1.1.30／4.1.2.20（AIX 修復級別見 IBM 通告） |
| [CVE-2026-120232](entries/2026/120000/CVE-2026-120232) 📄 | Reboot Restore Standard | 4.0 9.3 (VulDB); 3.1 8.8 (VulDB); 3.0 8.8 (VulDB) | Reboot Restore Standard 13.0 / 13.1 / 13.2 |  |
| [CVE-2026-129261](entries/2026/120000/CVE-2026-129261) 📄 | FURY CTRL RGB Control Software | 4.0 9.3 (VulDB); 3.1 8.2 (VulDB); 3.0 8.2 (VulDB) | FURY CTRL RGB Control Software ≤ 2.0.66.0 |  |
| [CVE-2026-130774](entries/2026/130000/CVE-2026-130774) 📄 | Incus | 4.0 9.3 (VulnCheck); 3.1 8.8 (VulnCheck) | Incus < 7.6.0 | 7.6.0 |
| [CVE-2026-16903](entries/2026/010000/CVE-2026-16903) 📄 | AIX / PowerVM VIOS | 3.1 9.6 (ibm) | IBM AIX 7.2 / 7.3；IBM PowerVM VIOS 4.1 |  |
| [CVE-2026-25289](entries/2026/020000/CVE-2026-25289) 📄 | Snapdragon | 3.1 9.6 (qualcomm) | Snapdragon 多款平臺（見通告） |  |
| [CVE-2026-54120](entries/2026/050000/CVE-2026-54120) 📄 | Surface Management Services | 3.1 9.9 (microsoft) | Surface Management Services（影響版本見通告） |  |
| [CVE-2026-130770](entries/2026/130000/CVE-2026-130770) | Incus | 3.1 8.4 (VulnCheck); 4.0 9.2 (VulnCheck) | Incus before 7.6.0（NBD 伺服器，虛擬機器遷移與磁碟匯出） | 7.6.0 |
| [CVE-2025-27807](entries/2025/020000/CVE-2025-27807) | Samsung Exynos | 3.1 9.1 (NVD) | Samsung Exynos 980／990／850／1080／2100／1280／2200／1330／1380／1480／2400／1580／9110、W920／W930／W1000、Modem 5123／5300／5400 | unknown |
| [CVE-2026-5490](entries/2026/000000/CVE-2026-5490) | DriveLock | 3.0 8.8 (ZDI) | DriveLock 25.2.2.61370 | unknown |
| [CVE-2026-67074](entries/2026/060000/CVE-2026-67074) | BigFix AEX | 3.1 9.1 (HCL) | HCL BigFix AEX | unknown |
| [CVE-2026-67269](entries/2026/060000/CVE-2026-67269) | Container Storage Modules Operator | 3.1 9.9 (Dell) | Dell Container Storage Modules Operator < 1.18.0 | 1.18.0 |
| [CVE-2026-67273](entries/2026/060000/CVE-2026-67273) | Container Storage Modules | 3.1 9.6 (Dell); 3.1 9.6 (NVD) | Dell Container Storage Modules < 1.18.0 | 1.18.0 |
| [CVE-2026-67567](entries/2026/060000/CVE-2026-67567) | multicloud-operators-subscription | 3.1 9.9 (Red Hat) | multicloud-operators-subscription | unknown |
| [CVE-2026-70458](entries/2026/070000/CVE-2026-70458) 📄 | rsync | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | rsync < 3.5.0 | 3.5.0 |
| [CVE-2026-70461](entries/2026/070000/CVE-2026-70461) 📄 | rsync | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | rsync 3.2.5–< 3.5.0 | 3.5.0 |
| [CVE-2026-71063](entries/2026/070000/CVE-2026-71063) 📄 | Oracle Database Server | 3.1 9.6 (Oracle) | Oracle Database Server Portable Clusterware 19.3–19.32、21.3–21.23、23.4.0–23.26.3 | unknown |
| [CVE-2026-71064](entries/2026/070000/CVE-2026-71064) 📄 | Oracle Database Server | 3.1 9.6 (Oracle) | Oracle Database Server Portable Clusterware 19.3–19.32、21.3–21.23、23.4.0–23.26.3 | unknown |
| [CVE-2026-71131](entries/2026/070000/CVE-2026-71131) 📄 | Oracle VM VirtualBox | 3.1 8.6 (Oracle) | Oracle VM VirtualBox 7.2.14 | unknown |
| [CVE-2026-71470](entries/2026/070000/CVE-2026-71470) 📄 | Red Hat Advanced Cluster Management | 3.1 9.1 (Red Hat) | Red Hat Advanced Cluster Management search-v2-operator | RHSA-2026:60386 |
| [CVE-2026-73040](entries/2026/070000/CVE-2026-73040) 📄 | Dockge | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Dockge ≤ 1.5.0 | unknown |
| [CVE-2026-73519](entries/2026/070000/CVE-2026-73519) 📄 | WolfStack | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | WolfStack < 25.9.2 | 25.9.2 |
| [CVE-2026-77234](entries/2026/070000/CVE-2026-77234) 📄 | FreeRTOS-Kernel | 4.0 9.3 (Amazon); 3.1 8.8 (Amazon) | FreeRTOS-Kernel ≥7.0.0 且 ≤11.3.0（MPU 啟用埠） | 11.3.1 |
| [CVE-2026-82952](entries/2026/080000/CVE-2026-82952) 📄 | LVRTC eParakstītājs 3.0 | 4.0 8.6 (ENISA); 3.1 8.8 (ENISA) | eParakstītājs 3.0 1.10.0.1（1.11.0 之前版本，Linux） | 1.11.0 |
| [CVE-2026-85035](entries/2026/080000/CVE-2026-85035) 📄 | Zephyr RTOS | 3.1 8.8 (Zephyr) | Zephyr RTOS（啟用 CAN 子系統、呼叫 can_add_rx_filter_msgq() 的應用） | unknown |
| [CVE-2026-86322](entries/2026/080000/CVE-2026-86322) 📄 | Foreman | 3.1 8.8 (Red Hat) | Foreman（Api::V2::PersonalAccessTokensController，受影響版本見 Red Hat 通告） | unknown |
| [CVE-2026-86356](entries/2026/080000/CVE-2026-86356) 📄 | Dell PowerStore | 3.1 8.8 (Dell) | Dell PowerStore（受影響版本見 DSA-2026-479） | unknown |
| [CVE-2026-86378](entries/2026/080000/CVE-2026-86378) 📄 | Dell PowerProtect Data Domain | 3.1 8.8 (Dell) | PowerProtect Data Domain：Feature Release 7.7.1.0–8.8；LTS2024 7.13.1.0–7.13.1.80；LTS2025 8.3.1.0–8.3.1.40；LTS2026 8.6.1.0–8.6.1.20 | 7.13.1.90、8.3.1.50、8.6.1.30（LTS 分支；Feature Release 修復版未確認） |
| [CVE-2026-86400](entries/2026/080000/CVE-2026-86400) 📄 | Dell PowerProtect Data Domain | 3.1 9.8 (Dell) | Dell PowerProtect Data Domain：Feature Release 7.7.1.0–8.8、LTS2024 7.13.1.0–7.13.1.80、LTS2025 8.3.1.0–8.3.1.40、LTS2026 8.6.1.0–8.6.1.20 | unknown |
| [CVE-2026-87789](entries/2026/080000/CVE-2026-87789) 📄 | eParakstītājs 3.0 (macOS) | 4.0 8.6 (ENISA); 3.1 8.8 (ENISA) | eParakstītājs 3.0 1.10.0（macOS） | unknown |
| [CVE-2026-91527](entries/2026/090000/CVE-2026-91527) 📄 | Oracle ZFS Storage Appliance Kit | 3.1 8.8 (Oracle) | Oracle ZFS Storage Appliance Kit 8.8（Core 元件） | unknown |
| [CVE-2026-91881](entries/2026/090000/CVE-2026-91881) 📄 | Dell Terraform Provider for Redfish | 3.1 9.0 (Dell) | Dell Terraform Provider for Redfish 1.6.2 之前版本 | 1.6.2 |
| [CVE-2026-91882](entries/2026/090000/CVE-2026-91882) 📄 | Dell Terraform Provider for OME | 3.1 8.6 (Dell) | Dell Terraform Provider for OME 1.0.0–1.2.3 | 1.2.4 |
| [CVE-2026-92187](entries/2026/090000/CVE-2026-92187) 📄 | Quest Foglight for Databases | 3.0 8.8 (ZDI) | Quest Foglight for Databases（8.3 之前版本） | 8.3 |
| [CVE-2026-92188](entries/2026/090000/CVE-2026-92188) 📄 | Quest Foglight for Databases | 3.0 9.8 (ZDI) | Quest Foglight for Databases（8.3 之前版本） | 8.3 |
| [CVE-2026-93698](entries/2026/090000/CVE-2026-93698) 📄 | Multilang Adminbin | 3.0 9.9 (HackerOne) | Multilang Adminbin（cPanel） | unknown |
| [CVE-2026-94290](entries/2026/090000/CVE-2026-94290) 📄 | SUSE Rancher Fleet | 3.1 9.1 (SUSE) | SUSE Rancher Fleet 0.13.0–0.13.17、0.14.0–0.14.12、0.15.0–0.15.8、0.16.0–0.16.3（及更早版本） | unknown |
| [CVE-2026-94422](entries/2026/090000/CVE-2026-94422) 📄 | xdg-dbus-proxy | 4.0 8.7 (Red Hat); 3.1 8.8 (Red Hat) | xdg-dbus-proxy 0.1.9 之前版本 | 0.1.9 |
| [CVE-2026-95778](entries/2026/090000/CVE-2026-95778) 📄 | HPE Morpheus Software | 3.1 8.8 (HPE) | HPE Morpheus Software | unknown |
| [CVE-2026-97381](entries/2026/090000/CVE-2026-97381) | Legacy Update | 3.1 9.9 (GHSA) | Legacy Update 1.12.0–1.13.1 | 1.13.2 |
| [CVE-2026-124002](entries/2026/120000/CVE-2026-124002) 📄 | XWEB EVO | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Copeland/Dixell XWEB EVO 5.2.3–5.7.0 之前版本 | 無修復版本（EOL 設備） |
| [CVE-2026-92982](entries/2026/090000/CVE-2026-92982) 📄 | Ansible Operator Plugins | 3.1 8.5 (Red Hat) | Ansible-based operators（Go/Helm operators 不受影響） | unknown |
| [CVE-2026-140044](entries/2026/140000/CVE-2026-140044) 📄 | busybox-extras-openrc | 4.0 8.7 (Fluid Attacks) | busybox-extras-openrc 1.38.0-r8 | 1.38.0-r9 |
| [CVE-2026-105917](entries/2026/100000/CVE-2026-105917) | RV3000 Log Monitor for VMware | 3.1 8.8 (Hitachi) | RV3000 Log Monitor for VMware (CIM) <98-09、RV3000 Log Monitor for VMware <97-05 | 98-09 / 97-05 |
| [CVE-2026-115283](entries/2026/110000/CVE-2026-115283) | BladeSymphony BS2500／BS500 Virtage | 3.1 8.8 (Hitachi) | BladeSymphony BS2500 02-02–02-76、BS500 01-01–02-76 |  |
| [CVE-2026-50240](entries/2026/050000/CVE-2026-50240) 📄 | OpenShift Pipelines-as-Code | 3.1 8.8 (Red Hat) | OpenShift Pipelines-as-Code ≤ v0.50.0 | 0.51.0、0.50.1、0.48.2、0.42.4 |
| [CVE-2026-130319](entries/2026/130000/CVE-2026-130319) 📄 | Velociraptor | 3.1 8.8 (Rapid7) | Velociraptor（具 NOTEBOOK_EDIT 權限者可呼叫未授權 VQL 外掛；修復提交 4040d81c，2026-11-18） |  |
| [CVE-2026-142065](entries/2026/140000/CVE-2026-142065) | FOG Project | 3.1 8.8 (GHSA) | FOG Project 1.5.10.2149 之前版本；1.6.0-alpha.980 至 1.6.0-beta.2765 之前版本 | 1.5.10.2149 / 1.6.0-beta.2765 |
| [CVE-2026-109921](entries/2026/100000/CVE-2026-109921) | Uyuni | 3.1 8.8 (SUSE) | Uyuni before 5.1.35；5.2.0 before 5.2.25；5.3.0 before 5.3.5 | 5.1.35 / 5.2.25 / 5.3.5 |
| [CVE-2026-13637](entries/2026/010000/CVE-2026-13637) | Synology DSM Secure SignIn | 3.1 8.5 (Synology) | Secure SignIn Service before 1.1.7-0455 | 1.1.7-0455 |
| [CVE-2026-136858](entries/2026/130000/CVE-2026-136858) 🔥 | JetBrains TeamCity | 3.1 9.1 (cve@jetbrains.com) | TeamCity < 2026.3（2026.2.x < 2026.2.3；2026.1.x < 2026.1.7） | 2026.3／2026.2.3／2026.1.7 |
| [CVE-2026-126924](entries/2026/120000/CVE-2026-126924) | IBM AIX NIM | 3.1 8.8 (psirt@us.ibm.com) | IBM AIX 7.2、7.3 與 VIOS 4.1 | 未載明（IBM 通告 node/7298611） |
| [CVE-2026-121835](entries/2026/120000/CVE-2026-121835) | IBM AIX NIM | 3.1 9.8 (psirt@us.ibm.com) | IBM AIX 7.2、7.3 與 VIOS 4.1 | 未載明（IBM 通告 node/7298611） |
| [CVE-2020-16846](entries/2020/010000/CVE-2020-16846) 📄 | Salt | 3.1 9.8 (nvd@nist.gov) | Salt ≤3002（Salt API 啟用 SSH client） | 3002、3001.1、3001.2、3000.3、3000.4、2019.2.5、2019.2.6 及更早分支對應修補版 |
| [CVE-2020-25592](entries/2020/020000/CVE-2020-25592) 📄 | Salt | 3.1 9.8 (nvd@nist.gov) | Salt ≤3002（salt-netapi） | 3002、3001.1、3001.2、3000.3、3000.4、2019.2.5、2019.2.6 及更早分支對應修補版 |
| [CVE-2021-21975](entries/2021/020000/CVE-2021-21975) 📄 | VMware vRealize Operations Manager | 3.1 9.8 (134c704f-9b21-4f2e-91b3-4a467353bcc0); 3.1 7.5 (nvd@nist.gov) | vROps 7.0.0–8.3.0（8.4.0 修復不完全，殘留風險 CVSS 4.3） | 8.5.0；8.4.0 需 VMSA-2021-0018 hotfix（KB85383） |
| [CVE-2026-18919](entries/2026/010000/CVE-2026-18919) | Synology DSM Central Management System | 3.1 9.9 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-19214](entries/2026/010000/CVE-2026-19214) | Synology DSM Central Management System | 3.1 9.9 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-19215](entries/2026/010000/CVE-2026-19215) | Synology DSM Central Management System | 3.1 9.9 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-19216](entries/2026/010000/CVE-2026-19216) | Synology DSM Central Management System | 3.1 9.9 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-56165](entries/2026/050000/CVE-2026-56165) | Microsoft Account | 3.1 9.8 (secure@microsoft.com) | Microsoft Account（未載明版本範圍） | 未載明（見 MSRC 通告） |
| [CVE-2026-63077](entries/2026/060000/CVE-2026-63077) | JetBrains TeamCity | 3.1 9.8 (cve@jetbrains.com) | TeamCity 2026.1.3 之前、2025.11.7 之前版本 | 2026.1.3、2025.11.7 |
| [CVE-2026-63688](entries/2026/060000/CVE-2026-63688) | Dell Container Storage Modules | 3.1 10.0 (security_alert@emc.com) | Dell Container Storage Modules v1.18.0 之前版本 | v1.18.0 |
| [CVE-2026-119106](entries/2026/110000/CVE-2026-119106) | IBM AIX / VIOS | 3.1 9.8 (psirt@us.ibm.com) | IBM AIX 7.2、7.3、VIOS 4.1 | 未載明（見 IBM node/7298611） |
| [CVE-2026-142475](entries/2026/140000/CVE-2026-142475) | Shenzhen Hugsun HS86Pro14 | 3.1 9.9 (cna@vuldb.com); 4.0 8.6 (cna@vuldb.com) | Shenzhen Hugsun HS86Pro14 E1010.667.FE | 未載明 |
| [CVE-2026-19689](entries/2026/010000/CVE-2026-19689) 📄 | Synology DSM Central Management System | 3.1 8.7 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-63017](entries/2026/060000/CVE-2026-63017) 📄 | PowerSYSTEM Center | 3.1 9.0 (ics-cert@hq.dhs.gov); 4.0 9.4 (ics-cert@hq.dhs.gov) | PowerSYSTEM Center 4.0（未載明版本範圍，見 CISA ICSA-26-307-01） | 未載明（見 CISA ICSA-26-307-01） |
| [CVE-2026-65907](entries/2026/060000/CVE-2026-65907) 📄 | JetBrains TeamCity | 3.1 9.1 (cve@jetbrains.com) | TeamCity 2026.1.2 之前、2025.11.6 之前版本 | 2026.1.2、2025.11.6 |
| [CVE-2026-47811](entries/2026/040000/CVE-2026-47811) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-47815](entries/2026/040000/CVE-2026-47815) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-47817](entries/2026/040000/CVE-2026-47817) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-13660](entries/2026/010000/CVE-2026-13660) | Synology DSM Central Management System | 3.1 9.6 (security@synology.com) | DSM Central Management System < 3.2.0-1257 | 3.2.0-1257 |
| [CVE-2026-16549](entries/2026/010000/CVE-2026-16549) | Synology DSM Central Management System | 3.1 8.8 (security@synology.com) | DSM Central Management System < 2.1.5-0744、< 3.1.2-1025、< 3.2.1-1259 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-41867](entries/2026/040000/CVE-2026-41867) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47798](entries/2026/040000/CVE-2026-47798) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47804](entries/2026/040000/CVE-2026-47804) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47805](entries/2026/040000/CVE-2026-47805) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47810](entries/2026/040000/CVE-2026-47810) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-87887](entries/2026/080000/CVE-2026-87887) 🔥 📄 | Acronis Backup plugin for cPanel & WHM / Acronis Backup extension for Plesk | 3.0 7.5 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before 1.9.3.1031 and version 1.9.4; Acronis Backup extension for Plesk (Linux) before 1.8.12.659 | 1.9.3.1031 / 1.8.12.659（1.9.4 修復版待發布，先降級至 1.9.3） |
| [CVE-2026-143825](entries/2026/140000/CVE-2026-143825) | AcFilter64 | 3.1 8.8 (cna@vuldb.com); 4.0 8.5 (cna@vuldb.com) | NetEase AcFilter64 2.0.1.7 |  |
| [CVE-2026-118148](entries/2026/110000/CVE-2026-118148) | Active Directory Domain Services | 3.1 8.8 (secure@microsoft.com) | Windows Server（AD DS；2026 年 11 月累積更新之前） | Windows Server 2025 build 26100.33822（KB5131080，2026 年 11 月累積更新） |
| [CVE-2026-108183](entries/2026/100000/CVE-2026-108183) | Advanced Job Scheduler for i | 3.1 9.8 (psirt@us.ibm.com) | IBM i 7.3, 7.4, 7.5, 7.6（Advanced Job Scheduler） | 未公佈 |
| [CVE-2026-77308](entries/2026/070000/CVE-2026-77308) 📄 | Witness | 4.0 9.3 (GHSA) | Witness < 0.11.0 | 0.11.0 |
| [CVE-2026-77417](entries/2026/070000/CVE-2026-77417) 📄 | Local CI | 3.1 8.8 (GHSA) | Local CI dtu-github-actions 0.3.0–<0.17.0 | 0.17.0 |
| [CVE-2026-77418](entries/2026/070000/CVE-2026-77418) 📄 | Local CI | 3.1 8.8 (GHSA) | Local CI dtu-github-actions 0.8.1–<0.17.0 | 0.17.0 |
| [CVE-2026-59346](entries/2026/050000/CVE-2026-59346) 📄 | VMware Workstation／Fusion | 3.1 9.3 (Broadcom) | VMware Workstation 25H2、26H1；VMware Fusion 25H2、26H1（具 VMXNET3 虛擬網路介面卡的虛擬機器） | 26H1u1 |
| [CVE-2026-65136](entries/2026/060000/CVE-2026-65136) 📄 | NVIDIA Jetson Linux | 3.1 8.8 (NVIDIA) | Jetson Linux 35.6.4 及更早／36.5.1 及更早／39.2（Jetson Orin／Thor 系列） | 35.6.5、36.5.2、39.2.1 及更新版本 |
| [CVE-2026-62360](entries/2026/060000/CVE-2026-62360) 📄 | RabbitMQ Cluster Kubernetes Operator | 4.0 8.8 (GHSA) | 2.22.0 之前 | 2.22.0 |
| [CVE-2026-145822](entries/2026/140000/CVE-2026-145822) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-145823](entries/2026/140000/CVE-2026-145823) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-145824](entries/2026/140000/CVE-2026-145824) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-146758](entries/2026/140000/CVE-2026-146758) 📄 | OneDev | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | OneDev before 17.2.5 | 17.2.5 |
| [CVE-2026-115670](entries/2026/110000/CVE-2026-115670) 📄 | JP1/Automatic Job Management System 3 - Manager | 3.1 8.8 (Hitachi) | JP1/Automatic Job Management System 3 - Manager: 12-50 至 13-50-32 之前 | 13-50-32 |
| [CVE-2026-52910](entries/2026/050000/CVE-2026-52910) 📄 | Linux kernel | 3.1 7.8 (kernel.org); 3.1 6.4 (Red Hat) | Linux kernel 4.5–6.19 多個穩定分支（修復前版本：5.10.259、5.15.210、6.1.176、6.6.143、6.12.94、6.18.36、7.0.13 之前） | 上游修復 commit 18fc650ccd7fe3376eca89203668cfb8268f60df（2026-04-26）；stable backport 08264d5bba0bdd3a79bc2984fee09286aba0c4eb 等（2026-06-19） |
| [CVE-2026-87049](entries/2026/080000/CVE-2026-87049) 📄 | operator-foundry | 3.1 8.7 (Red Hat) | operator-foundry |  |
| [CVE-2026-148488](entries/2026/140000/CVE-2026-148488) | OpenStack Ironic | 3.1 8.8 (MITRE) | OpenStack Ironic before 39.0.0 | 39.0.0 |
| [CVE-2026-109113](entries/2026/100000/CVE-2026-109113) 📄 | GitLab CE/EE | 3.1 8.5 (GitLab) | GitLab CE/EE 18.1–19.4.11、19.5–19.5.9、19.6–19.6.2 | 19.4.12 / 19.5.10 / 19.6.3 |
| [CVE-2026-149213](entries/2026/140000/CVE-2026-149213) 📄 | Webmin / Usermin | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Webmin before 2.680 and Usermin before 2.580 | 2.680 / 2.580 |
| [CVE-2026-145705](entries/2026/140000/CVE-2026-145705) 🔥 📄 | Windows HTTP.sys (IIS) | 3.1 7.5 (Microsoft) | Windows HTTP.sys with IIS over HTTP/2 or HTTP/3 | 2026-12-08 security update |
| [CVE-2026-122991](entries/2026/120000/CVE-2026-122991) 📄 | OpenStack Ironic | 3.1 8.6 (GHSA) | OpenStack Ironic < 39.0.1 | 39.0.1 |
| [CVE-2026-86329](entries/2026/080000/CVE-2026-86329) 📄 | NooBaa (Multi-Cloud Object Gateway) | 3.1 9.8 (Red Hat) | NooBaa (Multi-Cloud Object Gateway, OpenShift Data Foundation) — account_api.create_account endpoint |  |
| [CVE-2026-150514](entries/2026/150000/CVE-2026-150514) 📄 | socket-proxy | 3.1 9.6 (GHSA); 4.0 9.4 (VulnCheck) | socket-proxy >= 1.8.0, <= 1.12.3 | 1.13.0 |
| [CVE-2026-150454](entries/2026/150000/CVE-2026-150454) 📄 | NASA Core Flight System (cFS) TO_LAB | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | NASA Core Flight System up to 7.0.2-rc2-oss (TO_LAB, all public revisions of nasa/to_lab) | unknown |
| [CVE-2026-58221](entries/2026/050000/CVE-2026-58221) | Samba AD DC | 3.1 8.8 (Red Hat) | Samba AD DC before 4.22.11 (4.23.x/4.24.x fixed lines) | 4.22.11 |
| [CVE-2022-26771](entries/2022/020000/CVE-2022-26771) 🔥 📄 | Apple iOS/iPadOS/tvOS/watchOS | 3.1 7.8 (GHSA) | iOS/iPadOS 15.5 前、tvOS 15.5 前、watchOS 8.6 前 | iOS/iPadOS 15.5、tvOS 15.5、watchOS 8.6 |
| [CVE-2022-32793](entries/2022/030000/CVE-2022-32793) 🔥 📄 | Apple macOS/iOS/iPadOS/tvOS/watchOS | 3.1 7.5 (GHSA) | macOS Monterey 12.5 前、iOS/iPadOS 15.6 前、tvOS 15.6 前、watchOS 8.7 前 | macOS Monterey 12.5、iOS/iPadOS 15.6、tvOS 15.6、watchOS 8.7 |
| [CVE-2024-37152](entries/2024/030000/CVE-2024-37152) 🔥 📄 | Argo CD | 3.1 5.3 (GHSA) | 2.9.3–2.9.16、2.10.0–2.10.11、2.11.0–2.11.2 | 2.9.17、2.10.12、2.11.3 |
| [CVE-2026-123910](entries/2026/120000/CVE-2026-123910) 🔥 📄 | VMware ESX (I/O filter service) | 3.1 9.8 (Broadcom) | VMware ESX 9.1.x.x、9.0.x.x、8.0（VCF／VVF／Telco Cloud Platform 所含 ESX 同受影響）；ESX 7.0 僅 extended support | ESXi-9.1.2.0-25946735（9.1.x.x）、ESXi-9.0.2.0200-25953133（9.0.x.x）、ESXi80U3m-25926933（8.0）、VMware Cloud Foundation 5.2.5（5.x）、KB463501（Telco Cloud Platform 5.0.x／5.1.x）；ESX 7.0 聯繫 Broadcom（extended support）。通告 VMSA-2026-0011（2026-11-24） |
| [CVE-2020-17526](entries/2020/010000/CVE-2020-17526) 🔥 📄 | Apache Airflow Webserver | 3.1 7.7 (NVD) | Apache Airflow < 1.10.14（預設配置） | 1.10.14 |
| [CVE-2026-152070](entries/2026/150000/CVE-2026-152070) 🔥 📄 | Acronis Backup plugin for cPanel & WHM | 3.0 8.8 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039; version 1.9.4 (fixed build pending) | 1.9.3.1039（HF5；1.9.4 修復版待發布，先降級至 1.9.3） |
| [CVE-2026-152079](entries/2026/150000/CVE-2026-152079) 🔥 📄 | Acronis Backup plugin for cPanel & WHM | 3.0 8.8 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039; version 1.9.4 (fixed build pending) | 1.9.3.1039（HF5；1.9.4 修復版待發布，先降級至 1.9.3） |


See each CVE directory for details and references.
