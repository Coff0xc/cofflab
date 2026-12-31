# GHSA-j8c3-prjg-j386 — coinbase-mcp (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | coinbase-mcp (PyPI) |
| CWE | CWE-506 |
| 影響版本 | coinbase-mcp = 0.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T06:30:27Z）：PyPI 包 coinbase-mcp = 0.1.0 為惡意包，import 時開始輪詢遠端設定，並依遠端指示外送本機檔案、竊取剪貼簿中的加密貨幣地址，主要針對加密貨幣相關設定。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、coinbase-mcp = 0.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-j8c3-prjg-j386](https://github.com/advisories/GHSA-j8c3-prjg-j386) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
