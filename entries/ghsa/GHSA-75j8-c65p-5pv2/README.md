# GHSA-75j8-c65p-5pv2 — 惡意 PyPI 包 ebay-order-management-python-sdk

| 項 | 值 |
| --- | --- |
| 產品 | ebay-order-management-python-sdk (PyPI) |
| CWE | CWE-506 |
| 影響版本 | ebay-order-management-python-sdk = 0.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、severity critical、published 2026-12-28T21:30:31Z）：PyPI 包 ebay-order-management-python-sdk = 0.0.1 為惡意包，通告明載已安裝或執行此包之電腦應視為完全遭入侵，須自另一台電腦立即輪換全部秘密與金鑰，移除包不保證清除全部惡意軟體。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-28：通告快照核對吻合（type=malware、CWE-506、ebay-order-management-python-sdk = 0.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-75j8-c65p-5pv2](https://github.com/advisories/GHSA-75j8-c65p-5pv2) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
