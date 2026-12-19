# GHSA-8554-wm92-m9hf — 惡意包 nexo-utils（pip）

| 項 | 值 |
| --- | --- |
| 產品 | nexo-utils (pip) |
| CWE | CWE-506 |
| 影響版本 | nexo-utils = 0.0.1, = 0.0.2, = 0.0.4, = 0.0.5, = 0.0.10, = 0.0.30, = 0.0.40, = 0.0.50, = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 nexo-utils（= 0.0.1, = 0.0.2, = 0.0.4, = 0.0.5, = 0.0.10, = 0.0.30, = 0.0.40, = 0.0.50, = 1.0.0），安裝期間確保持久化，並自檔案、瀏覽器擴充功能與 dotenv 檔案外洩加密貨幣與 git 憑證資料，外洩端點存於區塊鏈。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-8554-wm92-m9hf](https://api.github.com/advisories/GHSA-8554-wm92-m9hf) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
