# GHSA-wrw6-6gfp-69c6 — amazon-payment-services 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | amazon-payment-services (npm) |
| CWE | CWE-506 |
| 影響版本 | amazon-payment-services = 0.0.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T03:30:25Z、severity critical）：npm 包 amazon-payment-services = 0.0.2 在 package.json 宣告 preinstall 鉤子，npm install 時自動向固定收集端發出 curl 請求，揭露安裝主機來源 IP 與解析器；通告稱該包自述為廠商 bug bounty 的 dependency-confusion 研究、模組無功能程式碼、未讀環境變數／檔案／密鑰、未執行抓回的程式碼。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 0.0.2、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-wrw6-6gfp-69c6](https://github.com/advisories/GHSA-wrw6-6gfp-69c6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
