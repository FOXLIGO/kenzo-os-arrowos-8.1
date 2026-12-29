# Changelog — Kenzo OS (ArrowOS 8.1)

All notable releases, incremental tuning patches, bug fixes, custom kernel builds, and final slim image builds for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)**.

---

## v2.0.2 & kernel-v2.2-sukisu-ovl — Offline Charging Fix, One UI 9 Charger, Panic Fixes & Runtime Tuning · 2026-12-30
- **ROM Archive (`Latest`):** `KenzoOS-v2.0.2-FINAL.zip` (`519,604,456` B / `495.53 MiB`) · SHA-256 `A72D062ACAE1B67844761D10114DB8E9D0FAB993571053D8C05977709ECEFFCC`
- **Kernel Archive:** `Kenzo-OS-Kernel-v2.2-sukisu-ovl-oneui9.zip` (`13,181,219` B / `12.57 MiB`) · SHA-256 `48D40A2B9B3C80F615ACB378013A8BF50AA4B66B9EB7CC569A795321BA6060B7`
- **Clean Non-`-dirty` Kernel v2.2 (`3.10.108-Kenzo-OS-g14f6c572`, tag `kenzo-os-v2.2` on `FOXLIGO/android_kernel_xiaomi_msm8956`):**
  - **Offline Charging Fix (`qpnp-power-on.c` + `fs/proc/cmdline.c`):** Detects cold USB/PON1 boot without KPD power key and appends `androidboot.mode=charger` safely (0% brick risk, `aboot` untouched).
  - **`sound_control` NULL Guards (`sound/soc/codecs/wcd9335.c`):** Added `!sound_control_codec_ptr` guards to all 6 `headphone`/`mic`/`speaker` `show`/`store` handlers.
  - **Screen-Off Panic Fix (`drivers/leds/trigger/ledtrig-backlight.c`):** Guarded `fb_event->data` NULL dereference on `FB_EVENT_SUSPEND`.
- **Master `boot.img` (One UI 9 HD Offline Charger Ramdisk):**
  - Row-interleaved `720x2200` `battery_scale.png` (`P`, `Frames=10`), `battery_fail.png`, 2x-height `font_percent.png` (8-bit `L`), `animation.txt` (LF), and AOSP `/sbin/charger`.
- **Baked Runtime Scripts (`configs/scripts/` → `/data/adb/service.d/`, `0755`, LF):**
  - `kenzo_tune.sh` (Snapdragon 650 cool `interactive` governor idling at `400 MHz`, LZ4 ZRAM `swappiness=70` / `page-cluster=0` / `vfs_cache_pressure=100` / `dirty_background_ratio=5`, `westwood` TCP, guarded `default_qdisc`, Boeffla wakelock blocklist, KCAL, Sound Control), `kenzo_doze.sh`, `kenzo_gpu.sh`.

---

## v2.0.1 — Final All-in-One Wrap-Up (`KenzoOS-v2.0.1-FINAL.zip` + Baked `Kernel v2.1`) · 2026-12-23
- **ROM Archive (`Latest`):** `KenzoOS-v2.0.1-FINAL.zip` (`519,253,129` B / `495.20 MiB`) · SHA-256 `CE80DBBB52E170CE733438773EB99E18A68AEA2CE9FF7EF6D1DAB27769D6F8D3`
- **Built-In Kernel:** `Kenzo-OS Kernel v2.1` (`boot_v2_1.img`, `12,011,520` B, SHA-256 `04DDADD81B18A5B012536E0130E3C683BDBA88065E157BDA052B5E5FBBBBB09F`) — includes **`CONFIG_NET_SCH_FQ_CODEL=y`** and **4-line native Android `8.1` `rules.c` fix**.
- **Live Verified (`efb4e900`):** `63s` TWRP dirty flash (`RC=0`), **`31.7s` cold boot**, `KenzoOS-v2.0.1-8.1.0-OPM6.171019.030.H1`, `Enforcing`, `FQ_CODEL` + `OverlayFS` active, `0` crashes.

---

## kernel-v2.1-sukisu-ovl — Native Android 8.1 `rules.c` Fix, `FQ_CODEL` & Public Kernel Repo · 2026-12-21
- **Kernel Archive:** `Kenzo-OS-Kernel-v2.1-SukiSU-OVL-kenzo-AK3.zip` (`13,215,250` B / `12.60 MiB`) · SHA-256 `58C108A5793776DE0077737BBAC2602A8BCF684059257FD04A4AE8DFE16FBAF1`
- **Public Kernel Source Repo:** https://github.com/FOXLIGO/android_kernel_xiaomi_msm8956 (`kenzo-os`, `kenzo-os-sukisu-ovl`, `kenzo-os-v2.1`)
- **Added:** 4-line native Android `8.1` `rules.c` fix (`init -> adb_data_file lnk_file`, `init -> kernel security check_context`, `toolbox -> init fifo_file { read write getattr }`) + **`CONFIG_NET_SCH_FQ_CODEL=y`** (low-latency Wi-Fi AQM; skipped force-porting `tcp_bbr.c` due to missing `sch_fq` in `3.10`).
- **Live Verification (`efb4e900`):** `8s` AK3 flash (`RC=0`), **`35s` cold boot**, `Enforcing`, `getprop_avc=0`, `resetprop_avc=0`, `check_context_avc=0`, `CONFIG_NET_SCH_FQ_CODEL=y`, `OverlayFS` AdBlock (`googleads` refused), `google.com`/`github.com`/`letsencrypt` TLS `200`, `YouTube RVX` mounted, `0` crashes.

---

## v2.0.0 & kernel-v2.0-sukisu-ovl — Rebrand, Modern CA/Emoji/IME, SukiSU-Nova v3.0.0 & Linux 4.0 OverlayFS · 2026-12-21

- **ROM Archive:** `KenzoOS-v2.0-FINAL.zip` (`519,152,376` B / `495.10 MiB`) · SHA-256 `B8264E7F0B476F3437DC4B04F02949363A804CFCB8F4C06610A0597BE6751AD7`
- **Kernel Archive (SukiSU + OverlayFS):** `Kenzo-OS-Kernel-v2.0-SukiSU-OVL-kenzo-AK3.zip` (`13,212,303` B / `12.60 MiB`) · SHA-256 `B87C58003248B84C9DFAF101E79B6400826BDBD5640C5FDB3F3C417FBE7F45E1`
- **Kernel Archive (Without SukiSU / Magisk-safe):** `Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip` (`13,148,064` B / `12.54 MiB`) · SHA-256 `FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D`
- **Companion APK (install in `/data/app`):** `SukiSU_Nova_v3.0.0_kenzo.apk` (`12,524,543` B) · SHA-256 `E76AE8006034103162BF854151D5C891AAA8B39ACDF127FEBADB5AC05DC09107`
- **SukiSU Metamodule:** `Kenzo-OverlayFS-Metamodule-v1.0.zip` (`1,928` B, includes 4 minimal `sepolicy.rule` lines allowing `init -> ksu` transition for Android `8.1` boot scripts) · SHA-256 `AC1B54D5E4DB2088CAD1A249D38075D50020D7B3BA60A086E252D4FF1EF539BD`
- **Optional Boot Logo:** `splash_kenzo_os.img` (`11,534,336` B) · SHA-256 `D3E19BACBE5D56F87178A02AC45582135ABBCD75BEE60D6BA80C8044F8596DD5`

### Highlights
- **Phase A (`patch-v10` baked):** Rebranded `build.prop` (`KenzoOS-v2.0-8.1.0-OPM6.171019.030.H1`, `kenzo_os`), `adreno_idler_active=N` in `init.arrow.rc`, **`113` Mozilla root CA certs** (`ISRG Root X1`/`X2`), **`tzdata2026e`** + `tzlookup.xml`, **`NotoColorEmoji.ttf` `v2.047`** (`10 MB`), pruned `fonts.xml` (`64` families / `63` rare+CJK fonts removed, `4` Devanagari kept, `110` total), deleted `/system/usr/share/vim` & `/system/xbin/vim` (`patch-v12`), `17` unused accents (`Black`/`Blue`/`Teal`/`White` kept), `97` ringtones (`5` kept), `70` notifications (`5` kept), and `19` alarms (`4` kept).
- **Phase B (`patch-v11` baked):** Rebranded `Settings.apk` (`KENZO OS` header + `33` string files, AOSP `platform` key), replaced `LatinIME` (`36.8 MB`) with **`HeliBoard v4.2`** (`/system/app/HeliBoard/` + `arm64` libs), kept `Trebuchet` & `Cromite WebView 138.0.7204.169`.
- **Phase C (`Kernel v2.0` baked):** `SukiSU-Ultra` `builtin` (`v3.0.0-4bec532d@builtin`, `KSU_VERSION=30201`, `uapi: 6`), patched `default.prop` (`KenzoOS-v2.0`), Android `8.1`-patched `SukiSU_Nova_v3.0.0_kenzo.apk` (5 unguarded API 29 `Window.set*ContrastEnforced` calls fixed), and backported mainline **Linux `v4.0` `fs/overlayfs/`** + `CONFIG_TMPFS_XATTR=y` (all 4 torture tests passed, fixed `v1` `vfs_rename2+0x2c` NULL deref on `RENAME_EXCHANGE` caught via `ramoops`).
- **Additional Fixes & Verification:** Added `delete("/system/addon.d/99-magisk.sh");` in `updater-script`, resolved GMS Phenotype `device_idle_constants` truncation (`kenzo_doze.sh`), cleaned `sepolicy.rule` (`Zygisk Next 1.5.3` `nsfs` note harmless on `3.10`), built `Kenzo-OverlayFS-Metamodule-v1.0.zip` for `/system` module mounts (`hosts` `91,982`-line AdBlock live). Verified live on `efb4e900`: **`37s` cold boot**, **`Enforcing`**, **`0` crashes**, `Play Store`/`GMS`/`GSF` restored via `70-gapps.sh` (harmless empty symlink-only `/system/app/LatinIME/lib64/arm64/` dir left behind, no APK). User testing passed!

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
