# GHSA-wrcv-rr7p-w2rg — alkosw4r 惡意包（PyPI）

| 項 | 值 |
| --- | --- |
| 產品 | alkosw4r (PyPI) |
| CWE | CWE-506 |
| 影響版本 | alkosw4r = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告載明本包偽裝 System ALKO 軟體組態與執行期工具，實際為隱蔽監控與外洩：背景計時輪詢剪貼簿並 POST 至硬編碼 Vercel 主機 itsthemyapiserverrofftoooool.vercel.app，熱鍵觸發擷取螢幕截圖與 Windows UI Automation 文字樹並外送，Windows 上以 --background 隱藏重啟。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-25：通告快照核對吻合（type=malware、CWE-506、alkosw4r = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-wrcv-rr7p-w2rg](https://github.com/advisories/GHSA-wrcv-rr7p-w2rg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
