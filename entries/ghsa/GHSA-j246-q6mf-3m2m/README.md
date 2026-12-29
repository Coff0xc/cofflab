# GHSA-j246-q6mf-3m2m — 惡意 npm 包 pixel-shell-assets-c5ee22

| 項 | 值 |
| --- | --- |
| 產品 | pixel-shell-assets-c5ee22 (npm) |
| CWE | CWE-506 |
| 影響版本 | pixel-shell-assets-c5ee22 = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-29T06:30:27Z）：npm 包 pixel-shell-assets-c5ee22（= 1.0.0） shipped 檔案為瀏覽器端錢包竊取載荷，含多家錢包連接與簽名入口、混淆之控制面設定，載入其檔案之頁面會彈出錢包連接提示並將簽名結果送往內嵌控制面，屬加密貨幣錢包 drainer 結構。通告無修復版本（first_patched_version 為空），應移除該包並視載入過其檔案之環境為已入侵、輪換相關秘密。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-29：通告快照核對吻合（type=malware、CWE-506、pixel-shell-assets-c5ee22 = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-j246-q6mf-3m2m](https://github.com/advisories/GHSA-j246-q6mf-3m2m) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
