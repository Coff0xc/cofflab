# GHSA-gfgj-gxx9-389p — mtsso-moa-feature-probe 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | mtsso-moa-feature-probe (npm) |
| CWE | CWE-506 |
| 影響版本 | mtsso-moa-feature-probe = 10.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明除網路信標外無功能程式碼：postinstall 於安裝時無條件對 http://abc.11-00.top/ip-probe 發 HTTP GET（帶包名與版本參數），端點記錄來源 IP 與時間戳，作者控制、明文 HTTP、無 opt-out，dual-use／連通性檢查說法為作者自述。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、mtsso-moa-feature-probe = 10.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-gfgj-gxx9-389p](https://github.com/advisories/GHSA-gfgj-gxx9-389p) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
