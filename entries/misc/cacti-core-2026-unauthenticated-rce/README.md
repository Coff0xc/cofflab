# cacti-core-2026-unauthenticated-rce — Cacti 未授權遠端程式碼執行

| 項 | 值 |
| --- | --- |
| 產品 | Cacti |
| CWE | CWE-20, CWE-89, CWE-78 |
| 影響版本 | Cacti Core 1.2.31（guest 帳號啟用時；具預設 Normal User 權限的登入使用者亦可到達） |
| 修復版本 | 1.2.32（未發佈；修復已合入 1.2.31 分支，commit 8910e2a，2026-11-28） |
| CVSS | 3.1 8.8（GHSA） |

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：1.2.32 正式版尚未發佈（截至條目記錄）；修復已合入 1.2.31 分支 commit 8910e2a（PR #9013），可先套用該 .patch；通告 GHSA-5x85-g4vc-gq53。
- **阻斷**：未修復前：關閉 guest 帳號（Console → Configuration → Settings → Authentication 將 Guest User 設為 No User）；Web 介面置於 VPN 或 allowlist 之後；限制不可信帳號的 Update Profile（realm 20）權限（GHSA 通告建議）。
- **識別**：查 settings_user 表中 preview_graphs_per_page 等數值型偏好存有非數值內容（GHSA 通告建議）；查 poller 設定被改為 shell 命令與未知權限變更。Previdians 蜜罐於 2026-11-27 至 11-30 錄得 1,841 次嘗試、111 個來源 IP；來源 IP 清單無公開資料。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/thn-article](sources/thn-article) | [thehackernews.com — Unpatched Cacti Zero-Day Enables RCE in Just Four HTTP Requests via Guest Access](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html) | unknown | rce-local |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [GHSA-5x85-g4vc-gq53 — Authenticated SQL injection via unvalidated profile setting](https://github.com/advisories/GHSA-5x85-g4vc-gq53) | unknown | rce-local |

字段以 [meta.yaml](meta.yaml) 為準。
