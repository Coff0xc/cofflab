# GHSA-wfxq-5mrh-w462 — 惡意包 raster-decode（npm）

| 項 | 值 |
| --- | --- |
| 產品 | raster-decode (npm) |
| CWE | CWE-506 |
| 影響版本 | raster-decode > 0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 raster-decode（> 0），含金鑰與解碼邏輯，將 raster-svg 加密載荷還原為偽簽章 Windows 安裝程式並觸發執行，部署遠端存取木馬。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-wfxq-5mrh-w462](https://api.github.com/advisories/GHSA-wfxq-5mrh-w462) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
