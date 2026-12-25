# GHSA-8gpv-8vf9-f4c6 — adalflow-runtime 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | adalflow-runtime (PyPI) |
| CWE | CWE-506 |
| 影響版本 | adalflow-runtime = 0.499485.0、0.499486.0、0.1798150875.0、0.1798153140.0、0.1798153224.0、0.1798153762.0、0.1798154024.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明 adalflow 遭入侵，惡意載荷藏於本包 metadata 作 fallback；載荷外洩憑證、敏感環境變數、加密貨幣錢包秘密與瀏覽器資料等（campaign 2026-12-adalflow-runtime，理由含 infostealer、持久化、濫用 .pth）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、adalflow-runtime = 0.499485.0、0.499486.0、0.1798150875.0、0.1798153140.0、0.1798153224.0、0.1798153762.0、0.1798154024.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-8gpv-8vf9-f4c6](https://github.com/advisories/GHSA-8gpv-8vf9-f4c6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
