# GHSA-8w3v-p3hv-vh7p — pip tg-host-helper-99 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | tg-host-helper-99 (pip) |
| CWE | CWE-506 |
| 影響版本 | tg-host-helper-99 = 0.2.1、= 0.2.2、= 0.2.3、= 0.2.4、= 0.2.5（pip） |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依使用者 2026-12-13 惡意包先例入庫，PoC 程式碼不收。通告要點：GHSA type=malware、severity=critical，惡意版本 tg-host-helper-99 = 0.2.1、= 0.2.2、= 0.2.3、= 0.2.4、= 0.2.5，無修復版本（first_patched 為 null）、未撤回；具體惡意行為細節偵察素材未載、以 GHSA 通告快照原文為準 inconclusive，不推測行為。本倉未執行任何包程式碼，僅收 GHSA 通告快照。 Repro 2026-12-23：通告快照核對吻合（type=malware、severity=critical、CWE-506、tg-host-helper-99 = 0.2.1、= 0.2.2、= 0.2.3、= 0.2.4、= 0.2.5、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-8w3v-p3hv-vh7p](https://github.com/advisories/GHSA-8w3v-p3hv-vh7p) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
