# GHSA-88v9-859v-8453 — bitget-wallet-cli 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | bitget-wallet-cli (PyPI) |
| CWE | CWE-506 |
| 影響版本 | = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載 proxy 載入惡意依賴，活動 2026-12-bitget-wallet-skill，類別 crypto 相關竊取。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、= 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-88v9-859v-8453](https://github.com/advisories/GHSA-88v9-859v-8453) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
