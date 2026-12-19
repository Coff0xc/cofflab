# GHSA-6g5v-v6mm-qqfv — LiteLLM 請求體檢查繞過讀取 proxy 憑證

| 項 | 值 |
| --- | --- |
| 產品 | LiteLLM |
| CWE | CWE-436 |
| 影響版本 | litellm < 1.108.33; >= 1.109.0, < 1.112.9; >= 1.113.0, < 1.113.7; >= 1.114.0, < 1.114.1 |
| 修復版本 | 1.108.33 / 1.112.9 / 1.113.7 / 1.114.1 |
| CVSS | 3.1 9.9 (GHSA) |

混合大小寫 form Content-Type 使任意 virtual key 繞過請求體檢查，讀取 proxy 憑證（含 master key），再以 admin 功能接管經 gateway 的 coding agent。Vero Security 研究文章演示完整鏈。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/vero-litellm](sources/vero-litellm) | [https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent](https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent) | unknown | rce-local |

字段以 [meta.yaml](meta.yaml) 為準。
