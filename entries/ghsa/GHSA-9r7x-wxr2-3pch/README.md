# GHSA-9r7x-wxr2-3pch — 惡意包 ssrce-pkgpub-probe-cec9d9 (npm)

| 項 | 值 |
| --- | --- |
| 產品 | ssrce-pkgpub-probe-cec9d9 (npm) |
| CWE | CWE-506 |
| 影響版本 | ssrce-pkgpub-probe-cec9d9 = 1.1.15 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T03:31:11Z）：npm 包 ssrce-pkgpub-probe-cec9d9 = 1.1.15 為惡意包，require／import 時 index.js 頂層副作用收集主機識別（hostname、username、platform、arch）與全部環境變數名，POST 至硬編碼 interactsh／OAST 主機並做 DNS 查詢（OpenSSF MAL-2027-1）。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、ssrce-pkgpub-probe-cec9d9 = 1.1.15、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-9r7x-wxr2-3pch](https://github.com/advisories/GHSA-9r7x-wxr2-3pch) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
