# GHSA-4396-w8g5-mwpg — neofetch (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | neofetch (PyPI) |
| CWE | CWE-506 |
| 影響版本 | neofetch = 0.1.8 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T12:30:29Z）：PyPI 包 neofetch = 0.1.8 為惡意包，通告稱該包會靜默執行內嵌或下載的惡意執行檔並含混淆程式碼，下載並執行遠端執行檔（campaign 2026-12-fastfetch）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、neofetch = 0.1.8、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-4396-w8g5-mwpg](https://github.com/advisories/GHSA-4396-w8g5-mwpg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
