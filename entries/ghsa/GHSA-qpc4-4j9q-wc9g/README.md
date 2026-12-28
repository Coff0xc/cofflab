# GHSA-qpc4-4j9q-wc9g — Cacti 未認證建立管理員帳號漏洞

| 項 | 值 |
| --- | --- |
| 產品 | Cacti |
| CWE | CWE-20, CWE-288, CWE-424 |
| 影響版本 | Cacti 1.2.0 至 1.2.31 與 develop 分支（GHSA 通告原文）；須部署於 nginx 加 PHP-FPM 且 nginx 未檢查 PHP 檔案是否存在。 |
| 修復版本 | 無公開修復版（GHSA 通告 patched_versions 為空）；緩解為 nginx PHP location 加檔案存在檢查，或 PHP-FPM 設 cgi.fix_pathinfo=0。 |
| CVSS | 3.1 9.8 (GHSA) |

Cacti 1.2.0 至 1.2.31 與 develop 分支在 nginx 加 PHP-FPM 且 nginx 未檢查 PHP 檔案是否存在時，未登入的遠端攻擊者可開啟任意頁面並建立永久管理員帳號（GHSA-qpc4-4j9q-wc9g 通告原文，2026-12-27 公開，報告者 musicurgy）。通告稱機制在登入檢查以頁面名稱判斷、名稱取自 SCRIPT_NAME，經替代路徑可使實際執行的管理頁面被誤判為免登入頁面；打包預設伺服器、nginx 官方 PHP 範例與依 Cacti nginx 指南架設的伺服器均可能符合條件。通告評 CVSS 3.1 9.8（CWE-288），並註明若將 nginx 條件計為 AC:H 則為 8.1，兩種口徑並列保留、索引以通告正式分數 9.8 為準。通告內含公開 PoC 與容器化複現腳本說明，報告者稱已在私有實驗室對 Cacti 1.2.31 執行複現與對照；PoC 程式碼未收未執行。無 CVE 編號（通告請求發布時申請 CVE）、無公開修復版（patched_versions 為空）、未入 CISA KEV、無已確認在野利用，不翻 wild。緩解見通告：每個能服務 Cacti 的 nginx server block（含預設站）PHP location 加檔案存在檢查，或 PHP-FPM 設 cgi.fix_pathinfo=0，並清查異常管理員帳號。category 理由：Cacti 為 Web 監控介面，歸 web。CVE 編號公布後須轉併防重複。 Repro 2026-12-28：通告／公開材料靜態核實真實（影響版本、機制、條件與無修復版互證，公開 PoC 靜態核實存在於通告），PoC 未收未執行、未達完整利用複現，故 Partial。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/cacti-ghsa-qpc4-4j9q-wc9g](sources/cacti-ghsa-qpc4-4j9q-wc9g) | [https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g](https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
