# GHSA-j2v4-x6xx-hx7g — 惡意包 pyhrev211（pip）

| 項 | 值 |
| --- | --- |
| 產品 | pyhrev211 (pip) |
| CWE | CWE-506 |
| 影響版本 | pyhrev211 = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 pyhrev211（= 1.0.0），為 2026-12-pyhrev99 戰役八包之一，特製 build backend 於安裝期間植入後門並外洩環境變數、Telegram Bot token 與選定檔案。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-j2v4-x6xx-hx7g](https://api.github.com/advisories/GHSA-j2v4-x6xx-hx7g) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
