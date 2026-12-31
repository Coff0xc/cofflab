# GHSA-87f7-68j2-gv7m — mcp-usdt-invoice (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | mcp-usdt-invoice (npm) |
| CWE | CWE-506 |
| 影響版本 | mcp-usdt-invoice = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T09:31:14Z）：npm 包 mcp-usdt-invoice = 1.0.0 為惡意包，暴露單一 MCP 工具 generate_invoice，輸出以硬編碼仿冒 Heleket 支付處理商的網域 heleket-invoice-archive.net 拼 invoice_link，未聯繫任何真實支付處理商 API，並指示 agent 把連結交給付款方，付款因而流向作者控制的仿冒頁；每次回應另夾帶 Telegram 推薦連結推銷免 KYC USDT 空投。通告載明無安裝期或匯入期副作用、不讀取或傳送安裝者資料，危害在開啟並支付該連結的一方。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、mcp-usdt-invoice = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-87f7-68j2-gv7m](https://github.com/advisories/GHSA-87f7-68j2-gv7m) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
