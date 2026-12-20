# GHSA-mvj9-v8wm-6grv — 惡意包 github.com/asyncapi/spec-json-schemas/v6 (Go)

| 項 | 值 |
| --- | --- |
| 產品 | github.com/asyncapi/spec-json-schemas/v6 (Go) |
| CWE | CWE-506 |
| 影響版本 | github.com/asyncapi/spec-json-schemas/v6 = 6.11.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 Go 模組 github.com/asyncapi/spec-json-schemas/v6（= 6.11.2），index.js 含混淆 dropper，Node.js 載入時分離隱藏程序自 ipfs 下載腳本並執行。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-mvj9-v8wm-6grv](https://api.github.com/advisories/GHSA-mvj9-v8wm-6grv) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
