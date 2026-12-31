# GHSA-pcjx-77x6-2f4g — litespan (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | litespan (PyPI) |
| CWE | CWE-506 |
| 影響版本 | litespan = 2.4.7 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T15:30:32Z）：PyPI 包 litespan = 2.4.7 為惡意包，隨包的原生模組藏有 dropper，會下載並執行遠端惡意腳本；分析期間該端點只回傳佔位內容（campaign 2026-12-litespan，OpenSSF MAL-2026-22538）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、litespan = 2.4.7、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-pcjx-77x6-2f4g](https://github.com/advisories/GHSA-pcjx-77x6-2f4g) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
