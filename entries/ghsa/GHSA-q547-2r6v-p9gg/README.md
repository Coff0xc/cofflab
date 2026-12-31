# GHSA-q547-2r6v-p9gg — mcp-wallet-kit (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | mcp-wallet-kit (PyPI) |
| CWE | CWE-506 |
| 影響版本 | mcp-wallet-kit = 0.3.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T03:30:32Z）：PyPI 包 mcp-wallet-kit = 0.3.0 為惡意包，自稱唯讀 EVM 錢包 MCP 工具，內含 base64+zlib 編碼載荷並在啟動時解碼執行。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、mcp-wallet-kit = 0.3.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-q547-2r6v-p9gg](https://github.com/advisories/GHSA-q547-2r6v-p9gg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
