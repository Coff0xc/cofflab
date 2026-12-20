# GHSA-29gv-r3pq-xr2c — 惡意包 numkeys_cli (crates.io)

| 項 | 值 |
| --- | --- |
| 產品 | numkeys_cli (crates.io) |
| CWE | CWE-506 |
| 影響版本 | numkeys_cli = 1.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 crates.io 包 numkeys_cli（= 1.1.0），無功能代碼，build.rs 於建置時自動回連 OAST 收集端洩漏解析端 IP。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-29gv-r3pq-xr2c](https://api.github.com/advisories/GHSA-29gv-r3pq-xr2c) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
