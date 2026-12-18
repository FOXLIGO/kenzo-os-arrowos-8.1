# Changelog — Kenzo OS (ArrowOS 8.1)

All notable releases, incremental tuning patches, bug fixes, custom kernel builds, and final slim image builds for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)**.

---

## v1.2.0 — All-in-One ROM + Baked Kenzo-OS Kernel v1.1 (`ArrowOS-8.1-kenzo-FINAL.zip`) · 2026-12-19

**All-in-One ROM Archive:** `ArrowOS-8.1-kenzo-FINAL.zip` (`534,215,497` bytes / `509.47 MiB`) · SHA-256 `D46438A2862324786E15E8CFE517D76D21184611735ADEF9AB6377E9BF1BB3DC`  
**Standalone Kernel Archive:** `Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip` (`13,148,064` bytes / `12.54 MiB`) · SHA-256 `FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D`

### Highlights
- **Single-ZIP All-in-One Flash (`scripts/build_slim_zip.py --boot-img`):**
  - Replaced the untouched stock `boot.img` inside `ArrowOS-8.1-kenzo-FINAL.zip` with `boot_kenzo_v1_1.img` (`11,943,936` bytes, clean stock ramdisk + `Kenzo-OS Kernel v1.1` `Image.gz-dtb`, `KERNEL_SZ=10243829`, `KERNEL_DTB_SZ=253861`).
  - Flashing **`ArrowOS-8.1-kenzo-FINAL.zip`** alone now installs **both** the tuned `v1.1.0` slim `/system` (`system.new.dat.br`) and **`3.10.108-Kenzo-OS-g40c466db`** (`Kenzo-OS Kernel v1.1`) in a single TWRP flash.
- **Verified Single-ZIP Flash Live on `efb4e900`:**
  - TWRP `twrp install /sdcard/ArrowOS-8.1-kenzo-FINAL.zip`: `RC=0` (`90s`), automatically restored `70-gapps.sh` + `99-magisk.sh` (`Magisk 30.7` auto-patched `boot.img` in-place).
  - Cold boot `29.00s`, `3.10.108-Kenzo-OS-g40c466db #2 SMP PREEMPT`, `Magisk 30.7:MAGISKSU`, Cromite WebView `138.0.7204.169`, `extra_free_kbytes=36864`, LMK `minfree=12288..65536`, `1,023 MB` ZRAM, `westwood` + `WireGuard 1.0.20220627`, `5 GHz` Wi-Fi (`433 Mbps`, `-43 dBm`), `/sys/android_touch` absent, Goodix `fb_black` gate + `ft5x06_power_on` verified, `26.7°C`, `0` crashes, `0` tunable `avc: denied`.

---

## v1.1.0 & kernel-v1.1 — Deep-Sleep, ZRAM & Power-Button-Only Wake Update · 2026-12-19

**ROM Archive:** `ArrowOS-8.1-kenzo-FINAL.zip` (`533,225,921` bytes / `508.52 MiB`) · SHA-256 `9317BE16F83798FF4D1A1630C1A35368CB8EB83D742E9A94BF9B955584534D14`  
**Kernel Archive:** `Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip` (`13,148,064` bytes / `12.54 MiB`) · SHA-256 `FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D`

### Highlights (`patch-v9` + `Kenzo-OS Kernel v1.1`)
- **Power-Button-Only Screen Wake & Screen-On Fingerprint (`Kernel v1.1`):**
  - Disabled `CONFIG_WAKE_GESTURES` (`ft5x06_ts.c` loop var build fix `40c466db` + `defconfig` `# CONFIG_WAKE_GESTURES is not set`), forcing `ft5x06_ts_suspend()` to cleanly disable touch IRQ, enter `FT_PMODE_HIBERNATE`, and shut down touch power rails (`ft5x06_power_on`) whenever the display is off.
  - Updated `drivers/input/fingerprint/goodix/gf_spi.c` (`da681e3d`): removed `enable_irq_wake(gf_dev->irq)` so accidental pocket/finger touches never wake the phone from deep sleep, gated `gf_irq()` on `!gf.fb_black` so Goodix unlocks only after the Power button wakes the screen (`FB_BLANK_UNBLANK`), and downgraded `gf_suspend_test` / `gf_resume_test` `KERN_ERR` noise to `pr_debug`.
- **LMK / `kswapd` Reclaim Headroom (`init.qcom.post_boot.sh` & `init.arrow.rc`):**
  - Rebalanced 3 GB LMK `minfree` (`12288,16384,22528,32768,45056,65536` / `48..256 MB`, `vmpressure_file_min=73728`) paired with `vm.extra_free_kbytes=36864` (`u:r:init:s0`, `0` SELinux denials) so `kswapd` activates `lz4` ZRAM reclaim before LMK kills cached apps.
  - Silenced `persist.vendor.qti.telephony.vt_cam_interface=0`, `persist.radio.VT_ENABLE=0`, `persist.radio.VT_HYBRID_ENABLE=0`, `persist.dbg.wfc_avail_ovr=0`, and `net.lte.ims.data.enabled=false` in `build.prop`.
- **Verified Live Results (`efb4e900`):** Cold boot **`25.62s`**, battery **`26.2°C – 27.2°C`**, `0.00%` jank (`57/57` frames), `0` tunable `avc: denied`, `Magisk 30.7` auto-preserved.

---

## kernel-v1.0 — Kenzo-OS Custom Kernel (`Kenzo-OS-Kernel-v1.0-kenzo-AK3.zip`) · 2026-12-18

**Artifact:** `Kenzo-OS-Kernel-v1.0-kenzo-AK3.zip` (`13,153,425` bytes / `12.54 MiB`)  
**SHA-256:** `43AA0471BC697A6FD9DC4B606584E296C0B023491188662BAD3774D46E640557`

### Highlights
- **Upstream Base:** `ArrowOS-Devices/android_kernel_xiaomi_msm8956` (`arrow-8.x` @ `684a9611`), compiled with AOSP `aarch64-linux-android-4.9` (`Foxligo@Kenzo-OS #1`, zero warnings).
- **Category-A Upgrades (`0` bugs, normal PMIC charging):**
  - `-O2` kernel-wide speed optimization (`# CONFIG_CC_OPTIMIZE_FOR_SIZE is not set`) + `Makefile` `-Wmaybe-uninitialized` guard + `crypto/` `-O3`.
  - `TCP Westwood+` default (`westwood reno cubic`) + `MSG_FASTOPEN` (`tcp_fastopen = 1`).
  - Upgraded **WireGuard `v1.0.20220627`** (`CONFIG_WIREGUARD=y`).
  - `CONFIG_WQ_POWER_EFFICIENT_DEFAULT=y`, `LZ4`/`LZ4HC` crypto + compress enabled, `CORESIGHT` disabled, `evdev` `kvfree` fix, `uid_sys_stats` negative delta overflow fix, `sched/rt` rq lock contention fix, and `10` `dmesg` spam cuts.
- **AnyKernel3 (`split_boot` + `flash_boot`):** Flashed cleanly on `efb4e900` (`RC=0`, `13s`), automatically preserving existing `Magisk 30.7` ramdisk (`1,867,186` bytes), cutting cold boot to **`26.53s`**, holding **`26.7°C – 27.2°C`** while USB charging, `0` crashes, `41/41` sensors, `5 GHz` Wi-Fi (`433 Mbps`), Goodix fingerprint, and Bluetooth verified.

---

## v1.0.0 — Final Slim Baked Release (`ArrowOS-8.1-kenzo-FINAL.zip`) · 2026-12-18

**Artifact:** `ArrowOS-8.1-kenzo-FINAL.zip` (`536,139,796` bytes / `511.30 MiB`)  
**SHA-256:** `56B0A8DF721A405E022EC3EB331CC0720EBA4239201F2F2C42D1EC793557D3B9`

### Highlights
- **Physically Trimmed & Baked `system.new.dat.br`:**
  - Switched from runtime `custom_mod/` overlay extraction (`608.00 MiB`) to physically rebuilding `system.img` -> Oreo `v4` `system.new.dat.br` (`524,507,912` bytes via `brotli -q 6`), cutting ZIP size by **`-96.70 MiB`** even with dual-arch Cromite SystemWebView 138 (`275.4 MB`) baked in.
  - Permanently purged all `50` stock bloat directories (`60` files/symlinks, `62` directories) via `debugfs -w` + `e2fsck -f -y` (`3907/163840 files`, `0.0% non-contiguous`) + `zerofree` (`310,014` free blocks zeroed) + `DONT_CARE` sparse encoding (`erase` chunks).
  - Restored exact original `uid`, `gid` (`0:2000` on `init.qcom.post_boot.sh`), `mode` (`0600` on `build.prop`), and `security.selinux` extended attributes across all `11` modified `/system` files.
  - Verified bit-for-bit `sdat2img.py` round-trip SHA-256 match and live TWRP dirty-flash (`RC=0`, `90s`, `70-gapps.sh` & `Magisk 30.7 addon.d` preserved, cold boot `28.1s`).
- **Clean Updater Script:** Retains `backuptool.sh` (`addon.d` backup/restore for GApps/Magisk), cleans `10` OpenGApps setup/sync/TTS directories if restored on dirty flash, and flashes untouched stock `boot.img` (`10,956,800` bytes).

---

## Development History (`v1` – `patch-v8`)

### `patch-v8` — Zero-Denial Boot Application of CPU Input Boost & VM Tunables
- **`/system/etc/init/init.arrow.rc`:** Added `on property:sys.post_boot.parsed=1` running in `u:r:init:s0` domain to set `/sys/module/cpu_boost/parameters/input_boost_freq` (`"0:1017600 4:998400"`) and `input_boost_ms` (`40`), eliminating `qti_init_shell` SELinux denials (`0` tunable `avc: denied` on boot).
- **`/system/vendor/bin/init.qcom.post_boot.sh`:** Removed SELinux-denied `dirty_ratio` and `cpu_boost` writes from `qti_init_shell`; kept `vm.dirty_background_ratio=10`.

### `patch-v7` — Performance, I/O Smoothness, IMS Shutdown & OpenGApps Debloat
- **`/system/vendor/bin/init.qcom.post_boot.sh` & `/system/build.prop`:**
  - Set `read_ahead_kb=256` on `mmcblk0`, `dm-0`, and `dm-1`; disabled block `iostats=0` and `add_random=0` (`mmcblk0`, `dm-0`, `dm-1`, `zram0`); set `vm.vfs_cache_pressure=60`.
  - Added `pm.dexopt.install=speed-profile` and `pm.dexopt.bg-dexopt=speed-profile`.
- **`/system/vendor/etc/init/hw/init.target.rc`:** Added `disabled` to `service imsqmidaemon`, stopping both `imsqmidaemon` and `imsdatadaemon`.
- **OpenGApps Setup Debloat (`+10` directories, `60` total):** Purged `GoogleTTS`, `GoogleFeedback`, `GoogleBackupTransport`, `GoogleContactsSyncAdapter`, `GoogleCalendarSyncAdapter`, `CarrierSetup`, `GoogleOneTimeInitializer`, `SetupWizard`, `GmsCoreSetupPrebuilt`, and `GooglePartnerSetup` (keeping `Phonesky`, `PrebuiltGmsCorePix`, `GoogleServicesFramework`, `GooglePackageInstaller`, `ConfigUpdater`, `GoogleExtServices`, and `GoogleExtShared`).

### `patch-v6` — Cromite SystemWebView 138 & CNE/DPM Daemon Removal
- **`/system/app/webview/webview.apk`:** Upgraded stock Android 8.1 WebView (`67.0.3396.87`, `130.8 MB`) to **Cromite SystemWebView `138.0.7204.169`** (`versionCode=720416901`, `minSdk=26`, `targetSdk=35`, dual-arch `arm64-v8a` + `armeabi-v7a`, 4 KB-aligned).
- **Telephony / CNE / DPM / IMS Debloat (`+9` ROM directories, `50` ROM bloat total):** Purged `app/QtiTelephonyService`, `priv-app/CNEService`, `priv-app/CarrierConfig`, `priv-app/MmsService`, `priv-app/dpmserviceapp`, `priv-app/ims`, `priv-app/imssettings`, `priv-app/qcrilmsgtunnel`, and `vendor/app/ims`.
- **Native Daemon Shutdown:** Added `disabled` to `service dpmd` (`/system/etc/init/dpmd.rc`) plus `service cnd` and `service dpmQmiMgr` (`/system/vendor/etc/init/hw/init.qcom.rc`); disabled `persist.dpm.feature=0`, `persist.data.iwlan.enable=false`, and VoLTE/IMS/SIM power-down flags in `build.prop`.

### `patch-v5` — Custom Boot Animation (`Cuts`)
- **`/system/media/bootanimation.zip`:** Replaced stock ArrowOS boot animation (`3.77 MiB`) with `Cuts` (`142,157` bytes, `600x600`, `35 fps`, `p 0 0 part0`, pure black `#000000` background, Unix LF `desc.txt`, uncompressed `ZIP_STORED`).

### `patch-v4` — 3-Minute Post-Reboot Wi-Fi Delay Fix
- **Root Cause Fix:** Removed `ro.radio.noril=1` and `ro.use_data_netmgrd=false` (restored `ro.use_data_netmgrd=true` and stock `init.arrow.rc` RIL/QMI flow). Stopping `netmgrd`/QMI on `kenzo` caused a 3-minute delay initializing `wcnss`/Wi-Fi after reboot; keeping stock QMI initialization eliminated the hang completely while keeping telephony/IMS bloat APKs and CNE/DPM daemons disabled.

### `v3` — QMI `qmuxd` Wi-Fi Fix
- Removed `stop qmuxd` from `init.arrow.rc` because `wcnss_service` requires `qmuxd` over QMI to power up Wi-Fi firmware (`WCN3680B`).

### `v2` — Tighter Background RAM & ZRAM Compression Tuning
- Set `ro.sys.fw.bg_apps_limit=12` (down from `32` in `v1` and `55` stock) and `persist.cne.feature=0`.
- Tightened 3 GB LMK `minfree` to `18432,24576,32768,49152,73728,102400` (`72 / 96 / 128 / 192 / 288 / 400 MB`), `vmpressure_file_min=110592`, and `vm.swappiness=80` (down from `100`).

### `v1` — Initial Debloat, ZRAM, Wi-Fi & Thermal Baseline
- Applied initial `41` ROM debloat removals (`23` Tier-1 + `13` Tier-2 + `5` Dark Mode overlays, retaining all `21` `*Accent` overlays and core IME/launcher/providers).
- Expanded ZRAM `512 MB` -> `1024 MB` (`fstab.qcom`) with `lz4` compression (`init.qcom.rc`).
- Lowered idle `scaling_min_freq` from `691.2 / 883.2 MHz` to `400 MHz` on A53 & A72 clusters while retaining `interactive` governor & `[bfq]` (`slice_idle=0`).
- Tuned `WCNSS_qcom_cfg.ini` (`gEnableBmps=0`, `gChannelBondingMode24GHz=0`, `gChannelBondingMode5GHz=1`, `gEnableMgmtLogging=0`) and smoothed `xo_therm_buf` thermal skin throttling in `thermal-engine.conf`.
