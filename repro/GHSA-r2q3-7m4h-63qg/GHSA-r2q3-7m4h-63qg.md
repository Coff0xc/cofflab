# GHSA-r2q3-7m4h-63qg — 復現報告（Full）

## 目標

與 CVE-2026-122244 同一通告：Budibase Builder 跨權限儲存型 XSS（CVSS 3.1 7.7，CWE-79/116/1021）。低權限 BASIC 使用者或公開表單訪客存入 HTML/JS，管理員在 Builder 開表預覽綁定時以 `{@html}` 渲染執行。影響 `@budibase/server < 4.0.0`；修復於 3.50.0 / 4.0.0。本條為無 CVE 編號的 GHSA 條目，獨立重跑同一探針驗證。

## 方法與限制

- clone 內只有 GHSA 通告 JSON，無 PoC 程式碼。依通告逐字重現 `jsonFormatter.format()`（見 CVE-2026-122244 報告），以 `probe_budibase.py` 在沙箱內獨立執行一次。
- 漏洞版：三處 replace 為 no-op；只有引號字串「值」過 `escapeHtml`，物件「鍵」不轉義。修復版：整段先轉義。
- 輸入：鍵位 `<img src=x onerror=alert(1)>`、值位 `<img src=x onerror=alert(document.domain)>`。

## 關鍵輸出（見 `run/run.log`）

- 漏洞版 live `<img>` 標籤 1 個：`<img src=x onerror=alert(1)>`（鍵位）。
- 漏洞版值位 payload 已被轉義為 `&lt;img src=x onerror=alert(document.domain)&gt;`，與通告一致。
- 修復版 live `<img>` 標籤 0 個，兩處皆為 `&lt;img ...&gt;`。
- 探針結論：`RESULT: VULN-REPRODUCED + FIX-DIFFERS`，rc=0。

## 修復版差分

| | 漏洞版 | 修復版 |
| --- | --- | --- |
| live `<img>` 標籤數 | 1（鍵位） | 0 |
| 鍵位 payload | 原文輸出 | `&lt;img ...&gt;` |
