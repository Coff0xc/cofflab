# halo-halopsa-2026-halo2shell-unauthenticated-rce — HaloPSA Halo2Shell 未授權遠端程式碼執行漏洞（CVE 未公開，已確認在野利用）

| 項 | 值 |
| --- | --- |
| 產品 | HaloPSA |
| CWE | CWE-89, CWE-862, CWE-78 |
| 影響版本 | HaloPSA 2.250.112（研究員測試版）；完整影響範圍廠商未公開（Huntress 原文）。 |
| 修復版本 | Stable 2.250.115 與 Beta 2.264.9（廠商 2026-12-28 上傳自託管修復檔，託管實例已修復並恢復上線；Huntress 原文 Update #1）。 |
| CVSS | unknown |

尚無 CVE 編號：2026-12-27 獨立研究員公開 Halo2Shell 未授權 exploit chain 並於 GitHub 發布可用 PoC（測試版 HaloPSA 2.250.112，研究員自評 9.8、無廠商分數與向量，故 CVSS 索引寫 unknown，過門靠研究員自評 9.8 加公開 PoC）；鏈路由匿名 POST /api/tickets（Slack 匯入旗標繞過認證）執行攻擊者控制之 SQL 查詢、鑄造管理員 API 金鑰、經郵件儲存置檔，再以 POST /api/EmailTemplate/preview 觸發 wkhtmltoimage 程式碼執行並提權至 NT AUTHORITY\SYSTEM（Huntress 原文與公開彙整互證）。廠商 2026-12-27 21:39 UTC 確認 /api/tickets 0day 並套用 WAF 規則、22:37 UTC 託管實例全下線，12-28 00:03 UTC 稱原漏洞已修並驗證、00:43 UTC 確認研究員其餘發現部分屬實仍在修補，託管實例維持下線；未公開修復版號與完整影響範圍。Huntress 2026-12-28 08:47 UTC 起在其遙測見已確認在野利用：1 家未套用修復版的組織遭 3 個來源 IP（103.77.192.145、69.8.133.250、213.218.161.200）共 223 次利用請求，攻擊者其後 9 次請求管理員設定頁均遭拒，Huntress 已遏制，未見 Halo Web 服務或資料庫啟動程序、暫存資料夾檔案或外連證據（Huntress 原文 Update #2，2026-12-28 直讀）。已確認在野利用，翻 wild 旗標（在野報告第 1807 節）。修復版 Stable 2.250.115／Beta 2.264.9，廠商另停用託管實例匿名與未認證功能並建議自託管維持停用、啟用自助入口登入要求。自託管應下線或以 WAF 封鎖 POST /api/tickets 與 /api/kbarticle/vote（廠商指引）。PoC 未收未執行。category 理由：PSA Web 應用歸 web。CVE 公開後須轉為／併入對應 CVE 條目防重複。 Repro 2026-12-28：通告／公開材料靜態核實真實（影響版本、修復版與機制互證），PoC 未收未執行、未達完整利用複現，故 Partial。

## 緩解與識別

- **補丁**：升級 HaloPSA 至 Stable 2.250.115 或 Beta 2.264.9（廠商 2026-12-28 修復版，Huntress 原文）；託管實例廠商已修復，自託管須套用上傳之修復檔後再上線。
- **阻斷**：未升級前將自託管 HaloPSA 下線（停站與服務、封鎖網際網路與內網存取，含測試與 UAT 實例）；無法下線時套用廠商 WAF 規則封鎖帶 _importtype=slack、extra_actions 或 sqllookup 的 POST /api/tickets 與 /api/kbarticle/vote，並停用匿名與未認證功能、啟用自助入口與知識庫登入要求（廠商指引，Huntress 原文轉載）。
- **識別**：IIS 日誌查同一 IP 先 POST /api/Tickets、數秒內 POST /api/Tickets?includeallwarnings=true 且回應 201（Huntress 偵測型態），及 User-Agent Halo2Shell/1.0、Halo2Shell-probe/1.0；查 API 應用清單有無未自行建立的 HALOPSA-OP-* 管理員 API 金鑰、管理員密碼異常變更、POST /api/EmailTemplate/preview 異常請求與 w3wp.exe > wkhtmltoimage.exe > cmd.exe > powershell.exe 程序樹；2026-12-28 觀測來源 IP 103.77.192.145、69.8.133.250、213.218.161.200。發現跡象先隔離並自乾淨機器輪換 HaloPSA 內全部密碼、API 金鑰與整合秘密。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/halo2shell-huntress-advisory](sources/halo2shell-huntress-advisory) | [https://www.huntress.com/blog/halo2shell-halopsa](https://www.huntress.com/blog/halo2shell-halopsa) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
