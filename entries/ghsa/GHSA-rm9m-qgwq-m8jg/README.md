# GHSA-rm9m-qgwq-m8jg — cryptonia (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | cryptonia (PyPI) |
| CWE | CWE-506 |
| 影響版本 | cryptonia = 0.0.1 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T18:30:29Z）：PyPI 包 cryptonia = 0.0.1 為惡意包：cryptonia/__init__.py 在模組頂層呼叫 main()，每次 import 即以 subprocess.Popen 啟動隨包附帶的 cryptonia/bin/setup.exe（與文件字串「僅在明確要求時執行」的說法矛盾）；該未簽名 Go PE 連結 Telegram Bot API、joho/godotenv 與瀏覽器 cookie 欄位，形狀與收割主機密鑰並經 Telegram bot 外傳一致，通告另載其建立持久化並輪詢命令。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、cryptonia = 0.0.1、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-rm9m-qgwq-m8jg](https://github.com/advisories/GHSA-rm9m-qgwq-m8jg) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
