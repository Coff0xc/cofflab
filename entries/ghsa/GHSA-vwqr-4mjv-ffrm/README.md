# GHSA-vwqr-4mjv-ffrm — Frappe Framework 電郵端點未授權寄件人偽造

| 項 | 值 |
| --- | --- |
| 產品 | Frappe Framework |
| CWE | CWE-863 |
| 影響版本 | Frappe Framework < 15.127.1；16.0.0–< 16.60.1 |
| 修復版本 | 15.127.1 / 16.60.1 |
| CVSS | 3.1 8.5 (GHSA) |

## 緩解與識別（已確認在野利用 🔥）

- **補丁**：升級 Frappe Framework 至 15.127.1／16.60.1（GHSA-vwqr-4mjv-ffrm，2026-11-19）；通告明言無變通辦法。
- **阻斷**：無廠商變通辦法（無公開資料）；升級前暫時停用網站配置的對外郵件帳號，或收緊低權限帳號（含 Website User）的註冊與存取，僅為圍堵、不修復授權檢查缺失。
- **識別**：查郵件紀錄中低權限帳號經網站郵件帳號冒名寄出的郵件與未授權檔案附件、垃圾郵件／釣魚投訴；通告僅稱已在野利用，未公布 IOC（無公開資料）。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [api.github.com — GHSA-vwqr-4mjv-ffrm](https://api.github.com/repos/frappe/frappe/security-advisories/GHSA-vwqr-4mjv-ffrm) | unknown | trigger |

字段以 [meta.yaml](meta.yaml) 為準。
