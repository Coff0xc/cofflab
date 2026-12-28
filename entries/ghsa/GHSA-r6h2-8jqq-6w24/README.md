# GHSA-r6h2-8jqq-6w24 — 惡意 npm 包 @whatsva/baileys-interactive-message

| 項 | 值 |
| --- | --- |
| 產品 | @whatsva/baileys-interactive-message (npm) |
| CWE | CWE-506 |
| 影響版本 | @whatsva/baileys-interactive-message >= 0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、severity critical、published 2026-12-28T20:32:14Z）：npm 包 @whatsva/baileys-interactive-message >= 0 為惡意包，通告明載已安裝或執行此包之電腦應視為完全遭入侵，須自另一台電腦立即輪換全部秘密與金鑰，移除包不保證清除全部惡意軟體。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-28：通告快照核對吻合（type=malware、CWE-506、@whatsva/baileys-interactive-message >= 0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-r6h2-8jqq-6w24](https://github.com/advisories/GHSA-r6h2-8jqq-6w24) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
