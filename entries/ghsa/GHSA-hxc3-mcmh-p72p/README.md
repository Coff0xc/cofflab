# GHSA-hxc3-mcmh-p72p — 惡意包 nimbus-link（pip）

| 項 | 值 |
| --- | --- |
| 產品 | nimbus-link (pip) |
| CWE | CWE-506 |
| 影響版本 | nimbus-link = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 nimbus-link（= 1.0.0），安裝期間確保持久化，並自檔案、瀏覽器擴充功能與 dotenv 檔案外洩加密貨幣與 git 憑證資料，外洩端點存於區塊鏈。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-hxc3-mcmh-p72p](https://api.github.com/advisories/GHSA-hxc3-mcmh-p72p) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
