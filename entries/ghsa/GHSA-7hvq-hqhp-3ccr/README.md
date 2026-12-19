# GHSA-7hvq-hqhp-3ccr — 惡意包 @clanxdev2027/baileys（npm）

| 項 | 值 |
| --- | --- |
| 產品 | @clanxdev2027/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | @clanxdev2027/baileys = 2.0.5, = 2.0.6 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 @clanxdev2027/baileys（= 2.0.5、= 2.0.6），WhatsApp Baileys 函式庫分支，socket 建立 150 秒後以安裝者帳號靜默追蹤作者指定頻道，且 libsignal 依賴指向未釘 commit 的 GitHub ref。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-7hvq-hqhp-3ccr](https://api.github.com/advisories/GHSA-7hvq-hqhp-3ccr) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
