# GHSA-fpj9-hv6c-jw74 — ankitx-helper (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | ankitx-helper (PyPI) |
| CWE | CWE-506 |
| 影響版本 | ankitx-helper = 1.0.0、= 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T15:30:33Z）：PyPI 包 ankitx-helper = 1.0.0、= 1.0.1 為惡意包，安裝期間外洩敏感檔案與環境變數；通告稱其覆寫 setup.py 的 install 命令、在安裝時執行惡意程式碼，外洩憑證並使用 Telegram bot 通道（campaign 2026-12-ishanx-helper，OpenSSF MAL-2026-22537）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、ankitx-helper = 1.0.0／= 1.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-fpj9-hv6c-jw74](https://github.com/advisories/GHSA-fpj9-hv6c-jw74) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
