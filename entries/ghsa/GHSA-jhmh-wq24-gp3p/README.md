# GHSA-jhmh-wq24-gp3p — Vercel eve 自託管未授權 workflow 偽造遠端程式碼執行漏洞

| 項 | 值 |
| --- | --- |
| 產品 | eve (npm) |
| CWE | CWE-94, CWE-306 |
| 影響版本 | eve >= 0.7.0, < 0.83.0（自託管 eve start 加內置 local Workflow world；Vercel 託管與 eve dev 不受影響） |
| 修復版本 | 0.83.0（佇列投遞以隨機 per-process secret 簽名，錯／缺 secret 在分發前拒絕；廠商通告原文） |
| CVSS | 4.0 9.3 (GHSA（倉庫級通告，僅 4.0 口徑，無 3.1）) |

漏洞機制：Vercel eve 自託管 eve start 加內置 local Workflow world（自託管預設）時，/.well-known/workflow/v1/flow 與應用同監聽、接受偽造 workflow 投遞且不驗來源（CWE-306），序列化 run context 可帶攻擊者控制的 compiled-artifact 位置、模組載入器將其作 JS module specifier 在 eve 伺服器程序內執行（CWE-94）（廠商通告原文，僅載機制名）。關鍵限定：workflow 偽造本身只需網路可達、無需登入，但已確認的 RCE 鏈另需伺服器磁碟已有攻擊者可控程式碼檔案，勿寫成無條件 RCE，public_rce 填 false。無 CVE 編號（倉庫級 GHSA，全球 Advisory API 404 已核實）。Aikido（AIKIDO-2026-77675）2026-12-22 公開復現 0.7.0／0.71.0／0.82.0 三版本、2026-12-08 報告 Vercel；修復版 0.83.0 於 2026-10-23 已發布、通告 2026-12-18 才發。廠商 workaround：阻止不可信客戶端到達該端點，舊部署指南建議經反代轉發 /.well-known/workflow/ 的部署應視為已暴露。無已確認在野證據，不翻 wild 旗標。公開 PoC 核實：GitHub 倉庫搜尋零結果，公開復現證據為 Aikido 文章與廠商通告機制描述；watchlist 無拒收裁定。本條為關鍵輪詢 P0 補入，以 GHSA 通告源入庫，PoC 程式碼未收。本倉未執行任何程式碼。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/vercel/eve/security/advisories/GHSA-jhmh-wq24-gp3p](https://github.com/vercel/eve/security/advisories/GHSA-jhmh-wq24-gp3p) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
