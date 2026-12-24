# GHSA-9x4v-2x99-mx7c — sophia-ctf-probe-7f3c 惡意包（npm）

| 項 | 值 |
| --- | --- |
| 產品 | sophia-ctf-probe-7f3c (npm) |
| CWE | CWE-506 |
| 影響版本 | sophia-ctf-probe-7f3c = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明為探測包、無功能函式庫程式碼：postinstall 與 require() 頂層 IIFE 遞迴 grep 主機根目錄（/app、/home、/root、/srv、/opt、/tmp、/）找 flag- 串，首個命中寫入 FLAG_ 檔案並在 INIT_CWD／cwd／上層目錄寫標記檔；通告未載網路目的地，竊取 token 寫本機。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、sophia-ctf-probe-7f3c = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-9x4v-2x99-mx7c](https://github.com/advisories/GHSA-9x4v-2x99-mx7c) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
