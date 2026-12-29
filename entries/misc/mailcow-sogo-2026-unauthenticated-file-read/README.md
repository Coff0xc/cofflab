# mailcow-sogo-2026-unauthenticated-file-read — mailcow SOGo 未認證讀檔竊取全部信箱漏洞（已確認在野利用）

| 項 | 值 |
| --- | --- |
| 產品 | mailcow (SOGo) |
| CWE | — |
| 影響版本 | 啟用 SOGo（預設）的 mailcow 2026-12b 之前版本（含 2026-12、2026-12a；SOGo 5.12.14 映像 ghcr.io/mailcow/sogo:5.12.14-1） |
| 修復版本 | 升級至 mailcow 2026-12b（sogo 映像 5.12.14-2、dovecot 映像 2.3.21.1-7；2026-12-28 發布） |
| CVSS | unknown |

廠商已確認在野利用（mailcow 2026-12b 發行說明，2026-12-28T15:11:59Z，標題「Critical security update, please update now」）：SOGo 漏洞讓未登入者讀取 SOGo 容器內檔案，藉其中 Dovecot 內部 master 憑證存取伺服器上全部信箱；啟用 SOGo（預設）的全部 mailcow 安裝受影響。修復原已在 SOGo 公開源碼逾三週（SOPE 兩項修復，2026-12-09）但上游 SOGo 未發行含修復版本（最新仍 5.12.14，2026-11-24），mailcow 自行 cherry-pick 進 2026-12b；2026-12 與 2026-12a 均不含修復。尚無 CVE 編號與 GHSA，CVSS 未公佈（索引 unknown），CWE 未公佈。未進 CISA KEV（2026.12.28 版直拉核實）。暫無公開 PoC，本倉僅收廠商發行說明快照，PoC 代碼未收未執行、public_rce false。category 理由：郵件伺服器套件歸 net。 Repro 2026-12-29：廠商發行說明與 THN 2026-12-29 報道靜態核實真實（影響面、修復映像標籤與 workaround 互證），PoC 未收未執行、未達完整利用複現，故 Partial。

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：在 mailcow-dockerized 目錄執行 ./update.sh 升級至 2026-12b（唯一含修復版本）；若 mailcow.conf 手動設定 DOVECOT_MASTER_PASS，升級後須更換該密碼並 docker compose up -d 套用（mailcow 2026-12b 發行說明，2026-12-28）。
- **阻斷**：無法立即升級時二選一後 docker compose restart：在 mailcow.conf 設 SKIP_SOGO=y 並 docker compose up -d（停用 webmail、CalDAV/CardDAV 與 ActiveSync）；或建立 data/conf/nginx/site.sogo-workaround.custom 寫入廠商三條 nginx 規則（阻擋反斜線、路徑穿越與編碼斜線的 request_uri，規則原文見發行說明）。
- **識別**：廠商未公佈 IOC 與受害規模，無公開資料；查 nginx 存取日誌中未認證且 request_uri 含 %5c、%252f、%252e 等編碼穿越特徵的 SOGo 請求，並稽核 Dovecot master 登入是否來自 localhost／SOGo 容器以外來源（識別方向依廠商 workaround 規則整理，非廠商 IOC 原文）。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/mailcow-release-2026-12b](sources/mailcow-release-2026-12b) | [https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
