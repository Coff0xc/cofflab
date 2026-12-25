# GHSA-xqr4-x5vq-w8ph — acme-internal 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | acme-internal (PyPI) |
| CWE | CWE-506 |
| 影響版本 | acme-internal = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明本包為帳號遭入侵事件（campaign 2026-12-adalflow-runtime）中發布，import 時下載並執行惡意代碼；分類 MALICIOUS，理由含 infostealer、檔案／環境變數／瀏覽器資料／加密貨幣／憑證外洩、持久化、濫用 .pth。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、acme-internal = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-xqr4-x5vq-w8ph](https://github.com/advisories/GHSA-xqr4-x5vq-w8ph) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
