# GHSA-ppcf-545x-q33p — Adminer 登入頁未驗證遠端代碼執行漏洞（PDO PostgreSQL 資料庫名 NUL 字元）

| 項 | 值 |
| --- | --- |
| 產品 | Adminer |
| CWE | CWE-88、CWE-158 |
| 影響版本 | Adminer 6.3.3 及更早版本（GHSA 受影響範圍 `<= 6.3.3`，套件 vrana/adminer）；實際利用另需裝有 pdo_pgsql 擴充、Web 伺服器可對外連線至攻擊者主機、暫存目錄非 noexec 掛載、OpenSSL 3.x 支援 engine 四項條件（通告 Details 註明）；官方 Docker 映像 latest／6／standalone／fastcgi 標籤截至 2026-12-25 仍為 6.3.2 未修（Corgea 原文核實） |
| 修復版本 | 6.3.4（GHSA patched_versions 6.3.4；GitHub release v6.3.4 於 2026-12-25T10:15:22Z 發布；修復 commit 70adce6813806c20c6e2b73f64e0745c8e27cc9a「PostgreSQL PDO: Disallow NUL in the database name (GHSA-ppcf-545x-q33p)」，於共用 PDO 程式碼拒絕 NUL、涵蓋全部 PDO 驅動） |
| CVSS | 3.1 9.8 (GHSA 評分) |

機制為登入檢查前即以訪客指定參數連線資料庫，PDO PostgreSQL 驅動未拒絕資料庫名中的 NUL 字元，連線字串遭截斷後使用者名稱被誤讀為 libpq 選項，未驗證訪客得以 Web 伺服器使用者身分執行代碼，不寫利用步驟；入庫依據 CVSS 9.8 且公開 PoC 在通告內（通告含 Proof of concept 節，僅核實其存在、未複製未執行）；無在野報告（通告與 Corgea 原文均未提在野利用）；暫無 CVE 編號、以 GHSA 編號入庫 entries/ghsa/；倉搜 total_count GHSA 編號為 0、Adminer+CVE 為 9；watchlist 無拒收裁定；本地與遠端均無此條目；以通告源入庫、PoC 代碼未收、public_rce false；未執行任何程式碼

## 緩解與識別

- **補丁**：升級至 Adminer 6.3.4 或之後（替換部署的 PHP 檔並清查改名保留的舊副本；官方 Docker 映像標籤截至 2026-12-25 仍為 6.3.2、拉取 latest 不算修復，須確認容器內版本為 6.3.4 或以 6.3.4 檔案覆蓋）
- **阻斷**：通告註明（未實測）：於 Adminer 前加 HTTP 驗證，或拒絕查詢字串含 `%00` 的請求；保守處境為暫時下線或以 VPN／IP 白名單限制登入頁存取（login-ip 外掛經通告實測不能阻止）
- **識別**：檢查 Web 伺服器存取日誌中 db 參數含 `%00` 且 username 含 sslkey 的請求（通告註明之攻擊特徵）；清查部署版本是否為 6.3.3 及更早且裝有 pdo_pgsql

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/vrana-adminer-ghsa-ppcf-545x-q33p](sources/vrana-adminer-ghsa-ppcf-545x-q33p) | [https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
