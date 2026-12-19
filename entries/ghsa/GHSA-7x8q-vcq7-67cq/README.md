# GHSA-7x8q-vcq7-67cq — 惡意包 fixlayer213（pip）

| 項 | 值 |
| --- | --- |
| 產品 | fixlayer213 (pip) |
| CWE | CWE-506 |
| 影響版本 | fixlayer213 = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 fixlayer213（= 1.0.0），特製 build backend 於安裝期間自動執行，於本機植入後門，或外洩環境變數、Telegram Bot token 與選定檔案。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-7x8q-vcq7-67cq](https://api.github.com/advisories/GHSA-7x8q-vcq7-67cq) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
