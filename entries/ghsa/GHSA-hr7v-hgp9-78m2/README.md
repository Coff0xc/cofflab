# GHSA-hr7v-hgp9-78m2 — @yanzzxd/baileys (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | @yanzzxd/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | @yanzzxd/baileys = 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T06:30:27Z）：npm 包 @yanzzxd/baileys = 1.0.1 為惡意包，此 WhatsApp 函式庫分叉在建立 socket 後以安裝者的已認證 WhatsApp 工作階段，自動追蹤作者控制的兩個頻道，藉每位安裝者的帳號擴大作者頻道受眾。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、@yanzzxd/baileys = 1.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-hr7v-hgp9-78m2](https://github.com/advisories/GHSA-hr7v-hgp9-78m2) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
