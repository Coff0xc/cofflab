# GHSA-xcw4-7xwj-xq3f — machine-learning-safe-json (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | machine-learning-safe-json (PyPI) |
| CWE | CWE-506 |
| 影響版本 | machine-learning-safe-json = 1.1.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T06:30:26Z）：PyPI 包 machine-learning-safe-json = 1.1.2 為惡意包，import 時向與套件無關的遠端主機下載內容並直接以 Python exec 執行，無釘選、雜湊或簽名檢查，遠端回傳什麼就執行什麼。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、machine-learning-safe-json = 1.1.2、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-xcw4-7xwj-xq3f](https://github.com/advisories/GHSA-xcw4-7xwj-xq3f) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
