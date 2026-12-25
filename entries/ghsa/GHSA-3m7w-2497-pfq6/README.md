# GHSA-3m7w-2497-pfq6 — bitget-wallet-skill-cli 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | bitget-wallet-skill-cli (PyPI) |
| CWE | CWE-506 |
| 影響版本 | = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載該包為代理、暴露惡意相依，竊取私鑰並替換交易收款地址，活動 2026-12-bitget-wallet-skill（kam193／OpenSSF 來源）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、= 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-3m7w-2497-pfq6](https://github.com/advisories/GHSA-3m7w-2497-pfq6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
