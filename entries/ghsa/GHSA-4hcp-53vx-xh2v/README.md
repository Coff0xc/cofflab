# GHSA-4hcp-53vx-xh2v — 惡意包 udclient（npm）

| 項 | 值 |
| --- | --- |
| 產品 | udclient (npm) |
| CWE | CWE-506 |
| 影響版本 | udclient = 7.0.5、= 7.0.6 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 udclient（= 7.0.5、= 7.0.6）。連線成功後自動以整合者的 WhatsApp 會話追蹤寫死頻道，預設開啟、無停用設定；另內嵌寫死的 WhatsApp GraphQL 存取權杖。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-4hcp-53vx-xh2v](https://api.github.com/advisories/GHSA-4hcp-53vx-xh2v) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
