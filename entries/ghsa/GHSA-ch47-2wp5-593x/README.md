# GHSA-ch47-2wp5-593x — 惡意包 issuer_node (crates.io)

| 項 | 值 |
| --- | --- |
| 產品 | issuer_node (crates.io) |
| CWE | CWE-506 |
| 影響版本 | issuer_node = 1.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 crates.io 包 issuer_node（= 1.1.0），無功能代碼，build.rs 於建置時自動回連 OAST 收集端洩漏解析端 IP。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-ch47-2wp5-593x](https://api.github.com/advisories/GHSA-ch47-2wp5-593x) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
