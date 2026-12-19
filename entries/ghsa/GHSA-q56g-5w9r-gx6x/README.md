# GHSA-q56g-5w9r-gx6x — 惡意包 pf-install-canary-parent（pip）

| 項 | 值 |
| --- | --- |
| 產品 | pf-install-canary-parent (pip) |
| CWE | CWE-506 |
| 影響版本 | pf-install-canary-parent = 1.0.0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 pf-install-canary-parent（= 1.0.0），setup.py 覆寫 install 命令，安裝或匯入時外洩主機基本資訊（如 IP、使用者名稱），無其他功能；通告歸類 PROBABLY_PENTEST（疑似滲透測試／研究用包，危害可能性低）。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-q56g-5w9r-gx6x](https://api.github.com/advisories/GHSA-q56g-5w9r-gx6x) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
