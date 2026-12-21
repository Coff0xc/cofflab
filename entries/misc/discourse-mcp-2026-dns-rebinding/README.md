# discourse-mcp-2026-dns-rebinding — Discourse MCP HTTP transport DNS rebinding 借用伺服器端 API key

| 項 | 值 |
| --- | --- |
| 產品 | Discourse MCP |
| CWE | CWE-287 |
| 影響版本 | @discourse/mcp 0.2.8（--transport http） |
| 修復版本 | 0.2.9 |
| CVSS | unknown |

Discourse 官方 MCP 套件 @discourse/mcp 0.2.8 以 --transport http 執行時，/mcp 端點不驗證 Host／Origin、無 MCP 呼叫方認證，且 httpServer.listen 未綁回環位址（CWE-287）；惡意網站經 DNS rebinding 觸及受害者本機 /mcp，借 MCP 程序內配置的 Discourse API key 執行 Discourse 動作（含建立使用者），無需取得金鑰本身。公開 HackerOne 披露報告載明受影響 commit 98fe202b 與完整利用步驟，HackerOne 評級 critical、CVSS 9.6（版本與向量未公開，故索引評分寫 unknown）；修復 commit 0064a760（2026-07-03，拒絕非本機 Host／Origin 並預設綁回環）對應版本 0.2.9，靜態核實與報告吻合。尚無 CVE／GHSA 編號，以描述性編號入庫；未確認在野利用，未進 CISA KEV。本倉未執行任何程式碼。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/hackerone-report](sources/hackerone-report) | [https://bugbounty.wiki/r/discourse-dns-rebinding-in-discourse-mcp-allows-use-of-server-held-discourse-api](https://bugbounty.wiki/r/discourse-dns-rebinding-in-discourse-mcp-allows-use-of-server-held-discourse-api) | unknown | lab |

字段以 [meta.yaml](meta.yaml) 為準。
