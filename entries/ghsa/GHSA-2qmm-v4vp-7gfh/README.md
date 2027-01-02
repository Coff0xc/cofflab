# GHSA-2qmm-v4vp-7gfh — pdf-fontmatrix-sample-7f3a 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | pdf-fontmatrix-sample-7f3a (npm) |
| CWE | CWE-506 |
| 影響版本 | pdf-fontmatrix-sample-7f3a = 1.0.1, = 1.0.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T12:30:27Z、severity critical）：npm 包 pdf-fontmatrix-sample-7f3a = 1.0.1, = 1.0.2，包內容為三個 PDF 檔，內嵌針對 PDF.js 檢視器的 FontMatrix 注入 XSS 載荷；使用者開啟檔案時注入的 JavaScript 在檢視器來源執行，並以檢視器的已認證會話讀取個人資料、產生 API token 後外發。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 1.0.1, = 1.0.2、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-2qmm-v4vp-7gfh](https://github.com/advisories/GHSA-2qmm-v4vp-7gfh) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
