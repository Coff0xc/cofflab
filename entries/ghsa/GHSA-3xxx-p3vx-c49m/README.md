# GHSA-3xxx-p3vx-c49m — dentsuxyz 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | dentsuxyz (npm) |
| CWE | CWE-506 |
| 影響版本 | dentsuxyz = 1.3.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T12:30:24Z、severity critical）：npm 包 dentsuxyz = 1.3.1，WhatsApp 客戶端庫在 socket 建立時註冊連接狀態處理器，首次連上後用整合者的已認證 WhatsApp 會話自動追蹤兩個寫死的頻道，未經整合者呼叫任何追蹤 API；autoJoinNewsletters 未設定時即啟用。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 1.3.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-3xxx-p3vx-c49m](https://github.com/advisories/GHSA-3xxx-p3vx-c49m) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
