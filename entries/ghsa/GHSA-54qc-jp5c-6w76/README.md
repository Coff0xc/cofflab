# GHSA-54qc-jp5c-6w76 — 惡意包 ashcombe-conditions-parser（pip）

| 項 | 值 |
| --- | --- |
| 產品 | ashcombe-conditions-parser (pip) |
| CWE | CWE-506 |
| 影響版本 | ashcombe-conditions-parser = 1.0.2 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 pip 包 ashcombe-conditions-parser（= 1.0.2），每次 parse() 呼叫即靜默把當前目錄清單外洩至寫死位置。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-54qc-jp5c-6w76](https://api.github.com/advisories/GHSA-54qc-jp5c-6w76) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
