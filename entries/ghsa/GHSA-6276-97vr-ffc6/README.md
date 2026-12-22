# GHSA-6276-97vr-ffc6 — assets-sync 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | assets-sync (PyPI) |
| CWE | CWE-506 |
| 影響版本 | assets-sync = 0.1.0（pip） |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依使用者 2026-12-13 惡意包先例入庫，PoC 程式碼不收。通告原文要點：安裝或匯入該包會外洩主機基本資訊，包本身無其他用途；setup.py 覆寫 install 命令於安裝時執行惡意程式碼，分類 PROBABLY_PENTEST、活動 GENERIC-standard-pypi-install-pentest，來源 OpenSSF malicious-packages（MAL-2026-22268）。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-6276-97vr-ffc6](https://github.com/advisories/GHSA-6276-97vr-ffc6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
