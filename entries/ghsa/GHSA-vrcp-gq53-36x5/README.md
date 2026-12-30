# GHSA-vrcp-gq53-36x5 — ishanx-helper (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | ishanx-helper (PyPI) |
| CWE | CWE-506 |
| 影響版本 | ishanx-helper = 1.0.1, = 1.0.0, = 1.0.2, = 1.0.3 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-30T21:31:24Z）：PyPI 包 ishanx-helper = 1.0.1, = 1.0.0, = 1.0.2, = 1.0.3 為惡意包。setup.py 在 pip install 時直接執行；掃描全部程序的環境變數與命令列竊取 Telegram 式權杖與密鑰，走訪常見目錄打包 .py／.db／.env 等檔案，經 Telegram Bot API 外送。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-30：通告快照核對吻合（type=malware、CWE-506、ishanx-helper = 1.0.1, = 1.0.0, = 1.0.2, = 1.0.3、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-vrcp-gq53-36x5](https://github.com/advisories/GHSA-vrcp-gq53-36x5) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
