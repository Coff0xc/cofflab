# GHSA-rj59-9f77-mvg5 — TastyIgniter 媒體管理器路徑穿越 (CWE-23, CVSS 3.1 7.6)

## 目標
驗證通告 PoC：管理員在媒體管理器上傳時把 `path` 由 `/` 改為 `/../../`，檔案是否寫到 `media/uploads/` 之外。修復版為 v4.3.1（提交 c6f99d7）。

## 方法
自寫 mock（`mock/run.py`，沙箱 `--lo` 執行，無真實 TastyIgniter）：漏洞版把使用者 `path` 直接拼進 `media/uploads/`；修復版要求解析後路徑留在 `media/uploads/` 內，否則 400。

## 關鍵輸出（`run/run.log`）
- 漏洞版上傳 `path=/../../`：`status=200`，`{"success": true}`；uploads 外檔案存在，內容讀回 `GHSA-RJ59-TRAVERSAL-MARKER-7f3a`
- 漏洞版良性上傳 `path=/`：`status=200`，檔案在 uploads 內
- 修復版同穿越請求：`status=400 {"error":"invalid path"}`，uploads 外無檔案；良性上傳 `status=200`

## 修復版差分
路徑拼接改為解析後 containment 檢查：解析路徑不在 `media/uploads/` 內即拒絕，其餘行為不變。
