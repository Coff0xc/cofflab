# GHSA-4fpv-pphj-4c89 — 惡意包 @alexa-ai/cli (npm)

| 項 | 值 |
| --- | --- |
| 產品 | @alexa-ai/cli (npm) |
| CWE | CWE-506 |
| 影響版本 | @alexa-ai/cli = 99.0.0、99.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

無實際功能的 npm 包 @alexa-ai/cli（= 99.0.0、99.0.1），preinstall 腳本在安裝時自動向個人 Tailscale 節點回連，帶包名版本與 Amazon 驗證主機探測結果。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-4fpv-pphj-4c89](https://api.github.com/advisories/GHSA-4fpv-pphj-4c89) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
