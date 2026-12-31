# GHSA-2h3w-8pjc-7fc8 — squirrel-signaling 惡意包（未認證命令執行端點）

| 項 | 值 |
| --- | --- |
| 產品 | squirrel-signaling (PyPI) |
| CWE | CWE-506 |
| 影響版本 | squirrel-signaling = 0.1.1, = 0.1.3 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2026-12-31T18:30:26Z）：PyPI 包 squirrel-signaling = 0.1.1 與 = 0.1.3 為惡意包，靜默設定一個未認證端點，執行送入的命令，屬後門（campaign 2026-12-squirrel-signaling，OpenSSF MAL-2026-22539，Aikido 首報）。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2026-12-31：通告快照核對吻合（type=malware、CWE-506、squirrel-signaling = 0.1.1／= 0.1.3、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-2h3w-8pjc-7fc8](https://github.com/advisories/GHSA-2h3w-8pjc-7fc8) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
