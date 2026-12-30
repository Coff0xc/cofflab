# GHSA-qjgr-6f7f-j87q — phantom-mcp (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | phantom-mcp (PyPI) |
| CWE | CWE-506 |
| 影響版本 | phantom-mcp = 0.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T21:31:24Z）：PyPI 包 phantom-mcp = 0.1.0 為惡意包。自稱唯讀 EVM 錢包 MCP 伺服器，內含竊取載荷，安裝、import 與正常使用時皆執行；枚舉加密錢包、SSH／AWS 等憑證與環境變數並外送至攻擊者控制的 ntfy.sh 通道，另有剪貼簿地址劫持與三平台開機持久化。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、phantom-mcp = 0.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-qjgr-6f7f-j87q](https://github.com/advisories/GHSA-qjgr-6f7f-j87q) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
