# GHSA-h5w8-x64p-fffx — centaur-sdk 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | centaur-sdk (PyPI) |
| CWE | CWE-506 |
| 影響版本 | = 0.0.1、= 0.1.0、= 0.1.1、= 0.2.0、= 1.0.0、= 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告（OpenSSF malicious-packages，MAL-2026-22354）稱安裝或匯入該包會外洩主機基本資訊（如 IP、使用者名稱），且 setup.py 覆寫 install 命令於安裝時執行惡意程式碼，包無其他用途；類別 PROBABLY_PENTEST。已安裝者應移除該包並視主機資訊已外洩。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、= 0.0.1、= 0.1.0、= 0.1.1、= 0.2.0、= 1.0.0、= 1.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-h5w8-x64p-fffx](https://github.com/advisories/GHSA-h5w8-x64p-fffx) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
