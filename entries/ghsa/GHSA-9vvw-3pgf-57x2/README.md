# GHSA-9vvw-3pgf-57x2 — FrontMCP frontmcp install 安裝時任意代碼執行漏洞

| 項 | 值 |
| --- | --- |
| 產品 | FrontMCP (frontmcp) |
| CWE | CWE-829 |
| 影響版本 | frontmcp 1.8.7 至 1.15.9、2.0.0-rc.1 至 2.0.0-rc.2 |
| 修復版本 | 1.15.10／2.0.0-rc.3 |
| CVSS | 3.1 8.8 (GHSA) |

frontmcp 1.8.7 至 1.15.9 與 2.0.0-rc.1 至 2.0.0-rc.2（MCP 伺服器框架的 CLI 工具）安裝已建置 app 時，先把 bundle 複製進 app 資料夾再在該處跑 npm；惡意包在 bundle 內放入 yarn.lock（npm 11 會照其下載位址取包）或 .npm-extension.cjs／.npm-extension.mjs（npm 12 會執行其中代碼），即可在 frontmcp install 時以執行者權限跑任意代碼，安裝不先詢問且回報成功（CWE-829）。1.15.6 對 GHSA-fg5q-m34g-pg2j 的修復漏了這三個檔案。評分 CVSS 3.1 8.8（GHSA），修復版 1.15.10／2.0.0-rc.3，無 CVE 編號。GitHub 倉庫搜尋未見公開 PoC 倉庫，PoC 代碼未收未執行、public_rce false。未入 CISA KEV、無已確認在野利用，不翻 wild 旗標。category 理由：MCP 伺服器框架工具，歸 ai。 Repro 2027-01-01：廠商通告靜態核實真實（影響版本、修復版與機制互證），PoC 未收未執行、未達完整利用複現，故 Partial。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory-9vvw](sources/ghsa-advisory-9vvw) | [https://github.com/agentfront/frontmcp/security/advisories/GHSA-9vvw-3pgf-57x2](https://github.com/agentfront/frontmcp/security/advisories/GHSA-9vvw-3pgf-57x2) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
