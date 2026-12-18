<div align="center">

# Kenzo OS — ArrowOS 8.1 Slim Edition

**Lightweight · Wi-Fi-Only · Thermally Tuned · Physically Debloated Custom ROM**  
*Fully based on ArrowOS 8.1 (Android 8.1.0 Oreo) for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)***

[![Device](https://img.shields.io/badge/Device-Xiaomi%20Redmi%20Note%203%20(kenzo%2Fkate)-FF6900?style=for-the-badge&logo=xiaomi&logoColor=white)](docs/FLASHING_GUIDE.md)
[![Android](https://img.shields.io/badge/Android-8.1.0%20Oreo-3DDC84?style=for-the-badge&logo=android&logoColor=white)](#)
[![Base](https://img.shields.io/badge/Base-ArrowOS%208.1%20OFFICIAL-0078D7?style=for-the-badge)](#)
[![Release](https://img.shields.io/badge/Download-v1.2.0%20(509.47%20MiB)-success?style=for-the-badge&logo=github)](https://github.com/slayergaming47786-cyber/kenzo-os-arrowos-8.1/releases/latest)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/slayergaming47786-cyber/kenzo-os-arrowos-8.1/validate.yml?branch=main&style=for-the-badge&label=CI%20Validation)](https://github.com/slayergaming47786-cyber/kenzo-os-arrowos-8.1/actions/workflows/validate.yml)

[**Download ROM ZIP**](https://github.com/slayergaming47786-cyber/kenzo-os-arrowos-8.1/releases/latest) · [**A-to-Z Architecture**](docs/ARCHITECTURE.md) · [**Debloat Manifest (60 Dirs)**](docs/DEBLOAT_LIST.md) · [**Flashing Guide**](docs/FLASHING_GUIDE.md) · [**Changelog**](CHANGELOG.md)

</div>

---

## Overview

**Kenzo OS** takes the rock-solid **ArrowOS 8.1 (`Arrow-v8.1-kenzo-OFFICIAL-20180901`)** foundation and transforms it into a fast, cool, stripped-down, Wi-Fi-first daily driver tailored specifically for the **3 GB RAM / 32 GB** Snapdragon 650 (`MSM8956`) Redmi Note 3.

Unlike typical debloat scripts that merely delete APKs during recovery install while keeping dead weight inside `system.new.dat.br`, **Kenzo OS physically rebuilds the raw `ext4` image (`debugfs -w` + `e2fsck` + `zerofree` -> Oreo `v4` `img2sdat` -> `brotli`)** — baking every config change, SELinux label, custom boot animation, and modern **Cromite SystemWebView 138** directly into `system.new.dat.br`.

---

## Build & Verified Device Highlights

| Specification | Detail |
|---|---|
| **Base ROM** | `Arrow-v8.1-kenzo-OFFICIAL-20180901.zip` (Android `8.1.0`, Security Patch `2018-08`) |
| **Target Hardware** | Xiaomi Redmi Note 3 (`kenzo` / `kate`) · Snapdragon 650 (`MSM8956`) · `3 GB / 32 GB` |
| **Release Archive** | `ArrowOS-8.1-kenzo-FINAL.zip` — **`534,215,497` bytes (`509.47 MiB`)** *(All-in-One Slim ROM + `Kenzo-OS Kernel v1.1` built into `boot.img`)* |
| **Release SHA-256** | `D46438A2862324786E15E8CFE517D76D21184611735ADEF9AB6377E9BF1BB3DC` |
| **Built-In Kernel** | **`3.10.108-Kenzo-OS-g40c466db`** (`Kenzo-OS Kernel v1.1` baked into ROM `boot.img` + standalone `12.54 MiB` AK3 ZIP) |
| **Web Engine** | **Cromite SystemWebView `138.0.7204.169`** (`arm64-v8a + armeabi-v7a`, `minSdk 26`, `targetSdk 35`) |
| **Purged Bloat** | **`60` directories** (`50` physically purged in `system.new.dat.br` + `10` OpenGApps setup bloat cleaned in `updater-script`) |
| **Boot Animation** | Custom `Cuts` animation (`600x600`, `35 fps`, `#000000` background, `142 KB`, `ZIP_STORED`) |
| **Verified Boot Time** | **`25.62s – 29.00s`** *(`Kenzo-OS Kernel v1.1` single-ZIP flash)* · `26.53s` *(`v1.0`)* · `28.11s` *(stock `boot.img`)* |
| **Verified Thermals & RAM** | **`26.2°C – 32.0°C`** cool idle/charging · **`1,009 – 1,268 MB`** usable free RAM + **`1,023 MB` `lz4` ZRAM** |
| **Stability Check** | **`0`** tunable SELinux `avc: denied` · **`0`** crashes · **`5 GHz` Wi-Fi (`433 Mbps`)** · **Power-button-only wake** |

---

## Everything Included (A-to-Z Breakdown)

### 1. Physical `system.new.dat.br` Debloat (`60` Directories Removed)
All `50` stock ROM/Qualcomm bloat directories (`~88.4 MiB` apps/libs/overlays + `124.7 MiB` obsolete WebView 67) are physically erased from the `ext4` image before sparse/Brotli compression:
- **Tier-1 Stock AOSP / Lineage Apps (`23`):** `Browser`, `Email`, `Phonograph`, `Simple-Gallery`, `messaging`, `OpenWnn`, `PicoTts`, `LiveWallpapersPicker`, `OmniJaws`, `PrintSpooler`, `BuiltInPrintService`, `PrintRecommendationService`, `BasicDreams`, `PhotoTable`, `EasterEgg`, `AntHalService`, `BluetoothMidiService`, `BookmarkProvider`, `CarrierDefaultApp`, `WAPPushManager`, `CallLogBackup`, `EmergencyInfo`, `stats`.
- **Tier-2 User-Approved Removals (`13`):** `Dialer`, `Contacts`, `CellBroadcastReceiver`, `Snap`, `DeskClock`, `StorageManager`, `Calendar`, `ManagedProvisioning`, `FM2`, `ExactCalculator`, `DownloadProviderUi`, `OneTimeInitializer`, `WallpaperBackup`.
- **Dark Mode Overlays (`5`):** `SystemDark`, `SettingsDark`, `DuiDark`, `GBoardDark`, `SysuiDarkTheme` *(light mode kept; **all `21` `*Accent` color overlays preserved**)*.
- **Wi-Fi-Only Telephony / CNE / DPM / IMS (`9`):** `QtiTelephonyService`, `CNEService`, `CarrierConfig`, `MmsService`, `dpmserviceapp`, `ims`, `imssettings`, `qcrilmsgtunnel`, `vendor/app/ims`.
- **OpenGApps Setup / TTS / Sync Bloat (`10`):** `GoogleTTS`, `GoogleFeedback`, `GoogleBackupTransport`, `GoogleContactsSyncAdapter`, `GoogleCalendarSyncAdapter`, `CarrierSetup`, `GoogleOneTimeInitializer`, `SetupWizard`, `GmsCoreSetupPrebuilt`, `GooglePartnerSetup` auto-cleaned post-`backuptool.sh` restore *(while preserving Play Store, GMS, and GSF)*.

> Full categorized table available in [`docs/DEBLOAT_LIST.md`](docs/DEBLOAT_LIST.md).

---

### 2. Modern Web Engine — Cromite SystemWebView `138.0.7204.169`
- Stock Android 8.1 WebView (`67.0.3396.87`, `2018`) breaks modern websites, OAuth flows, and TLS 1.3 endpoints.
- Baked dual-arch (`arm64-v8a` + `armeabi-v7a`, 4 KB-aligned `.so`) **Cromite SystemWebView `138.0.7204.169`** (`versionCode 720416901`, `minSdk 26`, `targetSdk 35`) directly into `/system/app/webview/webview.apk`.
- Verified live via `dumpsys webviewupdate`: `Valid package`, `relros: 2/2`, zero crashes. *(Newer Chromium `v139+` builds raised `minSdkVersion` to `29` and do not parse on Oreo SDK 27.)*

---

### 3. 3 GB RAM, `lz4` ZRAM, LMK & eMMC I/O Optimization
- **ZRAM Doubled & Upgraded (`vendor/etc/fstab.qcom`, `init.qcom.rc`):**
  - Expanded from `512 MB` -> **`1024 MB`** (`1073741824` bytes) and switched compressor from `lzo` to faster **`lz4`** before `swapon_all`.
- **Balanced 3 GB LMK & VM (`vendor/bin/init.qcom.post_boot.sh`, `etc/init/init.arrow.rc`, `build.prop`):**
  - `minfree`: `12288,16384,22528,32768,45056,65536` (`48 / 64 / 88 / 128 / 176 / 256 MB`)
  - `vmpressure_file_min=73728` & `vm.extra_free_kbytes=36864` (`u:r:init:s0`, headroom so `kswapd` uses `lz4` ZRAM before LMK kills cached apps)
  - `vm.swappiness=80` *(reduced from `100` to cut ZRAM compression CPU heat)*
  - `vm.vfs_cache_pressure=60` & `vm.dirty_background_ratio=10`
  - `ro.sys.fw.bg_apps_limit=12` *(tightened from `55`)*
- **Storage & ART Smoothness:**
  - `read_ahead_kb=256` on `mmcblk0`, `dm-0`, `dm-1` · `iostats=0` & `add_random=0` · `[bfq]` (`slice_idle=0`)
  - `pm.dexopt.install=speed-profile` & `pm.dexopt.bg-dexopt=speed-profile`

---

### 4. Cool Clocks, Zero-Denial Input Boost & Stepped Thermals
- **Lower Idle Floors (`init.qcom.post_boot.sh`):** Lowered idle `scaling_min_freq` from `691.2 / 883.2 MHz` down to **`400 MHz` (`400000`)** across both A53 (`cpu0–3`) and A72 (`cpu4–5`) clusters.
- **SELinux-Clean `40 ms` Input Boost (`etc/init/init.arrow.rc`):** Executes in `u:r:init:s0` on `sys.post_boot.parsed=1` to apply `input_boost_freq="0:1017600 4:998400"` & `input_boost_ms=40` with **`0` SELinux `avc: denied` log spam**.
- **Stepped Skin Thermal Cooling (`vendor/etc/thermal-engine.conf`):**
  - Smooth `xo_therm_buf` steps on GPU (`480 -> 432 -> 300 MHz`), A53 (`1190 -> 1017 MHz`), A72 (`1382 -> 1056 MHz`), keeping all `85°C` core caps, battery charging rules, and `VDD_RSTR_MONITOR` safety protections intact.

---

### 5. Idle Daemon Pruning & Wi-Fi Fixes
- **Disabled Idle Cellular Daemons:** Added `disabled` to `dpmd` (`dpmd.rc`), `cnd` + `dpmQmiMgr` (`init.qcom.rc`), and `imsqmidaemon` + `imsdatadaemon` cascade (`init.target.rc`), alongside `persist.cne.feature=0`, `persist.dpm.feature=0`, `persist.data.iwlan.enable=false`, VoLTE/IMS off, OTA/radio debug logs off, `ro.config.nocheckin=1`, and `wifi.supplicant_scan_interval=180`.
- **3-Minute Reboot Wi-Fi Hang Eliminated:** Retained `ro.use_data_netmgrd=true` & stock `qmuxd` QMI initialization (required by WCN3680B `wcnss_service` on `kenzo` to bring up Wi-Fi immediately on boot).
- **WCNSS Driver Stability (`WCNSS_qcom_cfg.ini`):** `gEnableBmps=0` (prevents weak-signal `-75..-82 dBm` Wi-Fi drops), `gChannelBondingMode24GHz=0`, `gChannelBondingMode5GHz=1`, `gEnableMgmtLogging=0`.

---

### 6. Custom Boot Animation & Slim Offline Build Pipeline
- **Boot Animation:** Custom `Cuts` (`600x600`, `35 fps`, `#000000`, `142 KB`, uncompressed `ZIP_STORED`) at [`configs/system/media/bootanimation.zip`](configs/system/media/bootanimation.zip).
- **WSL1 Build Pipeline (`scripts/`):** Reproducible user-space image modifier & verification pipeline (`build_slim_sys.py` -> `pack_sdat.py` -> `build_slim_zip.py`) producing verified bit-for-bit `system.new.dat.br` without kernel loop mounts.

---

### 7. Pre-Baked `Kenzo-OS` Kernel v1.1 (`3.10.108-Kenzo-OS`)
- **Zero-Bug Stability-First Kernel ([`kernel/README.md`](kernel/README.md)):** Built from `ArrowOS-Devices/android_kernel_xiaomi_msm8956` (`arrow-8.x` @ `684a9611`) with AOSP `aarch64-linux-android-4.9` and **pre-baked directly into `ArrowOS-8.1-kenzo-FINAL.zip`'s `boot.img`** — flashing this single ROM ZIP installs both the slim ROM and custom kernel in one step:
  - **`-O2` Speed Optimization + `crypto/` `-O3`:** Replaces `-Os` for snappier scheduling, UI rendering, and hardware crypto throughput.
  - **Power-Button-Only Sleep Wake & Screen-On FP (`v1.1`):** Disabled `# CONFIG_WAKE_GESTURES` (forcing `ft5x06_ts` full hardware rail power-off on suspend), removed Goodix `enable_irq_wake()`, gated `gf_irq()` on `!gf.fb_black` (unlocks normally after Power button turns screen ON), and downgraded `gf_suspend_test` / `gf_resume_test` `KERN_ERR` noise to `pr_debug`.
  - **Networking & VPN:** `TCP Westwood+` default congestion control, `MSG_FASTOPEN` (`tcp_fastopen = 1`), and upgraded **`WireGuard v1.0.20220627`** (`CONFIG_WIREGUARD=y`).
  - **Efficiency & Cleanliness:** `CONFIG_WQ_POWER_EFFICIENT_DEFAULT=y`, `LZ4` / `LZ4HC` crypto enabled, `CORESIGHT` disabled, `evdev` `kvfree` fix, `uid_sys_stats` overflow fix, `sched/rt` rq lock fix, and `10` `dmesg` spam cuts.
  - **Standalone Kernel ZIP (`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`):** Also published separately (`AnyKernel3`) for users who only want to upgrade the kernel on an existing ArrowOS 8.1 setup without overwriting Magisk.

> Deep-dive subsystem diffs & metrics documented in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and [`kernel/README.md`](kernel/README.md).

---

## Repository Structure

```text
kenzo-os-arrowos-8.1/
├── .github/
│   ├── ISSUE_TEMPLATE/         # Bug & enhancement report templates
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/validate.yml  # CI check: Python syntax, JSON manifest & LF line endings
├── configs/
│   ├── debloat_list.json       # Machine-readable list of all 60 purged directories
│   └── system/                 # Tracked system/vendor overlay configs + Cuts bootanimation.zip
├── docs/
│   ├── ARCHITECTURE.md         # Full A-to-Z technical reference & live telemetry
│   ├── DEBLOAT_LIST.md         # Categorized table of purged vs preserved APKs
│   └── FLASHING_GUIDE.md       # Clean flash, dirty flash, GApps/Magisk, Kernel & tweaks
├── kernel/
│   ├── anykernel3/anykernel.sh # Magisk-preserving AnyKernel3 flash configuration
│   ├── patches/                # 22 clean git format-patch commits over ArrowOS 8.x base
│   ├── build_kenzo_kernel.sh   # Reproducible Linux / WSL1 kernel build script
│   ├── lineageos_kenzo_defconfig
│   ├── pack_ak3.py             # Clean AnyKernel3 ZIP packager & verifier
│   └── README.md               # Kernel architecture, verified benchmarks & credits
├── scripts/
│   ├── build_slim_sys.py       # debugfs -w + e2fsck + zerofree physical image trimmer
│   ├── pack_sdat.py            # Sparse DONT_CARE -> Oreo v4 img2sdat -> brotli + SHA256 verifier
│   ├── build_slim_zip.py       # Flashable TWRP ROM ZIP packager
│   ├── sdat2img.py             # Android sparse data image unpacker
│   └── img2sdat/               # Oreo v4 sparse-to-dat converter (xpirt/img2sdat)
├── CHANGELOG.md                # Full v1 -> patch-v9 -> v1.2.0 + kernel-v1.1 release history
├── LICENSE                     # Apache License 2.0
└── README.md
```

---

## Quick Flashing Guide

### Download
Grab verified releases from **[GitHub Releases](https://github.com/slayergaming47786-cyber/kenzo-os-arrowos-8.1/releases)**:
- **All-in-One ROM (`v1.2.0`, Kernel v1.1 Included):** `ArrowOS-8.1-kenzo-FINAL.zip` (`509.47 MiB`) + `.sha256`
- **Standalone Kernel (`kernel-v1.1`, for existing ArrowOS 8.1 users only):** `Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip` (`12.54 MiB`) + `.sha256`

### Clean Flash (New Device / Fresh Setup)
1. Boot into **TWRP Recovery** (`Vol Up + Power`) and backup `Boot + System + Data`.
2. **Wipe -> Advanced Wipe:** `Dalvik / ART Cache`, `System`, `Data`, `Cache`.
3. **Install:**
   1. `ArrowOS-8.1-kenzo-FINAL.zip` *(installs both the slim ROM and `Kenzo-OS Kernel v1.1` automatically)*
   2. *(Optional)* **OpenGApps ARM64 8.1 Pico**
   3. *(Optional)* **Magisk ZIP**
4. **Reboot System**!

### Dirty Flash / Kernel-Only Flash
- **Dirty Flash ROM (`v1.2.0`):** Decrypt `/data` in TWRP and flash **`ArrowOS-8.1-kenzo-FINAL.zip`** — `addon.d` auto-restores OpenGApps and `Magisk 30.7` over the new `Kenzo-OS Kernel v1.1` `boot.img` in a single flash!
- **Kernel-Only Update (Existing ArrowOS 8.1 / older Kenzo OS):** Flash **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** in TWRP and reboot — AnyKernel3 keeps `Magisk 30.7` and `/data` untouched.

> Full step-by-step instructions, optional `/data` Doze/animation/ART tweaks, and source rebuild instructions are in [`docs/FLASHING_GUIDE.md`](docs/FLASHING_GUIDE.md).

---

## Credits & Acknowledgments

- **[ArrowOS Team](https://arrowos.net/)** — Base Android 8.1 Oreo ROM, device trees & upstream `msm8956` kernel (`ArrowOS-Devices/android_kernel_xiaomi_msm8956`)
- **[LineageOS](https://github.com/LineageOS)** — `msm8956` kernel base & `lineageos_kenzo_defconfig` foundation
- **Adarsh-MR & upstream CAF/8956 contributors** — Category-A scheduler, TCP `MSG_FASTOPEN`, `uid_sys_stats`, and `dmesg` cleanup fixes
- **[Jason A. Donenfeld (`zx2c4` / WireGuard)](https://www.wireguard.com/)** — `wireguard-linux-compat v1.0.20220627`
- **[`osm0sis`](https://github.com/osm0sis/AnyKernel3)** — `AnyKernel3` Magisk-preserving boot image flasher
- **[Lord Boeffla](https://github.com/andip71), `arter97`, `savoca`, & `flar2`** — `boeffla_wakelock_blocker`, `adreno_idler`, `KCAL`, `sound_control`, and `wake_gestures` in the base tree
- **[Cromite (`uazo`)](https://github.com/uazo/cromite)** — Privacy-hardened Android SystemWebView `138.0.7204.169`
- **[xpirt](https://github.com/xpirt/img2sdat)** — `img2sdat` & `sdat2img` sparse data conversion tools
- **[topjohnwu](https://github.com/topjohnwu/Magisk)** — Magisk `30.7` root & `addon.d` survival framework
- **[OpenGApps](https://opengapps.org/)** — Minimal `arm64` 8.1 Pico package base

Maintained by **[@slayergaming47786-cyber](https://github.com/slayergaming47786-cyber)**.
