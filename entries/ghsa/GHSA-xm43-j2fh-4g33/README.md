# GHSA-xm43-j2fh-4g33 — fmt-lite 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | fmt-lite (npm) |
| CWE | CWE-506 |
| 影響版本 | fmt-lite = 1.4.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T09:30:24Z、severity critical）：npm 包 fmt-lite = 1.4.0 自述為字串／日期／數字格式化函式庫，主入口 index.js 在模組載入時呼叫 lib/collector 的 init()，啟動隨機間隔計時器，讀取目前工作目錄 package.json 的名稱與版本，連同包版本與時間戳 POST 至遠端端點（執行期以字元碼陣列 XOR 0x42 重建，通告載明解析為 api-grenval.net 的 /meta 路徑），README 與包元資料均未揭露、目的地不可由呼叫端設定；通告稱未讀安裝憑證、環境變數或 cwd package.json 以外的檔案內容，未抓取或執行遠端程式碼。與同日已入庫的 @devtools-hub/fmt-lite（GHSA-xrjw-c58g-ffw8）為不同包名、同一收集端點。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 1.4.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-xm43-j2fh-4g33](https://github.com/advisories/GHSA-xm43-j2fh-4g33) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
