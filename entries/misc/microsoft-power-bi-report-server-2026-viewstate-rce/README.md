# microsoft-power-bi-report-server-2026-viewstate-rce — Microsoft Power BI Report Server 零日漏洞洩漏 ASP.NET Machine Key 偽造 __VIEWSTATE 致遠端程式碼執行

| 項 | 值 |
| --- | --- |
| 產品 | Microsoft Power BI Report Server |
| CWE | — |
| 影響版本 | Power BI Report Server（受影響版本未公開；Zscaler 未披露目標組織與版本） |
| 修復版本 | 無修復（截至 Zscaler 2026-12-10 更新，未見 Microsoft 通告或修補程式） |
| CVSS | unknown |

Zscaler ThreatLabz 於 2026-12-09 報告：未具名中文行為體於 2026 年 9–11 月以開源 agentic 攻擊框架 Cairn 攻擊 50 多家組織（主要台灣與東南亞）；其中一起 Power BI Report Server 入侵中，Cairn 發現零日漏洞、可洩漏 ASP.NET machine key，隨後偽造 __VIEWSTATE 載荷取得 RCE。無 CVE 編號、無修補程式。暫無公開 PoC。

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：無修復版、無 CVE 編號；截至 Zscaler ThreatLabz 2026-12-10 更新，未見 Microsoft 通告或修補程式。
- **阻斷**：Power BI Report Server 不對公網開放，限制管理員帳號與來源 IP；疑似 machine key 外洩時輪換 ASP.NET machine key 並清查伺服器。
- **識別**：戰役 IOC 為 170.205.30.211、170.205.31.53 與 asdqwe.faoiai68.xyz（Zscaler 報告，屬戰役層級）；查異常 __VIEWSTATE 請求與 Power BI Report Server 行程異常子程序。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/zscaler-threatlabz](sources/zscaler-threatlabz) | [https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
