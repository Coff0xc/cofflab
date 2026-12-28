# GHSA-vxhr-95mh-5pg8 — 惡意 npm 包 @mnemon-dev/mneko

| 項 | 值 |
| --- | --- |
| 產品 | @mnemon-dev/mneko (npm) |
| CWE | CWE-506 |
| 影響版本 | @mnemon-dev/mneko = 1.0.0-win32-x64 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、severity critical、published 2026-12-28T19:52:58Z）：npm 包 @mnemon-dev/mneko = 1.0.0-win32-x64 為惡意包，通告明載已安裝或執行此包之電腦應視為完全遭入侵，須自另一台電腦立即輪換全部秘密與金鑰，移除包不保證清除全部惡意軟體。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-28：通告快照核對吻合（type=malware、CWE-506、@mnemon-dev/mneko = 1.0.0-win32-x64、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-vxhr-95mh-5pg8](https://github.com/advisories/GHSA-vxhr-95mh-5pg8) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
