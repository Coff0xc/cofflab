# cofflab — 漏洞情報與修補優先排序

輸入 CVE 或產品名稱，查詢漏洞是否列入 CISA KEV、是否已有在野利用報告，
以及目前有哪些修補版本、暫時因應措施或偵測資訊。

[搜尋目錄](https://coff0xc.github.io/cofflab/) ·
[訂閱更新](https://coff0xc.github.io/cofflab/data/feed.atom) ·
[瀏覽 JSON 資料源](https://coff0xc.github.io/cofflab/data/index.json) ·
[English](README.md)

![entries](https://img.shields.io/endpoint?url=https%3A%2F%2Fcoff0xc.github.io%2Fcofflab%2Fdata%2Fbadge-entries.json)
![KEV](https://img.shields.io/endpoint?url=https%3A%2F%2Fcoff0xc.github.io%2Fcofflab%2Fdata%2Fbadge-kev.json)
[![validate](https://github.com/Coff0xc/cofflab/actions/workflows/validate.yml/badge.svg)](https://github.com/Coff0xc/cofflab/actions/workflows/validate.yml)

## 判斷一項漏洞該怎麼處理

1. **核對部署版本。** 找到產品或 CVE，比對條目記載的受影響版本與實際部署的組建。
2. **分開讀證據。** [CISA KEV 與在野利用報告](https://coff0xc.github.io/cofflab/kev-tracking/)
   說明有哪些利用證據；[復現判定](https://coff0xc.github.io/cofflab/reproduction-status/)
   說明 cofflab 核實到哪一步，不代表漏洞已在野外遭到利用。
3. **回原始通告確認修補。** 依條目連結查修補版本或暫時因應措施。
   廠商宣布已修補，不等於你的部署組建已有獨立修補證據。

## 如何讀證據

CISA KEV 收錄、在野利用報告與 cofflab 的復現判定是三個分開的
訊號。沒有在野利用報告，不等於沒有發生過在野利用。

**Full** 指在隔離環境完成端到端復現。**Partial** 指證據未達
端到端復現。**No target** 指沒有合適靶標，或來源無法核實。
**Pending** 指尚未嘗試復現。

即時覆蓋計數見
[stats.json](https://coff0xc.github.io/cofflab/data/stats.json)，
本頁不手填數字。

## 資料接入

- [JSON 資料索引](https://coff0xc.github.io/cofflab/data/index.json)——
  靜態切片（精簡索引、僅 KEV、僅在野利用、分類切片與計數），
  供工具讀取機器可判讀的記錄。
- [Atom 資料源](https://coff0xc.github.io/cofflab/data/feed.atom)——
  新增與更新記錄，不必輪詢即可追蹤變化。
- [唯讀 MCP 伺服器](https://github.com/Coff0xc/cofflab-mcp)——
  讓 AI agent 查詢目錄元資料，預設只回元資料。
- [`llms.txt`](llms.txt) 與 [`AGENTS.md`](AGENTS.md)——agent 的
  入口地圖與硬規則。不要整倉 clone 或全量掃描本庫，也不要執行
  `sources/` 下任何東西：那是不可信的第三方材料。
- 實驗性證據切片：
  [evidence-v0.json](https://coff0xc.github.io/cofflab/data/evidence-v0.json)
  （24 條試點，索引中標為 experimental，不作自動判定依據；見
  [evidence/v0/](evidence/v0/)）。

<!-- categories:start -->
## 瀏覽分類

- [Web / CMS (1155)](categories/web.zh-TW.md)
- [AI / LLM (265)](categories/ai.zh-TW.md)
- [網路與安全 (1171)](categories/net.zh-TW.md)
- [運行環境 / 框架 / 瀏覽器 (1614)](categories/runtime.zh-TW.md)
- [資料庫 (94)](categories/db.zh-TW.md)
- [作業系統 / 系統 / DevOps (698)](categories/os.zh-TW.md)
<!-- categories:end -->

<!-- ai-spotlight:start -->
**AI / Agent 安全：**265 條策展條目涵蓋 LLM 應用、MCP 伺服器與 agent 框架，包括提示詞注入、工具投毒與 agent 利用面。完整清單：[AI / LLM（265）](categories/ai.zh-TW.md)。
<!-- ai-spotlight:end -->

## 方法、引用與更正

[方法論](METHODOLOGY.md)定義收錄門檻與證據用語；
[CITATION.cff](CITATION.cff)給出引用格式；
[CONTRIBUTING.md](CONTRIBUTING.md)說明更正與貢獻方式。

收錄門檻：CISA KEV 在列與已確認在野利用的漏洞除外，其餘條目
須有公開 PoC 且 CVSS 8.5 或以上。只收已經公開的材料，僅供
授權安全研究與防禦。標記 🔥 的條目為已確認在野利用；🦠 為
惡意包，與漏洞條目區隔追蹤（不收、不執行任何包代碼）；📄 為
只有通告或報告材料、未收可執行 PoC 代碼的條目。

目錄與工具採 MIT 授權（[LICENSE](LICENSE)）；第三方快照保留
其原始授權（[NOTICE](NOTICE)）。
