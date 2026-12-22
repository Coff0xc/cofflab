# GHSA-h42g-x9f9-rgvr — Nu HTML Checker 未授權遠端程式碼執行漏洞

| 項 | 值 |
| --- | --- |
| 產品 | Nu HTML Checker (vnu) |
| CWE | CWE-73, CWE-94 |
| 影響版本 | Nu HTML Checker 26.12.22 之前版本（Web 服務部署：servlet、vnu.war、Docker 映像；maven nu.validator:validator 與 npm vnu-jar 皆 <26.12.22）；命令列檢查器本身不受影響 |
| 修復版本 | 升級至 26.12.22（服務僅使用啟動時預載 schema，內建 jing 移除 Schematron 支援，Saxon 不再內建） |
| CVSS | 3.1 9.8 (GHSA-h42g-x9f9-rgvr（倉庫級通告，全域 Advisory API 查為 404）) |

漏洞機制：Nu HTML Checker 以 Web 服務運行時，schema 與 preset 參數接受任意 schema URL（含 data: URL），Schematron schema 編譯為 XSLT 後由內建 Saxon 9.1 執行，反射式 Java 擴充函數可呼叫任意 Java 方法並讀取本機檔案（CWE-73、CWE-94，倉庫級 GHSA 通告原文；無 CVE 編號，全域 Advisory API 查為 404）。在野證據：W3C 官方聲明原文稱 2026-12-19 至 20 日攻擊者經本條漏洞未授權進入其部分內部基礎設施，12-19 已在檢查服務主機執行命令，其後約 32 小時以沿途取得的 SSH 金鑰與系統密碼橫向移動，雜湊形式的帳號密碼等資料按已外洩處理；GHSA 通告本身未提 W3C 事件。在野報告第 438 節。公開 PoC 核實：GitHub 倉庫搜尋 0 個，暫無公開利用 PoC，依在野規則以通告與官方聲明作源入庫；watchlist 無既往裁定。本條為關鍵輪詢 P0 在野補入，PoC 程式碼未收。本倉未執行任何程式碼。

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：升級至 26.12.22（通告原文：服務僅使用啟動時預載的 schema，內建 jing 移除 Schematron 支援，Saxon 不再內建或列為相依）。
- **阻斷**：通告原文：無法立即升級時，不對不可信用戶端開放檢查服務，或於反向代理拒絕 schema／preset 參數非空且不在 presets 檔案內的請求，須涵蓋 POST 主體（multipart/form-data）與查詢字串。
- **識別**：通告原文：檢查存取日誌中不屬於 presets 檔案的 schema／preset 值（POST 主體多半不進存取日誌）；公開實例按可能已失陷處理，輪換檢查器執行帳號可讀的全部憑證，檢查器不應能連通內部服務。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
