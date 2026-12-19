# GHSA-2pq3-6jvx-fx25 — 惡意包 memfix212（pip）

| 項 | 值 |
| --- | --- |
| 產品 | memfix212 (pip) |
| CWE | CWE-506 |
| 影響版本 | memfix212 = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 memfix212（= 1.0.0），特製 build backend（hook.py）於安裝期間自動執行，於本機植入後門，或外洩環境變數、Telegram Bot token 與選定檔案。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-2pq3-6jvx-fx25](https://api.github.com/advisories/GHSA-2pq3-6jvx-fx25) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
