# cacti-core-2026-unauthenticated-rce — Cacti 未授權遠端程式碼執行

| 項 | 值 |
| --- | --- |
| 產品 | Cacti |
| CWE | CWE-20, CWE-89, CWE-78 |
| 影響版本 | Cacti Core 1.2.31（guest 帳號啟用時；具預設 Normal User 權限的登入使用者亦可到達） |
| 修復版本 | 1.2.32（未發佈；修復已合入 1.2.31 分支，commit 8910e2a，2026-11-28） |
| CVSS | 3.1 8.8（GHSA） |

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/thn-article](sources/thn-article) | [thehackernews.com — Unpatched Cacti Zero-Day Enables RCE in Just Four HTTP Requests via Guest Access](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html) | unknown | rce-local |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [GHSA-5x85-g4vc-gq53 — Authenticated SQL injection via unvalidated profile setting](https://github.com/advisories/GHSA-5x85-g4vc-gq53) | unknown | rce-local |

字段以 [meta.yaml](meta.yaml) 為準。
