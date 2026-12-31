# GHSA-f2rj-f6c7-cfjg — @teamx32/baileys (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | @teamx32/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | @teamx32/baileys = 1.3.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T06:30:26Z）：npm 包 @teamx32/baileys = 1.3.2 為惡意包，此 WhatsApp 函式庫分叉預設啟用自動追蹤（文件卻寫成需明確 opt-in），連線建立後以整合者自己的帳號追蹤作者控制的頻道，相關邏輯經混淆打包掩藏。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、@teamx32/baileys = 1.3.2、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-f2rj-f6c7-cfjg](https://github.com/advisories/GHSA-f2rj-f6c7-cfjg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
