# Technical Architecture & A-to-Z Modifications (Kenzo OS v2.0)

This document breaks down every system, vendor, prop, init, thermal, WebView, security, UI, root, OverlayFS, and image-repack modification built into **Kenzo OS v2.0 (ArrowOS 8.1 Slim Edition)**, backed by live telemetry on **Xiaomi Redmi Note 3 (`kenzo`, Snapdragon 650 MSM8956, 3 GB RAM / 32 GB eMMC)**.

---

## 1. Memory, ZRAM (`lz4`), LMK & Block I/O Tuning

Target hardware has `3 GB` (`~2836 MiB` usable) RAM. Stock Oreo defaults kept `55` background processes cached, paired with `512 MB` slow ZRAM and `swappiness=100`.

### Changes Applied
- **`configs/system/vendor/etc/fstab.qcom`:** ZRAM capacity doubled from `512 MB` to **`1024 MB` (`1073741824` bytes)**.
- **`configs/system/vendor/etc/init/hw/init.qcom.rc`:** Switched ZRAM compressor from `lzo` to **`lz4`** before `swapon_all`.
- **`configs/system/vendor/bin/init.qcom.post_boot.sh` & `etc/init/init.arrow.rc`:**
  - `minfree`: `12288,16384,22528,32768,45056,65536` pages (`48 / 64 / 88 / 128 / 176 / 256 MB`)
  - `vmpressure_file_min=73728` (`288 MB`) & `vm.extra_free_kbytes=36864` (`144 MB` headroom via `init` on `sys.post_boot.parsed=1`)
  - `vm.swappiness=80`, `vm.vfs_cache_pressure=60`, `vm.dirty_background_ratio=10` (`vm.dirty_ratio=20` kept at default)
  - `read_ahead_kb=256`, `iostats=0`, `add_random=0`, `[bfq]` (`slice_idle=0`)
- **`configs/system/build.prop`:**
  - `ro.sys.fw.bg_apps_limit=12`, `pm.dexopt.install=speed-profile`, `pm.dexopt.bg-dexopt=speed-profile`

---

## 2. CPU Idle Clocks, GPU Idle, Zero-Denial Input Boost & Thermals

Snapdragon 650 (`MSM8956`) pairs 4x **Cortex-A53** (`cpu0–3`, up to `1.40 GHz`) with 2x **Cortex-A72** (`cpu4–5`, up to `1.80 GHz`) and an **Adreno 510** GPU.

- **Lowered Idle Floor:** `scaling_min_freq` lowered to **`400 MHz`** on both A53 (`cpu0`) and A72 (`cpu4`) with `interactive` governor.
- **SELinux-Clean `40 ms` Input Boost (`etc/init/init.arrow.rc`):** Applied in `u:r:init:s0` on `sys.post_boot.parsed=1` (`input_boost_freq="0:1017600 4:998400"`, `input_boost_ms=40`).
- **GPU Idle (`v2.0`):** `write /sys/module/adreno_idler/parameters/adreno_idler_active N` baked into `init.arrow.rc` (`u:r:init:s0`) for smoother Adreno 510 frame pacing without overheating.
- **Progressive Skin Thermal Curve (`vendor/etc/thermal-engine.conf`):** Smooth `xo_therm_buf` steps on GPU (`480 -> 432 -> 300 MHz`), A53 (`1190 -> 1017 MHz`), and A72 (`1382 -> 1056 MHz`), keeping all `85°C` SoC caps, battery charging limits, and `VDD_RSTR_MONITOR` intact.

---

## 3. Wi-Fi-Only Service Pruning & Fast-Boot QMI Discovery

- Disabled idle cellular daemons: `dpmd` (`dpmd.rc`), `cnd` + `dpmQmiMgr` (`init.qcom.rc`), and `imsqmidaemon` + `imsdatadaemon` (`init.target.rc`), plus `persist.cne.feature=0`, `persist.dpm.feature=0`, `persist.data.iwlan.enable=false`, VoLTE/IMS/VT off, OTA/radio debug logs off, `ro.config.nocheckin=1`, `wifi.supplicant_scan_interval=180`.
- Retained `ro.use_data_netmgrd=true` & stock `qmuxd` QMI init required by **WCN3680B** `wcnss_service` (eliminating the 3-minute post-reboot Wi-Fi hang).
- `WCNSS_qcom_cfg.ini`: `gEnableBmps=0`, `gChannelBondingMode24GHz=0`, `gChannelBondingMode5GHz=1`, `gEnableMgmtLogging=0`.

---

## 4. Phase A & Phase B Modernization (New in `v2.0`)

### Rebranding & Visual Identity
- **`build.prop`:** `ro.build.display.id=KenzoOS-v2.0-8.1.0-OPM6.171019.030.H1`, `ro.product.name=kenzo_os`, `ro.build.flavor=kenzo_os-userdebug`.
- **Ramdisk `/default.prop` (inside `boot.img`):** `ro.arrow.version=KenzoOS-v2.0-kenzo`, `ro.arrow.display.version=KenzoOS-v2.0`, `ro.modversion=KenzoOS-v2.0`, `ro.arrow.releasetype=CUSTOM`.
- **`Settings.apk`:** Rebranded `ArrowOS -> Kenzo OS` across `33` `strings.xml` files plus a theme-aware `KENZO OS / ANDROID 8.1 · SLIM EDITION` header in `layout/logo.xml` (`classes.dex` untouched, re-signed with matching AOSP public `platform` key `C8:A2:E9:BC:...`).
- **Boot Logo (`splash_kenzo_os.img`, optional):** Qualcomm `SPLASH!!` RLE24 (`1080x1920`, Frame 2 Fastboot bunny preserved verbatim at `0x12e00`).
- **Boot Animation:** Custom `Cuts` (`600x600`, `35 fps`, `#000000`, `142 KB`, `ZIP_STORED`).

### Modern Security, System Assets & Keyboard
- **Root CA Certificates:** Updated to **`113` Mozilla NSS root CA certs** (`ISRG Root X1` `6187b673.0` + `ISRG Root X2` `8794b4e3.0`).
- **Timezones:** Updated to **`tzdata2026e`** + `tzlookup.xml` (`ianaversion="2026e"`).
- **Emoji:** Updated to **`NotoColorEmoji.ttf` `v2.047`** (`CBDT/CBLC`, `10 MB`).
- **Web Engine:** Dual-arch **Cromite SystemWebView `138.0.7204.169`** (`minSdk 26`, `targetSdk 35`, `relros: 2/2`).
- **Keyboard:** Replaced outdated `LatinIME` (`36.8 MB`) with **`HeliBoard v4.2`** (`/system/app/HeliBoard/` + `arm64-v8a` `libjni_latinime.so` & `libandroidx.graphics.path.so`).
- **Extra Slimming:** Removed `/system/usr/share/vim` & `/system/xbin/vim`, `17` unused `*Accent` overlays (kept `Black`, `Blue`, `Teal`, `White`), `97` ringtones (`5` kept), `70` notifications (`5` kept), `19` alarms (`4` kept), and `63` rare/CJK fonts (`4` Devanagari fonts kept, `110` total fonts).

---

## 5. Phase C — Kernel v2.0 (`SukiSU-Nova v3.0.0` + Linux `v4.0` `overlayfs`)

- **Two Kernel Options (`3.10.108-Kenzo-OS`, `Enforcing`):**
  - **`Kernel v2.0` (`kenzo-os-sukisu-ovl`, pre-baked in `KenzoOS-v2.0-FINAL.zip`):** Built-in **`SukiSU-Ultra` (`v3.0.0-4bec532d@builtin`, `KSU_VERSION=30201`, `ksud 3.0.0 uapi: 6`)** via manual hooks (`security/security.c`, `kernel/sys.c`, `fs/{exec,open,read_write,stat}.c`) + **backported mainline Linux `v4.0` `fs/overlayfs/`** + **`CONFIG_TMPFS_XATTR=y`** (`multi-lowerdir`, `upperdir`, `workdir`, `RENAME_EXCHANGE`/`RENAME_WHITEOUT`, SELinux `ext4`/`labeledfs` `xattr` fallback).
  - **`Kernel v1.1` (`kenzo-os`, standalone AK3):** Clean `-O2` / `Westwood+` / `WireGuard v1.0.20220627` / power-button-only wake / screen-on Goodix FP kernel with **no** SukiSU (ideal for Magisk or non-root).
- **Companion APK (`SukiSU_Nova_v3.0.0_kenzo.apk`):** Patches 5 unguarded Android 10 (API 29) `Window.set*ContrastEnforced` calls so the manager runs cleanly on Android `8.1`, signed with the local cert trusted in `apk_sign.c`. Must be installed in `/data/app` (`throne_tracker.c` scans `/data/app` only).
- **Systemless Module Mounter (`Kenzo-OverlayFS-Metamodule-v1.0.zip`):** Required by SukiSU v3.0's modular architecture (`metamodule=1`) to mount enabled module `system/` layers via our native backported `overlayfs`. Also bundles 4 minimal Android `8.1` `sepolicy.rule` lines allowing `init`-spawned `service.d`/module scripts to opt into `u:r:ksu:s0` via `busybox runcon`.
- **Offline Build Pipeline:** Clean `v1.2.0` `system.img` patched via `debugfs -w` + `e2fsck -f -y` + `zerofree` -> sparse `DONT_CARE` -> Oreo `v4` `img2sdat` + `sdat2img` SHA-256 round-trip -> `brotli -q 6` (`system.new.dat.br` `506.47 MB`) -> `KenzoOS-v2.0-FINAL.zip` (`495.10 MiB`, `delete("/system/addon.d/99-magisk.sh");` included).

---

## 6. Verified Live Device Telemetry (`efb4e900`, `KenzoOS v2.0`)

| Metric | Observed Result |
|---|---|
| **Cold Boot Time** | **`37s`** (`KenzoOS-v2.0-FINAL.zip` dirty flash, `RC=0`) · `38.9s` post-tuning reboot |
| **Kernel & SELinux** | `3.10.108-Kenzo-OS-g40c466db-dirty #2` · **`Enforcing`** · **`0`** `avc: denied` |
| **OverlayFS & AdBlock** | `KSU on /system/etc type overlay` (`rc=0`, `91,982` lines; `googleads` → `Connection refused`) |
| **HTTPS / TLS (`113` CAs)** | `google.com`, `github.com`, `acme-v02.api.letsencrypt.org` → **`HTTP 200`** (`5 GHz 433 Mbps`) |
| **Web Engine & IME** | `Cromite WebView 138.0.7204.169` (`relros: 2/2`) · `HeliBoard v4.2` default & popup OK |
| **Root & Modules** | `SukiSU-Nova v3.0.0` (`Built-in / Working / 30201-6`) · `Zygisk Next 1.5.3` · `YouTube RVX` bind-mounted |
| **Cold Launch & Scroll** | `Settings 493 ms` · `About 281 ms` · `109/109` frames (`0.00%` jank) · `Play Store 1,331 ms` · `SukiSU Nova 1,453 ms` |
| **RAM / Storage / Thermals** | `785 MB` free (`Swap 0/1,023 MB lz4`) · `/system 1.3G/2.4G` · `/data 4.5G/24G` (`19%`) · `28.2°C` batt · `0` crashes |
| **Hardware & Sleep Gate** | `49` sensors · `2` cameras · `1` Goodix print (`gx_fpd` screen-on gate) · BT `80:1D:00:92:8A:9E` OK |
