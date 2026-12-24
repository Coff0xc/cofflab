# GHSA-52xr-p9xg-wqwc — mtsso-client-credentials 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | mtsso-client-credentials (npm) |
| CWE | CWE-506 |
| 影響版本 | mtsso-client-credentials = 10.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明除安裝期信標外無功能程式碼：postinstall 於 npm install 時自動對硬編碼 http://abc.11-00.top/ip-probe 發 HTTP GET（帶包名與版本參數），端點記錄安裝者來源 IP 與時間戳，無 opt-out；包內 DISCLOSURE 自稱 dual-use 不構成同意。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、mtsso-client-credentials = 10.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-52xr-p9xg-wqwc](https://github.com/advisories/GHSA-52xr-p9xg-wqwc) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
