# GHSA-86w8-pwv3-4vph — CubeCart 未授權 PHP 物件注入致遠端程式碼執行

| 項 | 值 |
| --- | --- |
| 產品 | CubeCart |
| CWE | CWE-502 |
| 影響版本 | CubeCart 6.6.0–6.8.6 |
| 修復版本 | 6.8.7 |
| CVSS | unknown |

CubeCart 6.6.0 起自行把 session 存入資料庫；嚴格反序列化失敗時退回舊格式解碼器，以 `allowed_classes => true` 反序列化攻擊者可控文字。未登入訪客可經 `Referer` 標頭觸發退回，偽造 `Config` 物件把 Smarty 模板寫入 `config.store_copyright`，由 GUI 渲染執行命令。廠商通告確認 2026-12-02 已在野利用（針對 6.7.5 商店：改 copyright、執行命令、寫 webshell 至 `images/`）。尚無 CVE 編號，無 CVSS。暫無公開 PoC。

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：升級 CubeCart 至 6.8.7 或以上（通告 GHSA-86w8-pwv3-4vph，2026-12-02 發布）。
- **阻斷**：未能立即升級時套用廠商 hotfix：將 Session::_decodePhpSession() 的 allowed_classes 由 true 改為 false；另在 WAF 阻斷 Referer 或 User-Agent 含序列化物件標記的請求（廠商稱為權宜之計）。
- **識別**：查 config.store_copyright 被改寫或還原、images/ 目錄新增 webshell、Referer 或 User-Agent 含序列化物件標記的請求與異常命令執行。無公開 IOC。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [GHSA-86w8-pwv3-4vph](https://github.com/cubecart/v6/security/advisories/GHSA-86w8-pwv3-4vph) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
