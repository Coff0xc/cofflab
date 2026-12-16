# GHSA-qjwx-wccq-qmj5 — OpenMage LTS 傳統產品媒體 API 未授權寫入致 RCE

| 項 | 值 |
| --- | --- |
| 產品 | OpenMage LTS |
| CWE | CWE-22、CWE-434 |
| 影響版本 | OpenMage LTS ≤ 20.18.5、20.19.0–20.19.3、21.0.0-beta1–21.0.0-beta6 |
| 修復版本 | 20.19.4 / 20.18.6 / 21.0.0-beta7 |
| CVSS | 3.1 6.6 (GHSA) |

OpenMage LTS 傳統產品媒體 API `update()` 不把寫入路徑限在產品媒體目錄內、也不檢查內容是否為圖片；具媒體 API 權限的呼叫方可經 gallery 檔名把任意內容寫到 PHP 行程可寫的任意位置，拿 webshell。2026-12-04 報導確認單一店家（20.19.1）在野利用：攻擊者先以 SQLi 植入惡意 gallery 資料列，再經 JSON-RPC `update` 呼叫放下 webshell；無更廣泛活動。尚無 CVE 編號。暫無公開 PoC。

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：升級 OpenMage LTS 至 20.19.4、20.18.6 或 21.0.0-beta7 或以上（通告 GHSA-qjwx-wccq-qmj5）。
- **阻斷**：未升級前收回所有 API 角色的 Catalog > Product > Media > Update 權限，並在 WAF 阻斷 SOAP、XML-RPC 與 JSON-RPC 的 catalog_product_attribute_media.update 呼叫。
- **識別**：查 catalog_product_attribute_media.update 呼叫、gallery 檔名指向產品媒體目錄之外、文件根目錄或媒體目錄新增 PHP 檔案與 webshell；同時稽核 gallery 資料列是否遭植入。無公開 IOC。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [GHSA-qjwx-wccq-qmj5](https://github.com/OpenMage/magento-lts/security/advisories/GHSA-qjwx-wccq-qmj5) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
