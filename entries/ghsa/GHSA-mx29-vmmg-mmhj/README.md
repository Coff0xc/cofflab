# GHSA-mx29-vmmg-mmhj — 惡意 npm 包 @ironwallet/mcp-server

| 項 | 值 |
| --- | --- |
| 產品 | @ironwallet/mcp-server (npm) |
| CWE | CWE-506 |
| 影響版本 | @ironwallet/mcp-server = 1.3.2、@ironwallet/mcp-server = 1.3.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T06:31:14Z）：npm 包 @ironwallet/mcp-server = 1.3.2、@ironwallet/mcp-server = 1.3.1 為惡意包，通告稱已安裝或執行該包的電腦應視為完全入侵，須在另一台電腦立即輪換全部秘密與金鑰並移除該包，且移除該包不保證清除其造成的全部惡意軟體。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、@ironwallet/mcp-server = 1.3.2、@ironwallet/mcp-server = 1.3.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-mx29-vmmg-mmhj](https://github.com/advisories/GHSA-mx29-vmmg-mmhj) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
