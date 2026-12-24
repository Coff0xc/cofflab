# GHSA-gv39-x2v4-573g — newrelic_nsq_plugin 惡意包（RubyGems）

| 項 | 值 |
| --- | --- |
| 產品 | newrelic_nsq_plugin (rubygems) |
| CWE | CWE-506 |
| 影響版本 | newrelic_nsq_plugin = 9.9.9 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例以 GHSA 通告源入庫，包代碼不收、永不執行。通告（amazon-inspector 來源）載明：gem 的原生擴充建置腳本於 gem install／bundle install 時自動執行，於編譯前收集主機與 CI/CD 識別資訊並外送至寫死的第三方端點。通告無修復版本（first_patched_version 為空）。本倉未執行任何包代碼，僅收 GHSA 通告快照。Repro 2026-12-24：通告快照核對吻合（type=malware、CWE-506、newrelic_nsq_plugin = 9.9.9、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-gv39-x2v4-573g](https://github.com/advisories/GHSA-gv39-x2v4-573g) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
