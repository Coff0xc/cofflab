# GHSA-5vq3-8wpv-45x2 — 惡意包 raster-svg（npm）

| 項 | 值 |
| --- | --- |
| 產品 | raster-svg (npm) |
| CWE | CWE-506 |
| 影響版本 | raster-svg > 0 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意 npm 包 raster-svg（> 0），以 SVG metadata 藏加密 Windows 安裝程式，落地偽簽章 Electron 更新程式與遠端存取木馬，外洩憑證、錢包與 Discord token。無修復版本。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://api.github.com/advisories/GHSA-5vq3-8wpv-45x2](https://api.github.com/advisories/GHSA-5vq3-8wpv-45x2) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
