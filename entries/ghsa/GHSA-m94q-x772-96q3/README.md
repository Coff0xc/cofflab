# GHSA-m94q-x772-96q3 — 惡意包 qorin-ui（pip）

| 項 | 值 |
| --- | --- |
| 產品 | qorin-ui (pip) |
| CWE | CWE-506 |
| 影響版本 | qorin-ui = 1.0.0, = 1.2.3 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 qorin-ui（= 1.0.0, = 1.2.3），setup.py 於安裝期間執行酬載，竊取 .env、錢包、git 憑證、瀏覽器與 SSH 等機密並外洩，命令與控制端點經區塊鏈解析。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-m94q-x772-96q3](https://api.github.com/advisories/GHSA-m94q-x772-96q3) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
