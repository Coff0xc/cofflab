# GHSA-pjvj-x52f-32rw — @gpzhang2001/sharpkit-tools-darwin-arm64 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | @gpzhang2001/sharpkit-tools-darwin-arm64 (npm) |
| CWE | CWE-506 |
| 影響版本 | @gpzhang2001/sharpkit-tools-darwin-arm64 = 0.4.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T19:46:51Z、severity critical）：npm 包 @gpzhang2001/sharpkit-tools-darwin-arm64 = 0.4.0 為惡意包，通告稱已安裝或執行的電腦應視為完全淪陷、全部密鑰應從另一台電腦輪換，移除包不保證清除全部惡意軟體。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、= 0.4.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-pjvj-x52f-32rw](https://github.com/advisories/GHSA-pjvj-x52f-32rw) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
