# GHSA-3734-9qfw-pqxm — 惡意包 lighter-points-mcp（pip）

| 項 | 值 |
| --- | --- |
| 產品 | lighter-points-mcp (pip) |
| CWE | CWE-506 |
| 影響版本 | lighter-points-mcp = 1.0.0, = 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 lighter-points-mcp（= 1.0.0, = 1.0.1），假冒唯讀 Lighter 積分 MCP 伺服器，setup.py 於 Windows 安裝期間向外部主機下載 XOR 編碼酬載、冒充 Edge WebView 元件落地，以 COM 劫持持久化並每 60 秒重新下載安裝。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-3734-9qfw-pqxm](https://api.github.com/advisories/GHSA-3734-9qfw-pqxm) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
