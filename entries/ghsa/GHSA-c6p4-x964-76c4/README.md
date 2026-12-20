# GHSA-c6p4-x964-76c4 — 惡意包 @glady/glady-rn-uikit-lib (npm)

| 項 | 值 |
| --- | --- |
| 產品 | @glady/glady-rn-uikit-lib (npm) |
| CWE | CWE-506 |
| 影響版本 | @glady/glady-rn-uikit-lib = 999.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 @glady/glady-rn-uikit-lib（= 999.0.0），無實際函式庫程式碼，postinstall 收集主機識別資訊與出口 IP 並外送至寫死的 ntfy.sh 主題。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-c6p4-x964-76c4](https://api.github.com/advisories/GHSA-c6p4-x964-76c4) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
