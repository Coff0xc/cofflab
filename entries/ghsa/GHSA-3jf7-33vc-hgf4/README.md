# GHSA-3jf7-33vc-hgf4 — network-ai APSAdapter 簽名驗證 fail-open 提權

| 項 | 值 |
| --- | --- |
| 產品 | network-ai (npm) |
| CWE | CWE-347 |
| 影響版本 | network-ai <= 5.13.3 |
| 修復版本 | 5.13.4 |
| CVSS | 3.1 8.6 (GHSA) |

## Reproduction

Repro 2026-12-21: Full — official network-ai 5.13.3 default adapter; forged delegation with single-character signature verified true with SHELL_EXEC allowed, token granted and validated; empty-signature control rejected. Collected PoC not executed; trigger self-written.

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-3jf7-33vc-hgf4](https://api.github.com/advisories/GHSA-3jf7-33vc-hgf4) | unknown | lab |

字段以 [meta.yaml](meta.yaml) 為準。
