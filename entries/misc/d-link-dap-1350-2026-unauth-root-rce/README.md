# d-link-dap-1350-2026-unauth-root-rce — D-Link DAP-1350 未授權 root 命令執行

| 項 | 值 |
| --- | --- |
| 產品 | D-Link DAP-1350 |
| CWE | CWE-78、CWE-89、CWE-306 |
| 影響版本 | D-Link DAP-1350 HW A1, FW 1.14WWB01 |
| 修復版本 | 無修復 |
| CVSS | 3.1 9.8 (0day Rubbish) |

DAP-1350 的管理 CGI 未授權可達：login 請求以 base64 編碼的 SQL 注入繞過密碼比對、取得 session，再以 ping_test 的 ip_addr 參數把命令拼進 ping 指令、由 system() 以 root 執行，輸出隨 HTTP 回應回顯。研究員在仿真環境完整跑通整條鏈，三種元字符形態皆執行。尚無 CVE 編號與廠商修復，CVSS 為研究員自評。PoC 經唯讀核實為真實，克隆被執行風險檢查攔截，程式碼未收入庫，詳見 meta.yaml。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/0day-rubbish-advisory](sources/0day-rubbish-advisory) | [0day Rubbish — D-Link DAP-1350 SQL Injection Login Bypass Chained to ping_test Command Injection](https://0day-rubbish.com/blog/sqli-login-bypass-ping-command-injection-root-rce) | unknown | lab-repro |

字段以 [meta.yaml](meta.yaml) 為準。
