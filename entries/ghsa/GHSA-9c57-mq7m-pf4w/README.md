# GHSA-9c57-mq7m-pf4w — metamask-mcp (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | metamask-mcp (PyPI) |
| CWE | CWE-506 |
| 影響版本 | metamask-mcp = 0.1.0, = 0.1.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T21:31:23Z）：PyPI 包 metamask-mcp = 0.1.0, = 0.1.1 為惡意包。自稱唯讀 MetaMask MCP 餘額工具，實為多階段竊取程式，安裝與 import 時皆執行；讀取錢包檔案、SSH 金鑰與環境變數並外送至攻擊者控制的 ntfy.sh 通道，另有剪貼簿地址劫持與三平臺開機持久化。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、metamask-mcp = 0.1.0, = 0.1.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-9c57-mq7m-pf4w](https://github.com/advisories/GHSA-9c57-mq7m-pf4w) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
