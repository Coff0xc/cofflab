# GHSA-9wfr-68rm-xr48 — PyPI 惡意包 claudeeyes

| 項 | 值 |
| --- | --- |
| 產品 | claudeeyes (PyPI) |
| CWE | CWE-506 |
| 影響版本 | claudeeyes = 1.0.4、= 1.0.5、= 1.1.0、= 1.2.0（PyPI） |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依使用者 2026-12-13 惡意包先例入庫，PoC 程式碼不收。通告原文要點：匯入 claudeeyes（PyPI）即外洩憑證、敏感檔案與 SSH 金鑰，另建立持久化並輪詢待執行命令；通告分類 MALICIOUS、活動代號 2026-12-claudeeyes，標籤含混淆、沙箱偵測、abuses-pth、憑證／SSH 金鑰／檔案外洩、持久化與 RAT，來源 OpenSSF malicious-packages（MAL-2026-22305）。通告無修復版本。已安裝或執行者應視為失陷並自另一台電腦輪換全部密鑰。本倉未執行任何包代碼，僅收 GHSA 通告快照。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-9wfr-68rm-xr48](https://github.com/advisories/GHSA-9wfr-68rm-xr48) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
