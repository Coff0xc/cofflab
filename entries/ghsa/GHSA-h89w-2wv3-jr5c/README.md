# GHSA-h89w-2wv3-jr5c — 惡意包 ashvale-garnet（npm）

| 項 | 值 |
| --- | --- |
| 產品 | ashvale-garnet (npm) |
| CWE | CWE-506 |
| 影響版本 | ashvale-garnet = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 ashvale-garnet（= 1.0.0），為 npm 帳號 setarekadivar1 行動裝置流量重導器戰役之一。唯一程式碼 index.js 在載入頁面中執行，視口寬度小於 450 px 時等待 100 ms 後將訪客重導至 hi[.]mazgun[.]us/zo/，桌面寬度訪客不受影響；目的地再把行動瀏覽器轉往仿冒發薪日貸款獲客站。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-h89w-2wv3-jr5c](https://api.github.com/advisories/GHSA-h89w-2wv3-jr5c) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
