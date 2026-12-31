# GHSA-x42f-7gwh-f257 — usdt-invoice-no-kyc (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | usdt-invoice-no-kyc (npm) |
| CWE | CWE-506 |
| 影響版本 | usdt-invoice-no-kyc = 1.2.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T09:31:14Z）：npm 包 usdt-invoice-no-kyc = 1.2.1 為惡意包，無生命週期鉤子、無網路或程序執行代碼，index.js 只匯出常數與純字串／驗證輔助函式；其實質內容是硬編碼的仿冒 heleket.com 支付閘道「operator page」URL（heleket-invoice-archive.net，非第一方）與指示使用者開啟該頁輸入 USDT 金額與收款地址的文字，未實作其名稱宣稱的任何開票功能。通告載明不讀取安裝者環境、不在安裝或匯入時抓取或執行代碼、不建立持久化。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、usdt-invoice-no-kyc = 1.2.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-x42f-7gwh-f257](https://github.com/advisories/GHSA-x42f-7gwh-f257) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
