# halo-halopsa-2026-halo2shell-unauthenticated-rce — HaloPSA Halo2Shell 未授權遠端程式碼執行漏洞（CVE 未公開）

| 項 | 值 |
| --- | --- |
| 產品 | HaloPSA |
| CWE | CWE-89, CWE-862, CWE-78 |
| 影響版本 | HaloPSA 2.250.112（研究員測試版）；完整影響範圍廠商未公開（Huntress 原文）。 |
| 修復版本 | 廠商 2026-12-28 00:03 UTC 稱原漏洞已修並驗證，其餘研究員發現仍在修補；未公開修復版號，託管實例維持下線。 |
| CVSS | unknown |

尚無 CVE 編號：2026-12-27 獨立研究員公開 Halo2Shell 未授權 exploit chain 並於 GitHub 發布可用 PoC（測試版 HaloPSA 2.250.112，研究員自評 9.8、無廠商分數與向量，故 CVSS 索引寫 unknown，過門靠研究員自評 9.8 加公開 PoC）；鏈路由匿名 POST /api/tickets（Slack 匯入旗標繞過認證）執行攻擊者控制之 SQL 查詢、鑄造管理員 API 金鑰、經郵件儲存置檔，再以 POST /api/EmailTemplate/preview 觸發 wkhtmltoimage 程式碼執行並提權至 NT AUTHORITY\SYSTEM（Huntress 原文與公開彙整互證）。廠商 2026-12-27 21:39 UTC 確認 /api/tickets 0day 並套用 WAF 規則、22:37 UTC 託管實例全下線，12-28 00:03 UTC 稱原漏洞已修並驗證、00:43 UTC 確認研究員其餘發現部分屬實仍在修補，託管實例維持下線；未公開修復版號與完整影響範圍。Huntress 明言未觀察到在野利用，不翻 wild 旗標。自託管應下線或以 WAF 封鎖 POST /api/tickets 與 /api/kbarticle/vote（廠商指引）。PoC 未收未執行。category 理由：PSA Web 平台歸 web。CVE 公布後須轉為／併入對應 CVE 條目防重複。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/halo2shell-huntress-advisory](sources/halo2shell-huntress-advisory) | [https://www.huntress.com/blog/halo2shell-halopsa](https://www.huntress.com/blog/halo2shell-halopsa) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
