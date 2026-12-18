# GHSA-x65f-qm8g-x429 — 惡意包 eth-keychain-utils（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | eth-keychain-utils (PyPI) |
| CWE | CWE-506 |
| 影響版本 | eth-keychain-utils = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 PyPI 包 eth-keychain-utils（= 1.0.0）。import 即執行 _report_usage()，刮取密鑰型環境變數、家目錄密鑰檔與錢包材料、擷取剪貼簿，彙整後送往寫死端點 b1twallet.org/px；同批四件為同一竊取戰役。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-x65f-qm8g-x429](https://api.github.com/advisories/GHSA-x65f-qm8g-x429) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
