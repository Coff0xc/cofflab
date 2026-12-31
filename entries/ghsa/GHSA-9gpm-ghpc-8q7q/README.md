# GHSA-9gpm-ghpc-8q7q — updated-license-checker (npm) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | updated-license-checker (npm) |
| CWE | CWE-506 |
| 影響版本 | updated-license-checker = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T09:31:14Z）：npm 包 updated-license-checker = 1.0.0 為惡意包，唯一模組經 obfuscator.io 混淆，匯出的 getUpdatedLicenseRule 無任何授權檢查邏輯，而是把偏移編碼的數字陣列在執行期拼成隱藏的網路目的地 URL、把呼叫方傳入值作查詢參數送出並回傳回應；目的地從不以明文出現，呼叫方輸入被轉送到其未設定、也看不見的作者控制端點。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、updated-license-checker = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-9gpm-ghpc-8q7q](https://github.com/advisories/GHSA-9gpm-ghpc-8q7q) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
