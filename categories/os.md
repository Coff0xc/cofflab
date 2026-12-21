# OS / System / DevOps (221)

[Back to the full catalog](../README.md) · [All categories](README.md)

### OS / System / DevOps (221)

| ID | Product | Score | Affected | Fixed |
| --- | --- | --- | --- | --- |
| [CVE-2026-74127](../entries/2026/070000/CVE-2026-74127) | AMD Platform Security Processor (PSP) boot ROM | 4.0 9.4 (AMD) | AMD Zen 1 / Zen+ processors (PSP boot ROM) | No fix planned (AMD: boot ROM immutable) |
| [CVE-2024-10441](../entries/2024/010000/CVE-2024-10441) 🔥 | Synology DSM/BSM synoplugind | 3.1 9.8 (Synology) | DSM 6.2.4–7.2.2 and BSM/DSMUC branches before the 2024-11 smallfix | DSM 7.2.2-72806-1 / 7.2.1-69057-6 / 7.2-64570-4 / 7.1.1-42962-7 / 6.2.4-25556-8; BeeStation OS 1.1-65374; DSMUC 3.1.4-23079 |
| [CVE-2026-124194](../entries/2026/120000/CVE-2026-124194) 🔥 | Microsoft Outlook | 3.1 6.5 (Microsoft) | Microsoft 365 Apps 版經典 Outlook、Office LTSC 2021/2024（2026-11-10 前構建） | 2026 年 11 月 10 日 Patch Tuesday Office 更新 |
| [CVE-2026-115731](../entries/2026/110000/CVE-2026-115731) 📄 | Puppet / OpenVox Server | 4.0 9.4 (Perforce); 3.1 9.9 (NVD) | Puppet Enterprise 2023.8.0–<2023.8.13、2025.0.0–<2025.12.1、2026.0.0–<2026.0.1；OpenVox Server ≤ 9.1.0 / ≤ 8.17.0；OpenVox Agent ≤ 9.2.0 / ≤ 8.31.1 | Puppet Enterprise 2023.8.13 / 2025.12.1 / 2026.0.1；OpenVox Server 9.2.0 / 8.18.0；OpenVox Agent 9.3.0 / 8.32.0；Puppet Core 9.1.3 / 8.22.2 |
| [CVE-2026-98432](../entries/2026/090000/CVE-2026-98432) | Linux kernel TCP | 3.1 9.8 (Linux kernel) | Linux kernel since 4.4 (IPv4 TCP) | 6.6.159 and later stable releases (two kfree_rcu() calls) |
| [CVE-2026-76954](../entries/2026/070000/CVE-2026-76954) | Synology DSM Auth API | 3.1 9.8 (Synology) | DSM <= 7.2.1-69057-12, 7.2.2-72806, 7.3.2-86009, 7.4.1-90080 | 7.2.1-69057-13, 7.2.2-72806-10, 7.3.2-86009-5, 7.4.1-90080-1 (Synology-SA-26:19) |
| [CVE-2026-124552](../entries/2026/120000/CVE-2026-124552) | Webmin Shorewall modules | 4.0 4.8 (VulnCheck); 3.1 4.8 (VulnCheck) | Webmin through 2.670 | Post-2.670 (upstream commit 01b988dbf, webmin/webmin#2908) |
| [CVE-2026-104623](../entries/2026/100000/CVE-2026-104623) | SUSE Rancher Manager | 3.1 6.3 (SUSE) | Rancher Manager 2.11.0-2.11.18, 2.12.0-2.12.14, 2.13.0-2.13.10, 2.14.0-2.14.6, 2.15.0-2.15.2 (and older) | 2.11.19 / 2.12.15 / 2.13.11 / 2.14.7 / 2.15.3 |
| [CVE-2026-105437](../entries/2026/100000/CVE-2026-105437) | Git three-way merge | 3.1 7.5 (GitLab) | Git <= 2.56.0 (and the 2.50-2.55 series) | Git 2.56.1, and 2.50.2 / 2.51.3 / 2.52.1 / 2.53.1 / 2.54.1 / 2.55.1 |
| [CVE-2026-53362](../entries/2026/050000/CVE-2026-53362) | Linux kernel IPv6 fragmentation | 3.1 7.8 (Linux kernel) | Linux kernel 6.12.x (CentOS Stream 10 / RHEL 10, e.g. 6.12.0-242.el10); __ip6_append_data() paged-allocation path | upstream commit 38becddc (fix in stable trees) |
| [CVE-2026-97229](../entries/2026/090000/CVE-2026-97229) | GitLab CE/EE | 3.1 10.0 (GitLab) | GitLab CE/EE 19.2 before 19.2.8, 19.3 before 19.3.5, 19.4 before 19.4.2 | 19.2.8, 19.3.5, 19.4.2 |
| [CVE-2026-110264](../entries/2026/110000/CVE-2026-110264) | GitLab CE/EE | 3.1 10.0 (GitLab) | GitLab CE/EE 7.0 before 18.11.13, 19.0 before 19.0.10, 19.1 before 19.1.9, 19.2 before 19.2.9, 19.3 before 19.3.6, 19.4 before 19.4.3 | 18.11.13, 19.0.10, 19.1.9, 19.2.9, 19.3.6, 19.4.3, 19.5.1 |
| [CVE-2026-112611](../entries/2026/110000/CVE-2026-112611) | Apple CoreGraphics PDF | 3.1 6.1 (NVD) | iOS before 27.2 / 26.7.2, iPadOS before 27.2 / 26.7.2, macOS before 15.8.2 / 26.7.2 | iOS 27.2 / 26.7.2, macOS Sequoia 15.8.2 / Tahoe 26.7.2 |
| [CVE-2026-99288](../entries/2026/090000/CVE-2026-99288) | Linux kernel TCP | 3.1 5.9 (NVD) | Linux kernel with vulnerable TCP ehash lookup (before upstream commit 4e2b3ef19e0e) | Upstream commit 4e2b3ef19e0e (inet: reject unhashed sockets during established lookups) |
| [CVE-2026-129987](../entries/2026/120000/CVE-2026-129987) | Dokploy | 3.1 9.9 (GHSA) | Dokploy < 0.31.1 (v0.29.0-v0.31.0 per upstream version archaeology) | 0.31.1 |
| [CVE-2026-43499](../entries/2026/040000/CVE-2026-43499) | Linux kernel rtmutex | 3.1 7.8 (Linux kernel) | Linux kernel rtmutex path (PoC targets 4.14.186+ on realme RMX3031/MT6893) |  |
| [CVE-2026-112477](../entries/2026/110000/CVE-2026-112477) | Apple iOS IOSurface | 3.1 7.0 (NVD) | iOS 26.x (tested on iOS 26.4, arm64e) | iOS 26.7.2 / iPadOS 26.7.2 |
| [CVE-2026-130587](../entries/2026/130000/CVE-2026-130587) | OpenFunction | 3.1 9.9 (GHSA) | OpenFunction through 1.2.0 | no vendor fix (upstream issue #532 OPEN) |
| [CVE-2026-126978](../entries/2026/120000/CVE-2026-126978) | Philips Hue Bridge | 3.0 8.8 (GHSA) | Philips Hue Bridge gen 2 and gen 3 (all firmware prior to patch) | no fixed version published |
| [CVE-2026-126979](../entries/2026/120000/CVE-2026-126979) | Philips Hue Bridge | 3.0 8.8 (GHSA) | Philips Hue Bridge gen 2 and gen 3 (all firmware prior to patch) | no fixed version published |
| [CVE-2026-130335](../entries/2026/130000/CVE-2026-130335) | Info-ZIP Zip | 3.1 2.9 (MITRE) | Info-ZIP Zip 3.0, 3.1 beta–3.1c | Debian zip/3.0-16 (quote_arg fix) |
| [CVE-2026-121529](../entries/2026/120000/CVE-2026-121529) | FortiClient | 3.1 9.6 (GHSA); 3.1 9.1 (Fortinet) | FortiClient Windows / Windows PAM 7.4.0–7.4.7, 7.2.0–7.2.14; FortiClient Mac 7.4.0–7.4.7 | 7.4.8 / 7.2.15 |
| [CVE-2026-99273](../entries/2026/090000/CVE-2026-99273) | Linux kernel (ksmbd) | unknown | Linux < 7.3.2 with CONFIG_SMB_SERVER | mainline a025c4991a7d8; stable 6.12.117 / 6.18.61 / 7.3.2 |
| [CVE-2026-13043](../entries/2026/010000/CVE-2026-13043) | WatchGuard Endpoint Security | 4.0 9.3 (WatchGuard) | WatchGuard Endpoint Security < 8.00.26.0012 (Windows) | 8.00.26.0012 |
| [CVE-2026-133274](../entries/2026/130000/CVE-2026-133274) | THC-Hydra | 4.0 7.1 (VulnCheck); 3.1 6.5 (VulnCheck) | THC-Hydra through 9.7 | commit 6ab9ad8 (post-9.7, no release tagged) |
| [CVE-2026-133305](../entries/2026/130000/CVE-2026-133305) | sqlmap | 4.0 2.3 (VulnCheck); 3.1 4.3 (VulnCheck) | sqlmap before 1.10.11.89 | 1.10.11.89 |
| [CVE-2026-133189](../entries/2026/130000/CVE-2026-133189) | Cinder | 3.1 9.6 (Red Hat) | OpenStack Cinder with SSH-based storage drivers | Upstream patch proposed, no fixed release published (2026-11-19) |
| [CVE-2026-130778](../entries/2026/130000/CVE-2026-130778) | Incus | 4.0 10.0 (VulnCheck); 3.1 10.0 (VulnCheck) | Incus <7.6.0 | 7.6.0 / 6.0.9 LTS |
| [CVE-2026-130786](../entries/2026/130000/CVE-2026-130786) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 / 6.0.9 LTS |
| [CVE-2026-132891](../entries/2026/130000/CVE-2026-132891) | JetBrains TeamCity | 3.1 9.8 (JetBrains) | TeamCity 2026.1 <2026.1.4, 2025.11 <2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-123890](../entries/2026/120000/CVE-2026-123890) 🔥 | VMware vCenter | 3.1 9.8 (VMware) | vCenter 9.1.x / 9.0.x / 8.0 / 5.x | 9.1.1.0200 / 9.0.2.0200 / 8.0 U3m / 5.2.5 |
| [CVE-2026-132234](../entries/2026/130000/CVE-2026-132234) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-132232](../entries/2026/130000/CVE-2026-132232) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-132231](../entries/2026/130000/CVE-2026-132231) | TeamCity | 3.1 9.9 (JetBrains) | TeamCity 2026.1 <2026.1.3 / <2025.11.7 | 2026.1.3 / 2025.11.7 |
| [CVE-2026-130784](../entries/2026/130000/CVE-2026-130784) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130780](../entries/2026/130000/CVE-2026-130780) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-129991](../entries/2026/120000/CVE-2026-129991) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-129986](../entries/2026/120000/CVE-2026-129986) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-129989](../entries/2026/120000/CVE-2026-129989) | Dokploy | 3.1 9.9 (GHSA) | Dokploy <0.31.1 | 0.31.1 |
| [CVE-2026-130771](../entries/2026/130000/CVE-2026-130771) | Incus | 4.0 8.5 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130773](../entries/2026/130000/CVE-2026-130773) | Incus | 4.0 9.4 (VulnCheck); 3.1 9.9 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-126752](../entries/2026/120000/CVE-2026-126752) | Dagu | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Dagu 1.23.0 to <2.0.0 | 2.0.0 |
| [CVE-2026-73969](../entries/2026/070000/CVE-2026-73969) | AnsibleForms | 3.1 9.8 (GHSA) | AnsibleForms <6.2.1 | 6.2.1 |
| [CVE-2026-130779](../entries/2026/130000/CVE-2026-130779) | Incus | 4.0 8.5 (VulnCheck); 3.1 9.6 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-130783](../entries/2026/130000/CVE-2026-130783) | Incus | 4.0 9.3 (VulnCheck); 3.1 9.6 (VulnCheck) | Incus <7.6.0 | 7.6.0 |
| [CVE-2026-126088](../entries/2026/120000/CVE-2026-126088) | OpenPLC Runtime | 4.0 9.2 (CISA); 3.1 8.1 (CISA) | OpenPLC Runtime <=4.2.4 | 4.3.0 |
| [CVE-2026-111760](../entries/2026/110000/CVE-2026-111760) | Git | 3.1 8.0 (GHSA) | Git 2.50.2、2.51.3、2.52.1、2.53.1、2.54.1、2.55.1、2.56.1 之前版本 | 2.50.2、2.51.3、2.52.1、2.53.1、2.54.1、2.55.1、2.56.1 |
| [CVE-2026-97631](../entries/2026/090000/CVE-2026-97631) | EDK II | 4.0 9.5 (TianoCore); 3.1 8.8 (Red Hat) | TianoCore EDK II NetworkPkg UefiPxeBcDxe（edk2-stable202608 及更早） | 上游主線 PR #13200/#13302（2026-10-15 合併）；Red Hat RHSA-2026:96240 |
| [CVE-2026-77873](../entries/2026/070000/CVE-2026-77873) | Lenovo System Update | 4.0 7.0 (Lenovo); 3.1 7.3 (Lenovo) | Lenovo System Update for Windows, tested on 5.08.04.85 | Lenovo System Update 修復版本（LEN-232748） |
| [CVE-2026-77882](../entries/2026/070000/CVE-2026-77882) | Lenovo System Update | 4.0 8.5 (Lenovo); 3.1 7.8 (Lenovo) | Lenovo System Update for Windows, tested on 5.08.04.85 | Lenovo System Update 修復版本（LEN-232748） |
| [CVE-2026-99320](../entries/2026/090000/CVE-2026-99320) | Linux kernel (IPv6 raw sockets) | 3.1 7.0 (Linux kernel) | Linux kernel with VRF IPv6 output (exploit tuned to kernel 6.1.0-staleroute config) | 上游修復提交 66dfb2cacda7 |
| [CVE-2026-99491](../entries/2026/090000/CVE-2026-99491) | Linux kernel (wacom HID driver) | unknown | Linux kernel with wacom HID driver (Android 5.15.178, Redmi K70 vermeer) | 上游修復提交 ef32877368a7（6.12 backport 1178927ffa54） |
| [CVE-2026-41709](../entries/2026/040000/CVE-2026-41709) 📄 | VMware ESX | 3.1 2.7 (Broadcom) | VMware ESX 9.1.x.x / 9.0.x.x / 8.0; VMware Cloud Foundation 9.1.x.x / 9.0.x.x / 5.x; VMware Telco Cloud Platform 5.0.x / 5.1.x | ESXi-9.1.0.0-25370933 / ESXi-9.0.2.0100-25595025 / ESXi80U3j-25429389; VCF 5.x 5.2.4; TCP KB449886 (VMSA-2026-0006) |
| [CVE-2026-46300](../entries/2026/040000/CVE-2026-46300) 📄 | Linux kernel (net: skbuff) | 3.1 7.8 (NVD) | Linux kernel：skb_try_coalesce() 合併含共享 frag 的 skb 時丟失 SKBFL_SHARED_FRAG 標記的版本（修復前） | 上游修復提交 2f2b16022a2e（net: skbuff: preserve shared-frag marker during coalescing，stable 各分支另有 backport，見 NVD 補丁鏈接） |
| [CVE-2026-59309](../entries/2026/050000/CVE-2026-59309) | VMware vCenter Server | 3.1 9.8 (VMware) | vCenter 8.0 prior to 8.0 U3k；9.0.x prior to 9.0.2.0100；9.1.x prior to 9.1.0.0200；6.x/7.x 亦受影響且無補丁 | 8.0 U3k；9.0.2.0100；9.1.0.0200 |
| [CVE-2026-88235](../entries/2026/080000/CVE-2026-88235) | Windows TrustedInstaller (CBS) | 3.1 7.8 (Microsoft) | Windows (TrustedInstaller.exe / CBS Session COM) |  |
| [CVE-2026-98260](../entries/2026/090000/CVE-2026-98260) | Linux kernel (posix-cpu-timers) | 3.1 7.8 (NVD) | Linux kernel 6.12.38 / 6.12.58 (Android 16, Honor MagicPad3 Pro) |  |
| [CVE-2026-123903](../entries/2026/120000/CVE-2026-123903) | VMware vCenter | 3.1 9.8 (Broadcom) | VMware vCenter 9.1.x, 9.0.x, 8.0, 7.0, 5.x（VMware Directory Service，vmdir） | 9.1.2 / 9.0.2.0300 / 8.0 U3m / 5.2.5；7.0 需聯繫 Broadcom 支援 |
| [CVE-2026-31431](../entries/2026/030000/CVE-2026-31431) 📄 | Linux kernel | 3.1 7.8 (Linux) | Linux kernel built since 2017, before fix commit a664bf3d603d | mainline commit a664bf3d603d |
| [CVE-2026-43284](../entries/2026/040000/CVE-2026-43284) 📄 | Linux kernel | 3.1 8.8 (Linux) | Linux kernel 4.11 – 7.0.5 (stable branches fixed at 5.10.255, 5.15.205, 6.1.171, 6.6.138, 6.12.87, 6.18.28, 7.0.5) | 5.10.255, 5.15.205, 6.1.171, 6.6.138, 6.12.87, 6.18.28, 7.0.5 (per stable branch) |
| [CVE-2026-59310](../entries/2026/050000/CVE-2026-59310) 📄 | VMware vCenter Server | 3.1 9.8 (Broadcom) | VMware vCenter Server 7.0, 8.0, 9.0.x, 9.1.x (VMware Cloud Foundation, vSphere Foundation, Telco Cloud Platform, Telco Cloud Infrastructure) | 9.1.0.0300; 9.0.2.0100; 8.0 U3k; 8.0 U2f (7.0: contact Broadcom Support under extended support) |
| [CVE-2026-104007](../entries/2026/100000/CVE-2026-104007) 📄 | LibreOffice | 4.0 8.5 (The Document Foundation) | LibreOffice 26.2.x（26.2.7 之前）、26.8.x（26.8.2 之前）；需安裝並啟用 Java 執行環境 | 26.2.7 / 26.8.2 |
| [CVE-2026-104692](../entries/2026/100000/CVE-2026-104692) 📄 | LibreOffice | 4.0 8.5 (The Document Foundation) | LibreOffice 26.2.x（26.2.7 之前）、26.8.x（26.8.2 之前）；需安裝並啟用 Java 執行環境 | 26.2.7 / 26.8.2 |
| [CVE-2026-96951](../entries/2026/090000/CVE-2026-96951) 📄 | Microsoft Windows Shell | 3.1 8.8 (Microsoft) | Windows Shell（Windows 10 / 11、Windows Server 2019 / 2022 / 2025，見 MSRC 更新清單） | 2026-10-13 安全更新（Windows 11 24H2 10.0.26100.9711、25H2 10.0.26200.9711、Windows 10 22H2 10.0.19045.7807 等） |
| [CVE-2026-102490](../entries/2026/100000/CVE-2026-102490) 📄 | Zammad | 4.0 9.4 (DIVD); 3.1 7.8 (NVD) | packager.io 打包的 Zammad DEB/RPM 安裝（7.2.2 之前，NVD CPE） | 尚未發布（2026-10-05 通告讀取時仍在制定解決方案） |
| [CVE-2026-110936](../entries/2026/110000/CVE-2026-110936) 📄 | Siemens Software Center | 4.0 8.4 (Siemens); 3.1 6.7 (Siemens) | Siemens Software Center V4.0.9.8 之前全部版本 | V4.0.9.8 |
| [CVE-2026-131827](../entries/2026/130000/CVE-2026-131827) 📄 | RustDesk Client for Windows | 3.0 7.8 (ZDI) | RustDesk Client for Windows | PR #17040 已合併（2026-11-16，版本號未註明） |
| [CVE-2026-59831](../entries/2026/050000/CVE-2026-59831) 📄 | GitHub CLI | 3.1 4.4 (GHSA) | gh 2.10.0–2.95.x | 2.96.0 |
| [CVE-2026-45152](../entries/2026/040000/CVE-2026-45152) 📄 | uniget | 3.1 7.8 (GHSA) | uniget prior to 0.27.1 | 0.27.1 |
| [CVE-2026-133842](../entries/2026/130000/CVE-2026-133842) 📄 | Flatpak | 3.1 8.2 (GHSA) | Flatpak < 1.18.5；1.19.x < 1.19.3 | 1.18.6；1.19.4 |
| [CVE-2026-112816](../entries/2026/110000/CVE-2026-112816) 📄 | LXD / MicroCloud | 4.0 10.0 (Canonical); 3.1 10.0 (GHSA) | LXD < 4.0.15 / < 5.0.11 / < 5.21.9 / < 6.10.1; MicroCloud < 2.1.5 / < 3.4.1 | LXD 4.0.15 / 5.0.11 / 5.21.9 / 6.10.1; MicroCloud 2.1.5 / 3.4.1 |
| [CVE-2026-99362](../entries/2026/090000/CVE-2026-99362) 📄 | Linux kernel (nfsd) | 3.1 9.8 (NVD) | Linux kernel 3.16+（自 commit 47ee52986472 起），開啟 nfsd NFSv4.1/4.2 的伺服器 | 5.10.275、5.15.226、6.1.193、6.6.163、6.12.117、6.18.61、7.3.2、7.4-rc1 |
| [CVE-2026-101537](../entries/2026/100000/CVE-2026-101537) 📄 | Solaris | 3.1 9.8 (Oracle) | Oracle Solaris 11.4 | October 2026 Critical Patch Update |
| [CVE-2026-103780](../entries/2026/100000/CVE-2026-103780) 📄 | PowerProtect Data Domain | 3.1 9.8 (Dell) | PowerProtect Data Domain Feature Release 7.7.1.0–8.8、LTS2024 7.13.1.0–7.13.1.80、LTS2025 8.3.1.0–8.3.1.40、LTS2026 8.6.1.0–8.6.1.20 | 見 Dell DSA-2026-416（各版本線修復版本見通告） |
| [CVE-2026-105769](../entries/2026/100000/CVE-2026-105769) 📄 | kaniko | 3.1 9.3 (Chainguard) | kaniko <1.25.20 | 1.25.20 |
| [CVE-2026-110867](../entries/2026/110000/CVE-2026-110867) 📄 | Renovate | 4.0 9.0 (VulnCheck); 3.1 8.5 (VulnCheck) | Renovate before 44.60.1 | 44.60.1 |
| [CVE-2026-111094](../entries/2026/110000/CVE-2026-111094) 📄 | JetBrains TeamCity | 3.1 9.8 (NVD); 3.1 8.1 (JetBrains) | TeamCity before 2026.2 / 2026.1.4 / 2025.11.8 | 2026.2 / 2026.1.4 / 2025.11.8 |
| [CVE-2026-113780](../entries/2026/110000/CVE-2026-113780) 📄 | ESP-IDF | 3.1 9.3 (GHSA) | ESP-IDF 5.5.5、6.0.0–6.0.3、6.1.0（ESP32-C5、ESP32-C6、ESP32-C61、ESP32-H2） | 5.5.6；6.0.4、6.1.1（已排定） |
| [CVE-2026-125370](../entries/2026/120000/CVE-2026-125370) 📄 | Kubero | 3.1 9.8 (GHSA); 4.0 9.3 (VulnCheck) | Kubero 3.0.0 through 3.1.1 | unknown |
| [CVE-2026-16687](../entries/2026/010000/CVE-2026-16687) 📄 | IBM Power Systems Firmware | 3.1 9.6 (IBM) | IBM Power Systems Firmware FW1120.00、FW1110.00–FW1110.30、FW1060.00–FW1060.80、FW950.00–FW950.H2（ASMI Web 介面） | FW1120.01（1120_167）、FW1110.31（1110_134）或更新版本 |
| [CVE-2026-16862](../entries/2026/010000/CVE-2026-16862) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3，IBM PowerVM VIOS 4.1 | AIX 7.2.5 SP13、7.3.2 SP05、7.3.3 SP03、7.3.4 SP02（APAR IJ59566、IJ59565、IJ59564、IJ59563）；VIOS 4.1.0.50、4.1.1.30、4.1.2.20 |
| [CVE-2026-16872](../entries/2026/010000/CVE-2026-16872) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3，IBM PowerVM VIOS 4.1 | AIX 7.2.5 SP13、7.3.2 SP05、7.3.3 SP03、7.3.4 SP02（APAR IJ59566、IJ59565、IJ59564、IJ59563）；VIOS 4.1.0.50、4.1.1.30、4.1.2.20 |
| [CVE-2026-16943](../entries/2026/010000/CVE-2026-16943) 📄 | IBM AIX | 3.1 8.2 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-16975](../entries/2026/010000/CVE-2026-16975) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-16996](../entries/2026/010000/CVE-2026-16996) 📄 | IBM AIX | 3.1 8.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17006](../entries/2026/010000/CVE-2026-17006) 📄 | IBM AIX | 3.1 8.3 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17029](../entries/2026/010000/CVE-2026-17029) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-17060](../entries/2026/010000/CVE-2026-17060) 📄 | IBM AIX | 3.1 8.1 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17100](../entries/2026/010000/CVE-2026-17100) 📄 | IBM Power Systems Firmware | 3.1 8.2 (IBM) | Power Systems Firmware FW1120.00、FW1110.00–FW1110.30、FW1060.00–FW1060.80、FW950.00–FW950.H2、OP940.00–OP940.a1、OP940.00–OP940.81 | unknown |
| [CVE-2026-17502](../entries/2026/010000/CVE-2026-17502) 📄 | IBM i | 3.1 8.6 (IBM); 3.1 7.5 (NVD) | IBM i 7.3、7.4、7.5、7.6 | unknown |
| [CVE-2026-17118](../entries/2026/010000/CVE-2026-17118) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17141](../entries/2026/010000/CVE-2026-17141) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17145](../entries/2026/010000/CVE-2026-17145) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-17223](../entries/2026/010000/CVE-2026-17223) 📄 | IBM i | 3.1 8.8 (IBM) | IBM i 7.6、7.5、7.4、7.3 | unknown |
| [CVE-2026-17422](../entries/2026/010000/CVE-2026-17422) 📄 | IBM AIX / PowerVM VIOS | 3.1 9.3 (IBM); 3.1 8.8 (NVD) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-18832](../entries/2026/010000/CVE-2026-18832) 📄 | IBM AIX / PowerVM VIOS | 3.1 8.8 (IBM); 3.1 9.8 (NVD) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-19449](../entries/2026/010000/CVE-2026-19449) 📄 | IBM AIX / PowerVM VIOS | 3.1 8.8 (IBM) | IBM AIX 7.2、7.3 及 IBM PowerVM VIOS 4.1 | unknown |
| [CVE-2026-138163](../entries/2026/130000/CVE-2026-138163) | Gammu | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | Gammu before 1.45.2 | 1.45.2 |
| [CVE-2025-34028](../entries/2025/030000/CVE-2025-34028) 📄 | Command Center (Innovation Release) | 4.0 9.3 (VulnCheck) | Command Center Innovation Release 11.38.0–11.38.19 | 11.38.20 及以上 |
| [CVE-2026-130477](../entries/2026/130000/CVE-2026-130477) 📄 | Zephyr RTOS | 3.1 8.8 (Zephyr) | Zephyr >= 1.12.0 | unknown |
| [CVE-2013-2597](../entries/2013/000000/CVE-2013-2597) | Qualcomm acdb audio driver | 3.1 8.4 (NVD) | Linux 核心 2.6.x、3.x 的 Qualcomm acdb 音訊驅動（Android MSM 裝置） |  |
| [CVE-2019-1297](../entries/2019/000000/CVE-2019-1297) | Microsoft Excel | 3.1 8.8 (NVD) | Microsoft Excel 2010 SP2、2013 SP1、2013 RT SP1、2016 |  |
| [CVE-2022-26925](../entries/2022/020000/CVE-2022-26925) | Windows LSA | 3.1 8.1 (Microsoft) | Windows 10／11、Windows Server 2019／2022（見 MSRC 通告） | 2022-05-10 安全更新 |
| [CVE-2024-53150](../entries/2024/050000/CVE-2024-53150) | Linux kernel ALSA usb-audio | 3.1 7.1 (NVD) | Linux 核心（含 usb-audio 驅動） |  |
| [CVE-2024-53197](../entries/2024/050000/CVE-2024-53197) | Linux kernel ALSA usb-audio | 3.1 7.8 (NVD) | Linux 核心（含 usb-audio 驅動，Extigy／Mbox 裝置） |  |
| [CVE-2026-12627](../entries/2026/010000/CVE-2026-12627) | Fortra Core Privileged Access Manager (BoKS) | 3.1 9.8 (Fortra) | BoKS 8.1.0.0–8.1.0.23、9.0.0.0–9.0.0.6 |  |
| [CVE-2026-120232](../entries/2026/120000/CVE-2026-120232) 📄 | Reboot Restore Standard | 4.0 9.3 (VulDB); 3.1 8.8 (VulDB); 3.0 8.8 (VulDB) | Reboot Restore Standard 13.0 / 13.1 / 13.2 |  |
| [CVE-2026-129261](../entries/2026/120000/CVE-2026-129261) 📄 | FURY CTRL RGB Control Software | 4.0 9.3 (VulDB); 3.1 8.2 (VulDB); 3.0 8.2 (VulDB) | FURY CTRL RGB Control Software ≤ 2.0.66.0 |  |
| [CVE-2026-130774](../entries/2026/130000/CVE-2026-130774) 📄 | Incus | 4.0 9.3 (VulnCheck); 3.1 8.8 (VulnCheck) | Incus < 7.6.0 | 7.6.0 |
| [CVE-2026-16903](../entries/2026/010000/CVE-2026-16903) 📄 | AIX / PowerVM VIOS | 3.1 9.6 (ibm) | IBM AIX 7.2 / 7.3；IBM PowerVM VIOS 4.1 |  |
| [CVE-2026-25289](../entries/2026/020000/CVE-2026-25289) 📄 | Snapdragon | 3.1 9.6 (qualcomm) | Snapdragon 多款平臺（見通告） |  |
| [CVE-2026-54120](../entries/2026/050000/CVE-2026-54120) 📄 | Surface Management Services | 3.1 9.9 (microsoft) | Surface Management Services（影響版本見通告） |  |
| [CVE-2026-130770](../entries/2026/130000/CVE-2026-130770) | Incus | 3.1 8.4 (VulnCheck); 4.0 9.2 (VulnCheck) | Incus before 7.6.0（NBD 伺服器，虛擬機器遷移與磁碟匯出） | 7.6.0 |
| [CVE-2026-67567](../entries/2026/060000/CVE-2026-67567) | multicloud-operators-subscription | 3.1 9.9 (Red Hat) | multicloud-operators-subscription | unknown |
| [CVE-2026-70458](../entries/2026/070000/CVE-2026-70458) 📄 | rsync | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | rsync < 3.5.0 | 3.5.0 |
| [CVE-2026-70461](../entries/2026/070000/CVE-2026-70461) 📄 | rsync | 4.0 8.8 (VulnCheck); 3.1 8.2 (VulnCheck) | rsync 3.2.5–< 3.5.0 | 3.5.0 |
| [CVE-2026-71063](../entries/2026/070000/CVE-2026-71063) 📄 | Oracle Database Server | 3.1 9.6 (Oracle) | Oracle Database Server Portable Clusterware 19.3–19.32、21.3–21.23、23.4.0–23.26.3 | unknown |
| [CVE-2026-71064](../entries/2026/070000/CVE-2026-71064) 📄 | Oracle Database Server | 3.1 9.6 (Oracle) | Oracle Database Server Portable Clusterware 19.3–19.32、21.3–21.23、23.4.0–23.26.3 | unknown |
| [CVE-2026-71131](../entries/2026/070000/CVE-2026-71131) 📄 | Oracle VM VirtualBox | 3.1 8.6 (Oracle) | Oracle VM VirtualBox 7.2.14 | unknown |
| [CVE-2026-71470](../entries/2026/070000/CVE-2026-71470) 📄 | Red Hat Advanced Cluster Management | 3.1 9.1 (Red Hat) | Red Hat Advanced Cluster Management search-v2-operator | RHSA-2026:60386 |
| [CVE-2026-73040](../entries/2026/070000/CVE-2026-73040) 📄 | Dockge | 4.0 8.7 (VulnCheck); 3.1 8.8 (VulnCheck) | Dockge ≤ 1.5.0 | unknown |
| [CVE-2026-73519](../entries/2026/070000/CVE-2026-73519) 📄 | WolfStack | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | WolfStack < 25.9.2 | 25.9.2 |
| [CVE-2026-77234](../entries/2026/070000/CVE-2026-77234) 📄 | FreeRTOS-Kernel | 4.0 9.3 (Amazon); 3.1 8.8 (Amazon) | FreeRTOS-Kernel ≥7.0.0 且 ≤11.3.0（MPU 啟用埠） | 11.3.1 |
| [CVE-2026-82952](../entries/2026/080000/CVE-2026-82952) 📄 | LVRTC eParakstītājs 3.0 | 4.0 8.6 (ENISA); 3.1 8.8 (ENISA) | eParakstītājs 3.0 1.10.0.1（1.11.0 之前版本，Linux） | 1.11.0 |
| [CVE-2026-85035](../entries/2026/080000/CVE-2026-85035) 📄 | Zephyr RTOS | 3.1 8.8 (Zephyr) | Zephyr RTOS（啟用 CAN 子系統、呼叫 can_add_rx_filter_msgq() 的應用） | unknown |
| [CVE-2026-86322](../entries/2026/080000/CVE-2026-86322) 📄 | Foreman | 3.1 8.8 (Red Hat) | Foreman（Api::V2::PersonalAccessTokensController，受影響版本見 Red Hat 通告） | unknown |
| [CVE-2026-86356](../entries/2026/080000/CVE-2026-86356) 📄 | Dell PowerStore | 3.1 8.8 (Dell) | Dell PowerStore（受影響版本見 DSA-2026-479） | unknown |
| [CVE-2026-86378](../entries/2026/080000/CVE-2026-86378) 📄 | Dell PowerProtect Data Domain | 3.1 8.8 (Dell) | PowerProtect Data Domain：Feature Release 7.7.1.0–8.8；LTS2024 7.13.1.0–7.13.1.80；LTS2025 8.3.1.0–8.3.1.40；LTS2026 8.6.1.0–8.6.1.20 | 7.13.1.90、8.3.1.50、8.6.1.30（LTS 分支；Feature Release 修復版未確認） |
| [CVE-2026-86400](../entries/2026/080000/CVE-2026-86400) 📄 | Dell PowerProtect Data Domain | 3.1 9.8 (Dell) | Dell PowerProtect Data Domain：Feature Release 7.7.1.0–8.8、LTS2024 7.13.1.0–7.13.1.80、LTS2025 8.3.1.0–8.3.1.40、LTS2026 8.6.1.0–8.6.1.20 | unknown |
| [CVE-2026-87789](../entries/2026/080000/CVE-2026-87789) 📄 | eParakstītājs 3.0 (macOS) | 4.0 8.6 (ENISA); 3.1 8.8 (ENISA) | eParakstītājs 3.0 1.10.0（macOS） | unknown |
| [CVE-2026-91527](../entries/2026/090000/CVE-2026-91527) 📄 | Oracle ZFS Storage Appliance Kit | 3.1 8.8 (Oracle) | Oracle ZFS Storage Appliance Kit 8.8（Core 元件） | unknown |
| [CVE-2026-91881](../entries/2026/090000/CVE-2026-91881) 📄 | Dell Terraform Provider for Redfish | 3.1 9.0 (Dell) | Dell Terraform Provider for Redfish 1.6.2 之前版本 | 1.6.2 |
| [CVE-2026-91882](../entries/2026/090000/CVE-2026-91882) 📄 | Dell Terraform Provider for OME | 3.1 8.6 (Dell) | Dell Terraform Provider for OME 1.0.0–1.2.3 | 1.2.4 |
| [CVE-2026-92187](../entries/2026/090000/CVE-2026-92187) 📄 | Quest Foglight for Databases | 3.0 8.8 (ZDI) | Quest Foglight for Databases（8.3 之前版本） | 8.3 |
| [CVE-2026-92188](../entries/2026/090000/CVE-2026-92188) 📄 | Quest Foglight for Databases | 3.0 9.8 (ZDI) | Quest Foglight for Databases（8.3 之前版本） | 8.3 |
| [CVE-2026-93698](../entries/2026/090000/CVE-2026-93698) 📄 | Multilang Adminbin | 3.0 9.9 (HackerOne) | Multilang Adminbin（cPanel） | unknown |
| [CVE-2026-94290](../entries/2026/090000/CVE-2026-94290) 📄 | SUSE Rancher Fleet | 3.1 9.1 (SUSE) | SUSE Rancher Fleet 0.13.0–0.13.17、0.14.0–0.14.12、0.15.0–0.15.8、0.16.0–0.16.3（及更早版本） | unknown |
| [CVE-2026-94422](../entries/2026/090000/CVE-2026-94422) 📄 | xdg-dbus-proxy | 4.0 8.7 (Red Hat); 3.1 8.8 (Red Hat) | xdg-dbus-proxy 0.1.9 之前版本 | 0.1.9 |
| [CVE-2026-95778](../entries/2026/090000/CVE-2026-95778) 📄 | HPE Morpheus Software | 3.1 8.8 (HPE) | HPE Morpheus Software | unknown |
| [CVE-2026-97381](../entries/2026/090000/CVE-2026-97381) | Legacy Update | 3.1 9.9 (GHSA) | Legacy Update 1.12.0–1.13.1 | 1.13.2 |
| [CVE-2026-124002](../entries/2026/120000/CVE-2026-124002) 📄 | XWEB EVO | 4.0 9.3 (VulnCheck); 3.1 9.8 (VulnCheck) | Copeland/Dixell XWEB EVO 5.2.3–5.7.0 之前版本 | 無修復版本（EOL 設備） |
| [CVE-2026-92982](../entries/2026/090000/CVE-2026-92982) 📄 | Ansible Operator Plugins | 3.1 8.5 (Red Hat) | Ansible-based operators（Go/Helm operators 不受影響） | unknown |
| [CVE-2026-140044](../entries/2026/140000/CVE-2026-140044) 📄 | busybox-extras-openrc | 4.0 8.7 (Fluid Attacks) | busybox-extras-openrc 1.38.0-r8 | 1.38.0-r9 |
| [CVE-2026-50240](../entries/2026/050000/CVE-2026-50240) 📄 | OpenShift Pipelines-as-Code | 3.1 8.8 (Red Hat) | OpenShift Pipelines-as-Code ≤ v0.50.0 | 0.51.0、0.50.1、0.48.2、0.42.4 |
| [CVE-2026-130319](../entries/2026/130000/CVE-2026-130319) 📄 | Velociraptor | 3.1 8.8 (Rapid7) | Velociraptor（具 NOTEBOOK_EDIT 權限者可呼叫未授權 VQL 外掛；修復提交 4040d81c，2026-11-18） |  |
| [CVE-2026-109921](../entries/2026/100000/CVE-2026-109921) | Uyuni | 3.1 8.8 (SUSE) | Uyuni before 5.1.35；5.2.0 before 5.2.25；5.3.0 before 5.3.5 | 5.1.35 / 5.2.25 / 5.3.5 |
| [CVE-2026-13637](../entries/2026/010000/CVE-2026-13637) | Synology DSM Secure SignIn | 3.1 8.5 (Synology) | Secure SignIn Service before 1.1.7-0455 | 1.1.7-0455 |
| [CVE-2026-136858](../entries/2026/130000/CVE-2026-136858) 🔥 | JetBrains TeamCity | 3.1 9.1 (cve@jetbrains.com) | TeamCity < 2026.3（2026.2.x < 2026.2.3；2026.1.x < 2026.1.7） | 2026.3／2026.2.3／2026.1.7 |
| [CVE-2020-16846](../entries/2020/010000/CVE-2020-16846) 📄 | Salt | 3.1 9.8 (nvd@nist.gov) | Salt ≤3002（Salt API 啟用 SSH client） | 3002、3001.1、3001.2、3000.3、3000.4、2019.2.5、2019.2.6 及更早分支對應修補版 |
| [CVE-2020-25592](../entries/2020/020000/CVE-2020-25592) 📄 | Salt | 3.1 9.8 (nvd@nist.gov) | Salt ≤3002（salt-netapi） | 3002、3001.1、3001.2、3000.3、3000.4、2019.2.5、2019.2.6 及更早分支對應修補版 |
| [CVE-2021-21975](../entries/2021/020000/CVE-2021-21975) 📄 | VMware vRealize Operations Manager | 3.1 9.8 (134c704f-9b21-4f2e-91b3-4a467353bcc0); 3.1 7.5 (nvd@nist.gov) | vROps 7.0.0–8.3.0（8.4.0 修復不完全，殘留風險 CVSS 4.3） | 8.5.0；8.4.0 需 VMSA-2021-0018 hotfix（KB85383） |
| [CVE-2026-63077](../entries/2026/060000/CVE-2026-63077) | JetBrains TeamCity | 3.1 9.8 (cve@jetbrains.com) | TeamCity 2026.1.3 之前、2025.11.7 之前版本 | 2026.1.3、2025.11.7 |
| [CVE-2026-19689](../entries/2026/010000/CVE-2026-19689) 📄 | Synology DSM Central Management System | 3.1 8.7 (security@synology.com) | DSM Central Management System 2.1.5-0744、3.1.2-1025、3.2.1-1259 之前版本 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-63017](../entries/2026/060000/CVE-2026-63017) 📄 | PowerSYSTEM Center | 3.1 9.0 (ics-cert@hq.dhs.gov); 4.0 9.4 (ics-cert@hq.dhs.gov) | PowerSYSTEM Center 4.0（未載明版本範圍，見 CISA ICSA-26-307-01） | 未載明（見 CISA ICSA-26-307-01） |
| [CVE-2026-65907](../entries/2026/060000/CVE-2026-65907) 📄 | JetBrains TeamCity | 3.1 9.1 (cve@jetbrains.com) | TeamCity 2026.1.2 之前、2025.11.6 之前版本 | 2026.1.2、2025.11.6 |
| [CVE-2026-47811](../entries/2026/040000/CVE-2026-47811) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-47815](../entries/2026/040000/CVE-2026-47815) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-47817](../entries/2026/040000/CVE-2026-47817) 📄 | Salt | 3.1 8.8 (security@vmware.com) | Salt 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31（見 Salt 通告） | 3006.31、3007.18、3008.6 |
| [CVE-2026-13660](../entries/2026/010000/CVE-2026-13660) | Synology DSM Central Management System | 3.1 9.6 (security@synology.com) | DSM Central Management System < 3.2.0-1257 | 3.2.0-1257 |
| [CVE-2026-16549](../entries/2026/010000/CVE-2026-16549) | Synology DSM Central Management System | 3.1 8.8 (security@synology.com) | DSM Central Management System < 2.1.5-0744、< 3.1.2-1025、< 3.2.1-1259 | 2.1.5-0744、3.1.2-1025、3.2.1-1259 |
| [CVE-2026-41867](../entries/2026/040000/CVE-2026-41867) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47798](../entries/2026/040000/CVE-2026-47798) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47804](../entries/2026/040000/CVE-2026-47804) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47805](../entries/2026/040000/CVE-2026-47805) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-47810](../entries/2026/040000/CVE-2026-47810) | Salt | 3.1 8.8 (security@vmware.com) | 3008.x < 3008.6、3007.x < 3007.18、3006.x < 3006.31 | 3006.31、3007.18、3008.6 |
| [CVE-2026-87887](../entries/2026/080000/CVE-2026-87887) 🔥 📄 | Acronis Backup plugin for cPanel & WHM / Acronis Backup extension for Plesk | 3.0 7.5 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before 1.9.3.1031 and version 1.9.4; Acronis Backup extension for Plesk (Linux) before 1.8.12.659 | 1.9.3.1031 / 1.8.12.659（1.9.4 修復版待發布，先降級至 1.9.3） |
| [CVE-2026-143825](../entries/2026/140000/CVE-2026-143825) | AcFilter64 | 3.1 8.8 (cna@vuldb.com); 4.0 8.5 (cna@vuldb.com) | NetEase AcFilter64 2.0.1.7 |  |
| [CVE-2026-118148](../entries/2026/110000/CVE-2026-118148) | Active Directory Domain Services | 3.1 8.8 (secure@microsoft.com) | Windows Server（AD DS；2026 年 11 月累積更新之前） | Windows Server 2025 build 26100.33822（KB5131080，2026 年 11 月累積更新） |
| [CVE-2026-77308](../entries/2026/070000/CVE-2026-77308) 📄 | Witness | 4.0 9.3 (GHSA) | Witness < 0.11.0 | 0.11.0 |
| [CVE-2026-77417](../entries/2026/070000/CVE-2026-77417) 📄 | Local CI | 3.1 8.8 (GHSA) | Local CI dtu-github-actions 0.3.0–<0.17.0 | 0.17.0 |
| [CVE-2026-77418](../entries/2026/070000/CVE-2026-77418) 📄 | Local CI | 3.1 8.8 (GHSA) | Local CI dtu-github-actions 0.8.1–<0.17.0 | 0.17.0 |
| [CVE-2026-59346](../entries/2026/050000/CVE-2026-59346) 📄 | VMware Workstation／Fusion | 3.1 9.3 (Broadcom) | VMware Workstation 25H2、26H1；VMware Fusion 25H2、26H1（具 VMXNET3 虛擬網路介面卡的虛擬機器） | 26H1u1 |
| [CVE-2026-65136](../entries/2026/060000/CVE-2026-65136) 📄 | NVIDIA Jetson Linux | 3.1 8.8 (NVIDIA) | Jetson Linux 35.6.4 及更早／36.5.1 及更早／39.2（Jetson Orin／Thor 系列） | 35.6.5、36.5.2、39.2.1 及更新版本 |
| [CVE-2026-62360](../entries/2026/060000/CVE-2026-62360) 📄 | RabbitMQ Cluster Kubernetes Operator | 4.0 8.8 (GHSA) | 2.22.0 之前 | 2.22.0 |
| [CVE-2026-145822](../entries/2026/140000/CVE-2026-145822) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-145823](../entries/2026/140000/CVE-2026-145823) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-145824](../entries/2026/140000/CVE-2026-145824) 📄 | Red Star OS | 3.1 7.8 (VulnCheck); 4.0 8.5 (VulnCheck) | Red Star OS 3.0 |  |
| [CVE-2026-146758](../entries/2026/140000/CVE-2026-146758) 📄 | OneDev | 4.0 9.1 (VulnCheck); 3.1 7.4 (VulnCheck) | OneDev before 17.2.5 | 17.2.5 |
| [CVE-2026-115670](../entries/2026/110000/CVE-2026-115670) 📄 | JP1/Automatic Job Management System 3 - Manager | 3.1 8.8 (Hitachi) | JP1/Automatic Job Management System 3 - Manager: 12-50 至 13-50-32 之前 | 13-50-32 |
| [CVE-2026-52910](../entries/2026/050000/CVE-2026-52910) 📄 | Linux kernel | 3.1 7.8 (kernel.org); 3.1 6.4 (Red Hat) | Linux kernel 4.5–6.19 多個穩定分支（修復前版本：5.10.259、5.15.210、6.1.176、6.6.143、6.12.94、6.18.36、7.0.13 之前） | 上游修復 commit 18fc650ccd7fe3376eca89203668cfb8268f60df（2026-04-26）；stable backport 08264d5bba0bdd3a79bc2984fee09286aba0c4eb 等（2026-06-19） |
| [CVE-2026-87049](../entries/2026/080000/CVE-2026-87049) 📄 | operator-foundry | 3.1 8.7 (Red Hat) | operator-foundry |  |
| [CVE-2026-148488](../entries/2026/140000/CVE-2026-148488) | OpenStack Ironic | 3.1 8.8 (MITRE) | OpenStack Ironic before 39.0.0 | 39.0.0 |
| [CVE-2026-109113](../entries/2026/100000/CVE-2026-109113) 📄 | GitLab CE/EE | 3.1 8.5 (GitLab) | GitLab CE/EE 18.1–19.4.11、19.5–19.5.9、19.6–19.6.2 | 19.4.12 / 19.5.10 / 19.6.3 |
| [CVE-2026-149213](../entries/2026/140000/CVE-2026-149213) 📄 | Webmin / Usermin | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | Webmin before 2.680 and Usermin before 2.580 | 2.680 / 2.580 |
| [CVE-2026-145705](../entries/2026/140000/CVE-2026-145705) 🔥 📄 | Windows HTTP.sys (IIS) | 3.1 7.5 (Microsoft) | Windows HTTP.sys with IIS over HTTP/2 or HTTP/3 | 2026-12-08 security update |
| [CVE-2026-122991](../entries/2026/120000/CVE-2026-122991) 📄 | OpenStack Ironic | 3.1 8.6 (GHSA) | OpenStack Ironic < 39.0.1 | 39.0.1 |
| [CVE-2026-86329](../entries/2026/080000/CVE-2026-86329) 📄 | NooBaa (Multi-Cloud Object Gateway) | 3.1 9.8 (Red Hat) | NooBaa (Multi-Cloud Object Gateway, OpenShift Data Foundation) — account_api.create_account endpoint |  |
| [CVE-2026-150514](../entries/2026/150000/CVE-2026-150514) 📄 | socket-proxy | 3.1 9.6 (GHSA); 4.0 9.4 (VulnCheck) | socket-proxy >= 1.8.0, <= 1.12.3 | 1.13.0 |
| [CVE-2026-150454](../entries/2026/150000/CVE-2026-150454) 📄 | NASA Core Flight System (cFS) TO_LAB | 4.0 9.3 (VulDB); 3.1 10.0 (VulDB) | NASA Core Flight System up to 7.0.2-rc2-oss (TO_LAB, all public revisions of nasa/to_lab) | unknown |
| [CVE-2026-58221](../entries/2026/050000/CVE-2026-58221) | Samba AD DC | 3.1 8.8 (Red Hat) | Samba AD DC before 4.22.11 (4.23.x/4.24.x fixed lines) | 4.22.11 |
| [CVE-2022-26771](../entries/2022/020000/CVE-2022-26771) 🔥 📄 | Apple iOS/iPadOS/tvOS/watchOS | 3.1 7.8 (GHSA) | iOS/iPadOS 15.5 前、tvOS 15.5 前、watchOS 8.6 前 | iOS/iPadOS 15.5、tvOS 15.5、watchOS 8.6 |
| [CVE-2022-32793](../entries/2022/030000/CVE-2022-32793) 🔥 📄 | Apple macOS/iOS/iPadOS/tvOS/watchOS | 3.1 7.5 (GHSA) | macOS Monterey 12.5 前、iOS/iPadOS 15.6 前、tvOS 15.6 前、watchOS 8.7 前 | macOS Monterey 12.5、iOS/iPadOS 15.6、tvOS 15.6、watchOS 8.7 |
| [CVE-2024-37152](../entries/2024/030000/CVE-2024-37152) 🔥 📄 | Argo CD | 3.1 5.3 (GHSA) | 2.9.3–2.9.16、2.10.0–2.10.11、2.11.0–2.11.2 | 2.9.17、2.10.12、2.11.3 |
| [CVE-2026-123910](../entries/2026/120000/CVE-2026-123910) 🔥 📄 | VMware ESX (I/O filter service) | 3.1 9.8 (Broadcom) | VMware ESX 9.1.x.x、9.0.x.x、8.0（VCF／VVF／Telco Cloud Platform 所含 ESX 同受影響）；ESX 7.0 僅 extended support | ESXi-9.1.2.0-25946735（9.1.x.x）、ESXi-9.0.2.0200-25953133（9.0.x.x）、ESXi80U3m-25926933（8.0）、VMware Cloud Foundation 5.2.5（5.x）、KB463501（Telco Cloud Platform 5.0.x／5.1.x）；ESX 7.0 聯繫 Broadcom（extended support）。通告 VMSA-2026-0011（2026-11-24） |
| [CVE-2020-17526](../entries/2020/010000/CVE-2020-17526) 🔥 📄 | Apache Airflow Webserver | 3.1 7.7 (NVD) | Apache Airflow < 1.10.14（預設配置） | 1.10.14 |
| [CVE-2026-152070](../entries/2026/150000/CVE-2026-152070) 🔥 📄 | Acronis Backup plugin for cPanel & WHM | 3.0 8.8 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039; version 1.9.4 (fixed build pending) | 1.9.3.1039（HF5；1.9.4 修復版待發布，先降級至 1.9.3） |
| [CVE-2026-152079](../entries/2026/150000/CVE-2026-152079) 🔥 📄 | Acronis Backup plugin for cPanel & WHM | 3.0 8.8 (Acronis) | Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039; version 1.9.4 (fixed build pending) | 1.9.3.1039（HF5；1.9.4 修復版待發布，先降級至 1.9.3） |
| [CVE-2025-48572](../entries/2025/040000/CVE-2025-48572) 🔥 📄 | Android Framework | 3.1 7.8 (GHSA) | Android 13, 14, 15, 16 (security patch level before 2025-12-01) | security patch level 2025-12-01 |
| [CVE-2026-91975](../entries/2026/090000/CVE-2026-91975) 📄 | Xen Orchestra Appliance xoa-updater | 3.1 8.8 (VulnCheck); 4.0 8.7 (VulnCheck) | xoa-updater before 0.53.0 (Xen Orchestra Appliance before 6.10.0) | 0.53.0 |
| [CVE-2026-91976](../entries/2026/090000/CVE-2026-91976) 📄 | Xen Orchestra xo-server-auth-ldap | 4.0 9.2 (VulnCheck); 3.1 8.1 (VulnCheck) | xo-server-auth-ldap <= 0.10.12 | 0.10.14 |
| [CVE-2026-86950](../entries/2026/080000/CVE-2026-86950) 🔥 📄 | Apple iOS／iPadOS／macOS（CoreGraphics） | 3.1 8.8 (CISA-ADP) | iOS／iPadOS < 18.7.11 及 < 26.7.1、macOS Sequoia < 15.8.1、macOS Tahoe < 26.7.1 | iOS／iPadOS 18.7.11／26.7.1、macOS Sequoia 15.8.1、macOS Tahoe 26.7.1 |
| [CVE-2026-53266](../entries/2026/050000/CVE-2026-53266) 🔥 📄 | Linux kernel (netfilter/bridge ebt_snat) | 3.1 8.8 (Linux) | Linux kernel 5.10 起（引入提交 63137bc5882a）至各 stable 修復版之前 | 5.10.259／5.15.210／6.1.176／6.6.143／6.12.94／6.18.36／7.0.13／7.1 起不受影響 |
| [CVE-2025-39682](../entries/2025/030000/CVE-2025-39682) 🔥 📄 | Linux kernel（kTLS tls_sw） | 3.1 9.8 (Linux) | Linux kernel 6.0 起至各 stable 修復版之前（net/tls/tls_sw.c） | 6.1.149／6.6.103／6.12.44／6.16.4／6.17 起不受影響 |
| [CVE-2025-39964](../entries/2025/030000/CVE-2025-39964) 🔥 📄 | Linux kernel（crypto af_alg） | 3.1 7.8 (Linux) | Linux kernel 2.6.38 起至各 stable 修復版之前（crypto/af_alg.c） | 5.10.245／5.15.194／6.1.154／6.6.108／6.12.49／6.16.9／6.17 起不受影響 |
| [CVE-2026-43503](../entries/2026/040000/CVE-2026-43503) 📄 | Linux kernel（net skbuff／GRO） | 3.1 8.8 (Linux); 3.1 7.0 (Red Hat) | Linux kernel 3.9 至各 stable 修復版之前（Android 廠商核心另計） | 5.10.257／5.15.208／6.1.174／6.6.141／6.12.91／6.18.33／7.0.10／mainline v7.1-rc5 起 |
| [CVE-2026-58704](../entries/2026/050000/CVE-2026-58704) 🔥 📄 | Google Pixel（Cellular Modem） | 3.1 8.8 (CISA-ADP) | Google Pixel Android kernel（Cellular Modem，2026-09-01 Pixel 安全公告之前） | 2026-09-01 Pixel 安全更新起 |
| [CVE-2026-87886](../entries/2026/080000/CVE-2026-87886) 🔥 📄 | Acronis Backup | 3.0 7.8 (Acronis) | Acronis Backup plugin for cPanel & WHM（Linux）1.9.3.1021 之前、extension for Plesk（Linux）1.8.11.638 之前、plugin for DirectAdmin（Linux）1.2.3.238 之前 | cPanel 1.9.3.1021／Plesk 1.8.11.638／DirectAdmin 1.2.3.238 起 |
| [CVE-2026-149801](../entries/2026/140000/CVE-2026-149801) 📄 | TUXEDO Control Center（tccd） | 4.0 8.5 (VulnCheck); 3.1 7.8 (VulnCheck) | TUXEDO Control Center 2.1.8 至 3.0.9（LTS 線 2.1.17-9） | 3.0.10；LTS 2.1.17-lts-jammy.1 |
| [CVE-2026-42016](../entries/2026/040000/CVE-2026-42016) 🔥 📄 | JFrog Artifactory | 3.1 8.1 (JFrog) | JFrog Artifactory（Self Hosted）7.133.11 之前 | 7.133.11 |
| [CVE-2026-42018](../entries/2026/040000/CVE-2026-42018) 🔥 📄 | JFrog Artifactory | 3.1 7.5 (JFrog) | JFrog Artifactory 7.111.20 之前、7.117.0 至 7.117.27 之前、7.125.0 至 7.125.19 之前、7.133.0 至 7.133.28 之前、7.146.0 至 7.146.8 之前 | 7.111.20／7.117.27／7.125.19／7.133.28／7.146.8 |
| [CVE-2026-81963](../entries/2026/080000/CVE-2026-81963) 🔥 📄 | Microsoft Windows Update Stack | 3.1 7.8 (Microsoft) | Windows 11 23H2／24H2／25H2／26H1、Windows Server 2025（2026-09-08 修復版之前） | 2026-09-08 Microsoft 安全更新 |
| [CVE-2026-85880](../entries/2026/080000/CVE-2026-85880) 🔥 📄 | Microsoft Windows ALPC | 3.1 7.8 (Microsoft) | Windows 10 1607／1809／21H2／22H2、Windows Server 2012／2012 R2／2016／2019／2022（2026-09-08 修復版之前） | 2026-09-08 Microsoft 安全更新 |
| [CVE-2026-66384](../entries/2026/060000/CVE-2026-66384) 🔥 📄 | JFrog Artifactory | 3.1 5.3 (JFrog) | JFrog Artifactory：7.146.35 以前、7.161.0 至 7.161.16 以前（CVE 記錄 CNA 與 NVD CPE 口徑一致）。 | 7.146.35 與 7.161.16（由 CVE 記錄 lessThan 邊界推得的修復版；廠商通告頁為 JS 渲染，curl 與文字抓取僅得標題與 Updated 2026-12-08，未能核到通告內文逐字載明的修復版，此為缺口）。 |
| [CVE-2015-3246](../entries/2015/000000/CVE-2015-3246) 🔥 📄 | libuser (usermode) | 3.1 7.4 (CISA-ADP); 2.0 7.2 (NVD) | libuser 0.56.13-8 之前版本與 0.60 系列 0.60-7 之前版本；Red Hat 稱 RHEL 6、7 所含 libuser 全部版本受影響，RHEL 5 亦受影響但當時未規劃修復 | libuser 0.56.13-8 或 0.60-7（RHSA-2015:1482 供 RHEL 6、RHSA-2015:1483 供 RHEL 7） |
| [CVE-2015-5287](../entries/2015/000000/CVE-2015-5287) 🔥 📄 | Automatic Bug Reporting Tool (ABRT) | 3.1 7.8 (NVD) | ABRT 2.7.1 之前版本（CVE 記錄與 Red Hat 詳情）；NVD CPE 記載 automatic_bug_reporting_tool <= 2.7.0 及 Oracle Linux 7、RHEL 6／7 等。Red Hat 記載 RHEL 7 受影響、RHEL 6 Not affected，與 NVD CPE 列 RHEL 6 的口徑衝突，並列記載。KEV 記載產品可能已結束生命週期／結束服務。 | 上游 ABRT 2.7.1；Red Hat RHSA-2015:2505（2015-11-23）修復 RHEL 7，套件 abrt-0:2.1.11-35.el7 與 libreport-0:2.1.11-31.el7。上游修復提交 3c1b60cfa62d39e5fff5a53a5bc53dae189e740e（2015-09-30，ccpp: save abrt core files only to new files），改動 src/hooks/abrt-hook-ccpp.c，核心檔案僅寫入新建檔案、不跟隨既有路徑。 |
| [CVE-2022-0995](../entries/2022/000000/CVE-2022-0995) 🔥 📄 | Linux Kernel | 3.1 7.8 (NVD) | NVD CPE 記載：Linux kernel 5.8 至 5.10.106 之前、5.11 至 5.15.29 之前、5.16 至 5.16.5 之前，以及 5.17-rc1 至 5.17-rc7；CVE 記錄僅列 kernel 5.17 rc8。Red Hat 記載其已出貨核心未見受影響，RHEL 6／7／8／9 與 RHV 4 均為 Not affected，兩種口徑並列。 | 上游修復提交 93ce93587d36493f2f86921fa79921b3cba63fbb；NVD 邊界為 5.10.106、5.15.29、5.16.5。另有公開整理指出 5.16 分支實際首個含修復版本為 5.16.15，與 NVD 的 5.16.5 邊界衝突，未裁決，入庫時應並列記載。 |
| [CVE-2026-33824](../entries/2026/030000/CVE-2026-33824) 🔥 📄 | Microsoft Windows IKE Service Extensions | 3.1 9.8 (Microsoft CNA（CVE 記錄）) | 依 Microsoft CNA 記錄：Windows 10 1607／1809／21H2／22H2、Windows 11 23H2／24H2／25H2／26H1、Windows Server 2016／2019／2022（含 23H2 Edition Server Core）／2025，各分支低於修復組建號者受影響（組建門檻見 fixed 欄）。 | 依 Microsoft CNA 記錄的版本上限（lessThan，即修復組建門檻）：10 1607 與 Server 2016 為 10.0.14393.9060；10 1809 與 Server 2019 為 10.0.17763.8644；10 21H2 為 10.0.19044.7184；10 22H2 為 10.0.19045.7184；11 23H2 為 10.0.22631.6936；11 24H2 為 10.0.26100.8246；11 25H2 為 10.0.26200.8246；11 26H1 為 10.0.28000.1836；Server 2022 為 10.0.20348.5020；Server 23H2 Edition 為 10.0.25398.2274；Server 2025 為 10.0.26100.32690。通告未在此快照中列出 KB 編號，須以 MSRC 通告頁對應更新為準。 |
| [CVE-2026-65400](../entries/2026/060000/CVE-2026-65400) 🔥 📄 | Apple macOS | 3.1 9.8 (CISA ADP（CVE 記錄）); 3.1 7.1 (GitHub Advisory Database GHSA-cwph-f4w9-f4wq) | 依 Apple CNA 記錄：macOS Sonoma 低於 14.8.9、Sequoia 低於 15.7.9、Tahoe 低於 26.6.1（後續 26.7 亦含修復）、Golden Gate 低於 27 者受影響；KEV 通告連結涵蓋 Tahoe 26.6.1、Sequoia 15.7.9、Sonoma 14.8.9 三份 Apple 安全內容文件。 | macOS Sonoma 14.8.9、macOS Sequoia 15.7.9、macOS Tahoe 26.6.1（及 26.7）、macOS Golden Gate 27（依 Apple CNA 描述與 support.apple.com/en-us/148170，2026-08-06 發布）。 |
| [CVE-2026-68820](../entries/2026/060000/CVE-2026-68820) 🔥 📄 | Microsoft Windows Ancillary Function Driver for WinSock（afd.sys） | 3.1 7.0 (Microsoft CNA（CVE 記錄）) | 依 Microsoft CNA 記錄：Windows 10 1607／1809／21H2／22H2、Windows 11 23H2／24H2／25H2／26H1、Windows Server 2012／2012 R2／2016／2019／2022／2025，各分支低於修復組建號者受影響（組建門檻見 fixed 欄）。 | 依 Microsoft CNA 記錄的版本上限（lessThan，即修復組建門檻）：Server 2012 為 6.2.9200.26280；Server 2012 R2 為 6.3.9600.23338；10 1607 與 Server 2016 為 10.0.14393.9418；10 1809 與 Server 2019 為 10.0.17763.9121；10 21H2 為 10.0.19044.7663；10 22H2 為 10.0.19045.7663；11 23H2 為 10.0.22631.7517；11 24H2 為 10.0.26100.9168；11 25H2 為 10.0.26200.9168；11 26H1 為 10.0.28000.2704；Server 2022 為 10.0.20348.5499；Server 2025 為 10.0.26100.33296。通告未在此快照中列出 KB 編號，須以 MSRC 通告頁對應更新為準。 |
| [CVE-2026-156561](../entries/2026/150000/CVE-2026-156561) 📄 | EnvKit | 4.0 8.7 (VulnCheck CNA（CVE 記錄）); 3.1 8.8 (VulnCheck CNA（CVE 記錄）) | < 1.0.13 | 1.0.13 |
| [CVE-2026-56155](../entries/2026/050000/CVE-2026-56155) 🔥 📄 | Microsoft Active Directory Federation Services (AD FS) | 3.1 7.8 (CNA Microsoft / MSRC（temporal 7.2，severity Important）); 3.1 7.8 (GHSA-p436-qch3-9m59) | ['Windows 10 Version 1607／Windows Server 2016：10.0.14393.0 起、<10.0.14393.9339', 'Windows 10 Version 1809／Windows Server 2019：10.0.17763.0 起、<10.0.17763.9020', 'Windows Server 2012：6.2.9200.0 起、<6.2.9200.26226', 'Windows Server 2012 R2：6.3.9600.0 起、<6.3.9600.23291', 'Windows Server 2022：10.0.20348.0 起、<10.0.20348.5386', 'Windows Server 2025：10.0.26100.0 起、<10.0.26100.33158', '（含各 Server Core installation，口徑以 CVE.org CNA affected 為準）'] | ['Windows Server 2012 R2：6.3.9600.23291（KB5099444）', 'Windows Server 2012：6.2.9200.26226（KB5099445）', 'Windows 10 1607／Windows Server 2016：10.0.14393.9339（KB5099535）', 'Windows Server 2025：10.0.26100.33158（KB5099536）', 'Windows 10 1809／Windows Server 2019：10.0.17763.9020（KB5099538）', 'Windows Server 2022：10.0.20348.5386（KB5099540）'] |
