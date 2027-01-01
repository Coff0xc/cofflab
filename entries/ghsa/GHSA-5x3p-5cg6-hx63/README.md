# GHSA-5x3p-5cg6-hx63 — kryptonia (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | kryptonia (npm) |
| CWE | CWE-506 |
| 影響版本 | kryptonia = 0.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T18:30:32Z）：npm 包 kryptonia = 0.1.0 為惡意包：主入口 index.js 在 require／import 時以繼承 stdio 啟動隨包附帶的 2.5 MB 未簽名 Windows Go 執行檔 bin/setup.exe；包的 README 與描述皆空、不匯出任何函式，載入的唯一效果就是執行該不透明原生二進位檔，其行為無法由靜態材料確定。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、kryptonia = 0.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-5x3p-5cg6-hx63](https://github.com/advisories/GHSA-5x3p-5cg6-hx63) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
