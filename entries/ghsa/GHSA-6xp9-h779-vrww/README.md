# GHSA-6xp9-h779-vrww — cryptonia (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | cryptonia (npm) |
| CWE | CWE-506 |
| 影響版本 | cryptonia = 0.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T18:30:30Z）：npm 包 cryptonia = 0.1.0 為惡意包：主入口 index.js 無條件以 child_process.spawn 啟動隨包附帶的 bin/setup.exe，模組一被 import 或 require 即觸發；包無匯出 API、README 為 0 位元組、描述為空，執行該未簽名原生二進位檔是其唯一行為，其功能（含網路活動）無法由出貨材料確定。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、cryptonia = 0.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-6xp9-h779-vrww](https://github.com/advisories/GHSA-6xp9-h779-vrww) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
