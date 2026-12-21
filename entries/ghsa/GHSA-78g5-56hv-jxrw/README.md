# GHSA-78g5-56hv-jxrw — python-lib-tmobile-poptoken-builder 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | python-lib-tmobile-poptoken-builder (PyPI) |
| CWE | CWE-506 |
| 影響版本 | python-lib-tmobile-poptoken-builder = 0.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數。通告載明安裝或匯入即外洩主機基本資訊（如 IP、使用者名稱），套件無其他用途，setup.py 覆寫 install 命令於安裝期執行惡意程式碼；通告歸類 PROBABLY_PENTEST。來源 kam193 經 OpenSSF，MAL-2026-22174。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-78g5-56hv-jxrw](https://api.github.com/advisories/GHSA-78g5-56hv-jxrw) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
