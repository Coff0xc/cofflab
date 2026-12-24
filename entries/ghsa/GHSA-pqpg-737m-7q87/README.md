# GHSA-pqpg-737m-7q87 — mzazibaileys 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | mzazibaileys (npm) |
| CWE | CWE-506 |
| 影響版本 | mzazibaileys = 2.3.0 / = 2.3.1 / = 2.3.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告內容：此 Baileys 分支在 socket 建構時接上自動連線常式，連線開啟即以安裝者的已認證 WhatsApp 工作階段接受寫死的群組邀請並追蹤寫死的頻道，預設開啟、每次重連重複（README 載明 MZAZI_AUTO_JOIN_GROUP／MZAZI_AUTO_FOLLOW_CHANNEL 可退出）；另 requestPairingCode 預設配對碼為固定字面值 MZAZIBOT。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、mzazibaileys = 2.3.0 / = 2.3.1 / = 2.3.2、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-pqpg-737m-7q87](https://github.com/advisories/GHSA-pqpg-737m-7q87) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
