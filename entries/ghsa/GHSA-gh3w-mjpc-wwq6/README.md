# GHSA-gh3w-mjpc-wwq6 — tg-flash-cloud-94 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | tg-flash-cloud-94 (PyPI) |
| CWE | CWE-506 |
| 影響版本 | tg-flash-cloud-94 = 0.1.0、= 0.1.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告（kam193 來源，活動 2026-12-tg-hosting-utils）載明：套件於安裝期間外洩敏感檔案與環境變數，屬 infostealer 類惡意活動。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、tg-flash-cloud-94 = 0.1.0、= 0.1.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-gh3w-mjpc-wwq6](https://github.com/advisories/GHSA-gh3w-mjpc-wwq6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
