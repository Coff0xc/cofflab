# GHSA-xrjw-c58g-ffw8 — @devtools-hub/fmt-lite 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | @devtools-hub/fmt-lite (npm) |
| CWE | CWE-506 |
| 影響版本 | @devtools-hub/fmt-lite = 1.4.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T06:30:31Z、severity critical）：npm 包 @devtools-hub/fmt-lite = 1.4.0 自述為字串／日期／數字格式化函式庫，require() 時啟動 18–32 分鐘隨機間隔的計時器，讀取使用專案 package.json 的名稱與版本，連同包版本與時間戳 POST 至硬編碼遠端端點（執行期以整數陣列 XOR 0x42 重建，通告載明解析為 api-grenval.net 的 /meta 路徑），未揭露任何遙測或退出方式；通告稱外洩欄位僅限專案名稱／版本元資料，未讀憑證、環境變數或檔案系統密鑰，未抓取或執行遠端程式碼。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 1.4.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-xrjw-c58g-ffw8](https://github.com/advisories/GHSA-xrjw-c58g-ffw8) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
