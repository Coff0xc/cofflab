# GHSA-752f-g3mq-7vrg — 惡意包 vite-plugin-asset-stamp (npm)

| 項 | 值 |
| --- | --- |
| 產品 | vite-plugin-asset-stamp (npm) |
| CWE | CWE-506 |
| 影響版本 | vite-plugin-asset-stamp = 1.0.0, = 1.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T03:31:13Z）：npm 包 vite-plugin-asset-stamp = 1.0.0 與 = 1.0.1 為惡意包，宣稱注入 git-SHA／時間戳 build stamp，實際 lib/cache.js 載入的原生 .node addon 是 dropper，插件工廠呼叫時即從硬編碼 HTTPS 8443 端點下載壓縮檔（OpenSSF MAL-2027-2）。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、vite-plugin-asset-stamp = 1.0.0／= 1.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-752f-g3mq-7vrg](https://github.com/advisories/GHSA-752f-g3mq-7vrg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
