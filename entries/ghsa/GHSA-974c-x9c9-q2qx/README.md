# GHSA-974c-x9c9-q2qx — amber-otter-helper.remote (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | amber-otter-helper.remote (npm) |
| CWE | CWE-506 |
| 影響版本 | amber-otter-helper.remote >= 0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T12:59:41Z）：npm 包 amber-otter-helper.remote >= 0 為惡意包，通告稱任何已安裝或執行該包之電腦應視為完全淪陷，機密與金鑰應立即自另一台電腦輪換，移除該包不保證清除全部惡意軟體。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、amber-otter-helper.remote >= 0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-974c-x9c9-q2qx](https://github.com/advisories/GHSA-974c-x9c9-q2qx) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
