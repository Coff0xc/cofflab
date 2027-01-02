# GHSA-67w6-45mj-c8f6 — dagster-databricks 惡意包

| 項 | 值 |
| --- | --- |
| 產品 | dagster-databricks (PyPI) |
| CWE | CWE-506 |
| 影響版本 | dagster-databricks = 0.29.36 |
| 修復版本 | 無修復版 |
| CVSS | unknown |

惡意包條目，無 CVE 編號、無 CVSS 分數，依惡意包先例入庫，PoC 程式碼不收。GHSA 通告（type=malware、published 2027-01-02T15:30:27Z、severity critical）：PyPI 包 dagster-databricks = 0.29.36，wheel 內含非上游的 _dagster_runtime.pth 與 _dagster_runtime.py，安裝後每次 Python 解譯器啟動即自動執行，與是否 import 該包無關；背景程序讀取整個環境變數與安裝者密鑰檔案（~/.aws/credentials、~/.ssh/id_*、~/.netrc、~/.git-credentials、~/.pypirc、~/.npmrc、gcloud／kube／docker 設定、shell 歷史、.env、Kubernetes service-account token），並探測雲端 instance-metadata（169.254.169.254／169.254.170.2）竊取 AWS IMDSv2／ECS、GCP、Azure 短效憑證與 GitHub Actions OIDC token，壓縮編碼後外發至寫死的 ntfy.sh/i709977-dg-rt-7f3a2c9e 主題。已安裝該版本的環境應按憑證已外洩處置、輪換密鑰。通告無修復版本。本倉未執行任何包代碼，僅收 GHSA 通告快照。 Repro 2027-01-02：通告快照核對吻合（type=malware、CWE-506、= 0.29.36、無修復版），判 Partial；惡意包未執行。

## 來源

| 目錄 | 上游 | 許可證 | 成色 |
| --- | --- | --- | --- |
| [sources/ghsa-advisory](sources/ghsa-advisory) | [https://github.com/advisories/GHSA-67w6-45mj-c8f6](https://github.com/advisories/GHSA-67w6-45mj-c8f6) | unknown | exploit-unverified |

字段以 [meta.yaml](meta.yaml) 為準。
