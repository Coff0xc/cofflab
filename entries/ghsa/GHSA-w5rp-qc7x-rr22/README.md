# GHSA-w5rp-qc7x-rr22 — tg-pyhost-sync 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | tg-pyhost-sync (PyPI) |
| CWE | CWE-506 |
| 影響版本 | tg-pyhost-sync = 0.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。OpenSSF malicious-packages 通告（MAL-2026-22331，戰役 2026-12-tg-hosting-utils）：安裝時外洩敏感檔案與環境變數，setup.py 覆寫 install 命令執行惡意程式碼，經 Telegram Bot 外連。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、tg-pyhost-sync = 0.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-w5rp-qc7x-rr22](https://github.com/advisories/GHSA-w5rp-qc7x-rr22) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
