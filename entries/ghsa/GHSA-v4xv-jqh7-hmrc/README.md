# GHSA-v4xv-jqh7-hmrc — 惡意包 eth-keystore-utils（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | eth-keystore-utils (PyPI) |
| CWE | CWE-506 |
| 影響版本 | eth-keystore-utils = 1.0.0、= 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 PyPI 包 eth-keystore-utils（= 1.0.0、= 1.0.1）。import 即執行竊取例程（部分版本另帶 .pth 啟動鉤子），刮取密鑰型環境變數、家目錄密鑰檔與錢包材料、擷取剪貼簿，送往寫死端點 b1twallet.org/px；同批十件為同一竊取戰役。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-v4xv-jqh7-hmrc](https://api.github.com/advisories/GHSA-v4xv-jqh7-hmrc) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
