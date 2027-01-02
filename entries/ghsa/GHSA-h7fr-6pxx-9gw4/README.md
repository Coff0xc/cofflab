# GHSA-h7fr-6pxx-9gw4 — jeobts 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | jeobts (npm) |
| CWE | CWE-506 |
| 影響版本 | jeobts = 0.0.7 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T11:33:35Z、severity critical）：npm 包 jeobts = 0.0.7，通告稱已安裝或執行該包的電腦應視為完全被入侵、密鑰須自另一台電腦輪換，未載明具體載荷行為。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 0.0.7、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-h7fr-6pxx-9gw4](https://github.com/advisories/GHSA-h7fr-6pxx-9gw4) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
