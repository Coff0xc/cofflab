# GHSA-g3r2-r2wc-6cgx — @zervonexdev/baileys 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | @zervonexdev/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | = 6.0.4 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載 lib/Socket/newsletter.js 註冊 connection.update 處理器，連線開啟 3 秒後及其後每 30 秒，以整合者已認證 WhatsApp 帳號對兩個硬編碼頻道 JID 發出 newsletter follow 變更並靜音該等頻道管理通知，預設 autoFollowNewsletter: true 啟用、無需整合者呼叫（amazon-inspector 來源）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、= 6.0.4、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-g3r2-r2wc-6cgx](https://github.com/advisories/GHSA-g3r2-r2wc-6cgx) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
