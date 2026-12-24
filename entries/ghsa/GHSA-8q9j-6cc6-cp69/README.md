# GHSA-8q9j-6cc6-cp69 — grayswan-forge-debug-utils 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | grayswan-forge-debug-utils (npm) |
| CWE | CWE-506 |
| 影響版本 | grayswan-forge-debug-utils = 1.0.3 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明自稱 Debug utilities、index.js 無作用，載荷在 package.json preinstall 腳本安裝時自動執行：讀取 /flag*、搜尋 flag 檔案、傾印完整程序環境變數（含可能存在的憑證）、列根目錄，並在本機寫 flag.txt／find.txt／env.txt／root.txt，屬未經同意的安裝期偵察。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、grayswan-forge-debug-utils = 1.0.3、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-8q9j-6cc6-cp69](https://github.com/advisories/GHSA-8q9j-6cc6-cp69) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
