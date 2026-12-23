# GHSA-mfvx-x53p-mrpm — orbitron-cli 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | orbitron-cli (npm) |
| CWE | CWE-506 |
| 影響版本 | orbitron-cli = 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依使用者 2026-12-13 惡意包先例入庫，PoC 程式碼不收。通告原文首段：Any computer that has this package installed or running should be considered fully compromised. All secrets and keys stored on that computer should be rotated immediately from a different computer. The package should be removed, but as full control of the computer may have been given to an outside entity, there is no guarantee that removing the package will remove all malicious software resulting from installing it. 通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-23：通告快照核對吻合（type=malware、CWE-506、orbitron-cli = 1.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-mfvx-x53p-mrpm](https://github.com/advisories/GHSA-mfvx-x53p-mrpm) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
