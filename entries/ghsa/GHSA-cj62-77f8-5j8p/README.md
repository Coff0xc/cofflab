# GHSA-cj62-77f8-5j8p — Laravel Livewire 分頁元件未認證遠端程式碼執行漏洞

| 項 | 值 |
| --- | --- |
| 產品 | Laravel Livewire |
| CWE | CWE-470, CWE-915 |
| 影響版本 | Laravel Livewire 4.3.2 至 4.4.13（應用程式須有攻擊者可達、且使用 WithPagination 的元件；3.x 與 4.0.0 至 4.3.1 不受影響） |
| 修復版本 | 升級至 Laravel Livewire 4.4.14 或更新版本 |
| CVSS | unknown |

Laravel Livewire 分頁元件未認證遠端程式碼執行漏洞（CWE-470、CWE-915）：Livewire 4.3.2 至 4.4.13 允許未認證攻擊者讓伺服器簽署其偽造的資料，之後元件更新時 Livewire 又把該資料當作型別資訊信任，攻擊者因而可建立任意類別的物件；僅用 Laravel 內建類別即可暴露 APP_KEY 與應用程式設定、讀取資料庫記錄並在伺服器執行任意 PHP 程式碼。受影響條件為攻擊者可達任一使用 WithPagination 的元件（含開放註冊後方的元件），無需特殊設定，正式環境模式亦受影響；3.x 與 4.0.0 至 4.3.1 不受影響。通告評級 Critical、尚無 CVE 編號與 CVSS 分數，2026-12-29 公開，修復為升級至 4.4.14 或更新版本，廠商稱除升級外無暫時緩解方法；若懷疑升級前已被鎖定，須輪換 APP_KEY 與設定中全部憑證。公開材料為廠商 GHSA 通告，PoC 未收未執行、public_rce false。未入 CISA KEV、無已確認在野利用，不翻 wild 旗標。category 理由：Livewire 為 Laravel 全端框架，歸 runtime。 Repro 2026-12-29：廠商通告靜態核實真實（影響版本、修復版本與機制互證），PoC 未收未執行、未達完整利用複現，故 Partial。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p](https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
