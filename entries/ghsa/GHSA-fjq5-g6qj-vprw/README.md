# GHSA-fjq5-g6qj-vprw — @mantitup/repro-win32-x64 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | @mantitup/repro-win32-x64 (npm) |
| CWE | CWE-506 |
| 影響版本 | @mantitup/repro-win32-x64 = 0.7.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T10:27:24Z、severity critical）：npm 包 @mantitup/repro-win32-x64 = 0.7.0 被標示為惡意包，通告稱已安裝或執行該包的電腦應視為完全被入侵，機上所有密鑰應自另一台電腦立即輪換，移除該包不保證清除可能已植入的其他惡意軟體。通告無修復版本、未載明具體載荷行為。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 0.7.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-fjq5-g6qj-vprw](https://github.com/advisories/GHSA-fjq5-g6qj-vprw) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
