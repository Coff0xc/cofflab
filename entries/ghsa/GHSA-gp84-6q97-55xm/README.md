# GHSA-gp84-6q97-55xm — 惡意包 fixlayer215（pip）

| 項 | 值 |
| --- | --- |
| 產品 | fixlayer215 (pip) |
| CWE | CWE-506 |
| 影響版本 | fixlayer215 = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 fixlayer215（= 1.0.0），特製 build backend 於安裝期間自動執行，於本機植入後門，或外洩環境變數、Telegram Bot token 與選定檔案。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-gp84-6q97-55xm](https://api.github.com/advisories/GHSA-gp84-6q97-55xm) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
