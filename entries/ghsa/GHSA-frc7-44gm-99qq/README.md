# GHSA-frc7-44gm-99qq — Qdrant 分散式模式內部 gRPC 預設無認證

| 項 | 值 |
| --- | --- |
| 產品 | Qdrant |
| CWE | CWE-306, CWE-770 |
| 影響版本 | Qdrant 1.20.0 之前（僅 cluster 分散式模式） |
| 修復版本 | 升級 Qdrant 至 1.20.0 並設定 api_key（僅升級未配金鑰不算修復） |
| CVSS | 3.1 9.8 (Qdrant GHSA) |

漏洞機制：分散式模式下內部 gRPC API（6335 埠）預設不要求認證，可加入 peer 讀取複製資料並改寫 Raft 狀態（CWE-306，廠商 GHSA 原文）。向量資料庫方向補掃入庫（2026-12-25）：watchlist 無既往裁定；無 CVE 編號；不在 KEV、在野未核得。依自動換源以通告源入庫，PoC 程式碼未收。本倉未執行任何程式碼。 Repro 2026-12-25：通告機制與版本界限靜態核實一致，未執行驗證，故 Partial。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/advisory](sources/advisory) | [https://github.com/qdrant/qdrant/security/advisories/GHSA-frc7-44gm-99qq](https://github.com/qdrant/qdrant/security/advisories/GHSA-frc7-44gm-99qq) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
