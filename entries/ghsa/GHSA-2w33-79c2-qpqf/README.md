# GHSA-2w33-79c2-qpqf — 惡意包 quartz-tools（pip）

| 項 | 值 |
| --- | --- |
| 產品 | quartz-tools (pip) |
| CWE | CWE-506 |
| 影響版本 | quartz-tools = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 quartz-tools（= 1.0.0），setup.py 於安裝期間執行酬載，竊取 .env、錢包、git 憑證、瀏覽器與 SSH 等機密並外洩，命令與控制端點經區塊鏈解析。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-2w33-79c2-qpqf](https://api.github.com/advisories/GHSA-2w33-79c2-qpqf) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
