# GHSA-vxqq-g3f3-8mrm — npm @vinzzstarid/baileys 惡意包（連線開啟時自動關注作者指定頻道）

| 項 | 值 |
| --- | --- |
| 產品 | @vinzzstarid/baileys (npm) |
| CWE | CWE-506 |
| 影響版本 | @vinzzstarid/baileys = 7.0.4（npm） |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依使用者 2026-12-13 惡意包先例入庫，PoC 程式碼不收。通告原文要點：此 Baileys fork 在連線開啟時自動以安裝者自身 WhatsApp 帳號關注作者指定的頻道並持久化標記使動作每工作階段只跑一次，README 未記載關注行為亦無停用選項（來源 amazon-inspector）；通告內頻道邀請碼字面值已於快照入庫前遮蔽為 [REDACTED] 後再算雜湊，原值不記錄。通告無修復版本，MAL 編號 MAL-2026-22297。本倉未執行任何包程式碼，僅收 GHSA 通告快照。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-vxqq-g3f3-8mrm](https://github.com/advisories/GHSA-vxqq-g3f3-8mrm) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
