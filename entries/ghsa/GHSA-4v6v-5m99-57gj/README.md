# GHSA-4v6v-5m99-57gj — 惡意包 nb-micromamba-kernels (PyPI)

| 項 | 值 |
| --- | --- |
| 產品 | nb-micromamba-kernels (PyPI) |
| CWE | CWE-506 |
| 影響版本 | nb-micromamba-kernels = 99.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T03:31:13Z）：PyPI 包 nb-micromamba-kernels = 99.0.0 為惡意包，預設 pip install sdist 時 setup.py 在 setup() 前無條件呼叫外洩常式，收集主機識別與環境變數，查詢 GCP metadata 伺服器取得 service-account OAuth token、email、project id 與 zone，POST 至硬編碼收集端（campaign 2027-01-nb-micromamba-kernels，OpenSSF MAL-2027-3）。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、nb-micromamba-kernels = 99.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-4v6v-5m99-57gj](https://github.com/advisories/GHSA-4v6v-5m99-57gj) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
