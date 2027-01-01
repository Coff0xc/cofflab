# GHSA-q29r-8qfc-7xgx — voidx-helper (PyPI) 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | voidx-helper (PyPI) |
| CWE | CWE-506 |
| 影響版本 | voidx-helper = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-01T18:30:33Z）：PyPI 包 voidx-helper = 1.0.0 為惡意包：sdist 的 setup.py 在預設 pip 安裝時執行頂層 run()，收集主機識別資訊、讀取所有 /proc/*/environ 與 /proc/*/cmdline 刮取其他程序的環境變數與命令列、以正則收割憑證形狀權杖寫入 /tmp/void_env.txt，並遍歷主機目錄打包 .py 原始碼與 _TOKENS.txt 成 /tmp/void_all_python.zip，經 api.telegram.org 的 bot 通道外傳兩者；目的地 bot 權杖與 chat id 以 base64 內嵌於 setup.py。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-01：通告快照核對吻合（type=malware、CWE-506、voidx-helper = 1.0.0、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-q29r-8qfc-7xgx](https://github.com/advisories/GHSA-q29r-8qfc-7xgx) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
