# GHSA-6vh8-p8w5-5x5q — adalflow 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | adalflow (PyPI) |
| CWE | CWE-506 |
| 影響版本 | adalflow = 1.1.5、1.1.6、1.1.7、1.1.8、1.1.9、1.1.10、1.1.11、1.1.12、1.1.13 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明 adalflow 上列版本遭入侵，惡意載荷藏於 adalflow-runtime 等包的 metadata 作 fallback；載荷外洩憑證、敏感環境變數、加密貨幣錢包秘密與瀏覽器資料等（campaign 2026-12-adalflow-runtime）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、adalflow = 1.1.5、1.1.6、1.1.7、1.1.8、1.1.9、1.1.10、1.1.11、1.1.12、1.1.13、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-6vh8-p8w5-5x5q](https://github.com/advisories/GHSA-6vh8-p8w5-5x5q) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
