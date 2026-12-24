# GHSA-gw7q-q6vp-4mpx — @invulnerabile/baileys 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | @invulnerabile/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | @invulnerabile/baileys = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告內容：此 WhatsApp 用戶端分支在 validateConnection() 成功後自動執行頻道訂閱常式，將安裝者的已認證 WhatsApp 帳號訂閱至寫死的頻道 JID 120363432421262020@newsletter，無設定旗標可停用、文件明言無退出方式；另附 3.9 MB 預建 WebAssembly VoIP 模組。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、@invulnerabile/baileys = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-gw7q-q6vp-4mpx](https://github.com/advisories/GHSA-gw7q-q6vp-4mpx) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
