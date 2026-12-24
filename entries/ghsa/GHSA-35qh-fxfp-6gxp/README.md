# GHSA-35qh-fxfp-6gxp — mtsso-identity-skills-official 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | mtsso-identity-skills-official (npm) |
| CWE | CWE-506 |
| 影響版本 | mtsso-identity-skills-official = 10.1.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告（amazon-inspector 來源）載明：套件無宣稱功能，postinstall 生命週期鉤子於 npm install 時自動向寫死的第三方主機 abc.11-00.top 發出明文 HTTP GET 信標，洩漏安裝事實與來源 IP。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、mtsso-identity-skills-official = 10.1.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-35qh-fxfp-6gxp](https://github.com/advisories/GHSA-35qh-fxfp-6gxp) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
