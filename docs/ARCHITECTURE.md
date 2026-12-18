# Technical Architecture & A-to-Z Modifications

This document breaks down every system, vendor, prop, init, thermal, WebView, and image-repack modification built into **Kenzo OS (ArrowOS 8.1 Slim Edition)**, backed by live telemetry on **Xiaomi Redmi Note 3 (`kenzo`, Snapdragon 650 MSM8956, 3 GB RAM / 32 GB eMMC)**.

---

## 1. Memory, ZRAM (`lz4`), LMK & Block I/O Tuning

Target device hardware has `3 GB` (`~2838 MiB` usable) RAM. Stock Oreo defaults kept `55` background processes cached, paired with `512 MB` slow ZRAM and `swappiness=100`.

### Changes Applied
- **`configs/system/vendor/etc/fstab.qcom`**
  - ZRAM capacity doubled from `512 MB` (`536870912` bytes) to **`1024 MB` (`1073741824` bytes)**.
- **`configs/system/vendor/etc/init/hw/init.qcom.rc`**
  - Added `write /sys/block/zram0/comp_algorithm lz4` immediately before `swapon_all /vendor/etc/fstab.qcom` so ZRAM compresses/decompresses via fast `lz4` instead of heavier `lzo`.
- **`configs/system/vendor/bin/init.qcom.post_boot.sh` & `etc/init/init.arrow.rc`**
  - **LowMemoryKiller & ZRAM Reclaim Balance (`$MemTotal -gt 2097152`):**
    - `minfree`: `12288,16384,22528,32768,45056,65536` pages (`48 / 64 / 88 / 128 / 176 / 256 MB`, avoiding premature kills before ZRAM swap engages)
    - `vmpressure_file_min`: `73728` (`288 MB`)
    - `vm.extra_free_kbytes=36864` (`144 MB` headroom applied by `init` on `sys.post_boot.parsed=1` so `kswapd` compresses cold anonymous pages into `lz4` ZRAM cleanly)
    - `vm.swappiness=80` (reduces unnecessary ZRAM CPU heat while keeping cold paging active)
    - `vm.vfs_cache_pressure=60` (retains filesystem dentries/inodes longer in memory for smoother app switching)
    - `vm.dirty_background_ratio=10` (`vm.dirty_ratio=20` kept at kernel default without SELinux violation)
  - **eMMC & Device Mapper I/O (`mmcblk0`, `dm-0`, `dm-1`, `zram0`):**
    - `read_ahead_kb=256` (up from `128 KB` on `mmcblk0`, `dm-0`, `dm-1`)
    - `iostats=0` and `add_random=0` on block queues to reduce per-I/O kernel overhead
    - `[bfq]` scheduler with `slice_idle=0` (configured via `init.arrow.rc`)
- **`configs/system/build.prop`**
  - `ro.sys.fw.bg_apps_limit=12` (tightened from `55` to limit background bloat processes cleanly)
  - `pm.dexopt.install=speed-profile` & `pm.dexopt.bg-dexopt=speed-profile` (faster installs + profile-guided native code without bloated full-AOT `.odex` overhead)

---

## 2. CPU Idle Clocks, Zero-Denial Input Boost & Thermals

Snapdragon 650 (`MSM8956`) pairs 4x efficiency **Cortex-A53** cores (`cpu0–3`, up to `1.40 GHz`) with 2x performance **Cortex-A72** cores (`cpu4–5`, up to `1.80 GHz`) and an **Adreno 510** GPU.

### Idle Frequencies & Input Boost (SELinux-Clean)
- **Lowered Idle Floor (`init.qcom.post_boot.sh`):**
  - `cpu0` (A53): `scaling_min_freq` lowered from `691,200 kHz` to **`400,000 kHz` (`400 MHz`)**.
  - `cpu4` (A72): `scaling_min_freq` lowered from `883,200 kHz` to **`400,000 kHz` (`400 MHz`)**.
  - Keeps `interactive` governor responsiveness (`hispeed_freq` `1.30 GHz` / `1.38 GHz`) while minimizing idle heat.
- **SELinux-Clean Input Boost (`etc/init/init.arrow.rc`):**
  - Early testing showed `qti_init_shell` is blocked by Oreo SELinux policy (`avc: denied`) from writing `/sys/module/cpu_boost/parameters/*` and `vm.dirty_ratio`.
  - Solution: `init.qcom.post_boot.sh` triggers `setprop sys.post_boot.parsed 1`, and a new `init` trigger in `init.arrow.rc`:
    ```rc
    on property:sys.post_boot.parsed=1
        write /sys/module/cpu_boost/parameters/input_boost_freq "0:1017600 4:998400"
        write /sys/module/cpu_boost/parameters/input_boost_ms 40
    ```
    executes inside **`u:r:init:s0`** context, delivering a smooth `40 ms` touch response boost (`1.01 GHz` A53 + `998 MHz` A72) with **`0` `avc: denied` log spam**.

### Progressive Skin Thermal Curve (`vendor/etc/thermal-engine.conf`)
- Replaced abrupt stock `xo_therm_buf` skin throttle jumps with smoother stepped cooldowns while preserving **all** `85°C` SoC core caps, battery charging limits (`BATTERY_CHARGING_CTL*`), and `VDD_RSTR_MONITOR` safety blocks:
  - **Adreno 510 GPU:** `43°C` -> `480 MHz`, `47°C` -> `432 MHz`, `51°C` -> `300 MHz`
  - **Cluster 0 (A53):** `42°C` -> `1190.4 MHz`, `46°C` -> `1017.6 MHz`
  - **Cluster 1 (A72):** `42°C` -> `1382.4 MHz`, `46°C` -> `1056.0 MHz`

---

## 3. Wi-Fi-Only Service Pruning & Fast-Boot QMI Discovery

### Disabled Background Cellular/Telemetry Daemons
- **`configs/system/etc/init/dpmd.rc`:** Added `disabled` to `service dpmd`
- **`configs/system/vendor/etc/init/hw/init.qcom.rc`:** Added `disabled` to `service cnd` and `service dpmQmiMgr`
- **`configs/system/vendor/etc/init/hw/init.target.rc`:** Added `disabled` to `service imsqmidaemon` (cascades to also keep `imsdatadaemon` off)
- **`configs/system/build.prop`:**
  - `persist.cne.feature=0`, `persist.dpm.feature=0`, `persist.data.iwlan.enable=false`
  - `persist.dbg.ims_volte_enable=0`, `persist.dbg.volte_avail_ovr=0`, `persist.dbg.vt_avail_ovr=0`, `persist.radio.apm_sim_not_pwdn=0`
  - `persist.vendor.radio.start_ota_daemon=0`, `persist.radio.start_ota_daemon=0`, `persist.vendor.radio.adb_log_on=0`
  - `ro.config.nocheckin=1`, `profiler.force_disable_err_rpt=1`, `profiler.force_disable_ulog=1`, `ro.bionic.ld.warning=0`, `wifi.supplicant_scan_interval=180`

### Why `qmuxd` / `netmgrd` Stayed Active (Hardware-Verified)
- During early testing (`v2` & `v3`), setting `ro.radio.noril=1` and `ro.use_data_netmgrd=false` broke or delayed **WCN3680B** Wi-Fi firmware bringup (`wcnss_service` requires `qmuxd` over QMI, and disabling `netmgrd` caused a 3-minute post-reboot hang before Wi-Fi could enable).
- Restoring `ro.use_data_netmgrd=true` and removing `ro.radio.noril=1` keeps boot crisp (~27–28 seconds cold boot) and 5 GHz Wi-Fi instant (`433 Mbps` link rate), while all idle CNE/DPM/IMS daemons & telephony APKs stay completely disabled.

### WLAN Driver Stability (`vendor/etc/wifi/WCNSS_qcom_cfg.ini`)
- `gEnableBmps=0` (prevents weak-signal `-75..-82 dBm` Wi-Fi dropouts during Beacon Mode Power Save)
- `gChannelBondingMode24GHz=0` (avoids noisy 40 MHz 2.4 GHz channel interference; preserves `gChannelBondingMode5GHz=1`)
- `gEnableMgmtLogging=0` (reduces background management frame log chatter; preserves MAC/regulatory defaults)

---

## 4. Web Engine Upgrade & Custom Boot Animation

### Cromite SystemWebView `138.0.7204.169`
- Stock ArrowOS 8.1 shipped with Chromium `67.0.3396.87` (`2018`), which fails modern HTTPS TLS suites and modern JS inside apps.
- Replaced `/system/app/webview/webview.apk` with dual-arch (`arm64-v8a` + `armeabi-v7a`, 4 KB-aligned) **Cromite SystemWebView `138.0.7204.169`** (`com.android.webview`, `versionCode=720416901`, `minSdk=26`, `targetSdk=35`).
- Verified live via `dumpsys webviewupdate`: `Valid package`, `relros: 2/2` (`0` crashes). *(Newer Chromium `v139+`/`v153+` raised `minSdkVersion` to `29` and cannot run on Oreo SDK `27`.)*

### Custom `Cuts` Boot Animation
- Located at [`configs/system/media/bootanimation.zip`](../configs/system/media/bootanimation.zip) (`142,157` bytes vs `3.77 MiB` stock).
- Formatted at `600x600`, `35 fps`, `p 0 0 part0`, pure `#000000` background, Unix LF `desc.txt`, stored strictly with `ZIP_STORED` (zero decompression CPU during early boot).

---

## 5. `Kenzo-OS` Kernel v1.1 & Physical Image Repack Pipeline

- **Baked Custom Kernel (`kernel/` — `3.10.108-Kenzo-OS-g40c466db`):**
  - `ArrowOS-8.1-kenzo-FINAL.zip` (`v1.2.0`, `509.47 MiB`) embeds `boot_kenzo_v1_1.img` (`11,943,936` bytes: clean stock ramdisk + `Kenzo-OS Kernel v1.1` `Image.gz-dtb` with `KERNEL_SZ=10243829` & `KERNEL_DTB_SZ=253861`) directly inside `boot.img` so a single ROM flash delivers Category-A kernel upgrades plus Power-Button-Only wake (`# CONFIG_WAKE_GESTURES is not set` + Goodix `gf_irq` `!fb_black` gate).
  - **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** (`12.54 MiB`) remains available for standalone kernel-only upgrades via AnyKernel3 (`split_boot` + `flash_boot` preserving `Magisk 30.7` ramdisk).
  - Full patch list, upstream commit base (`684a9611`), and build guide are in [`kernel/README.md`](../kernel/README.md).
- **Reproducible Offline Trim & Repack (`scripts/`):**
  1. `scripts/build_slim_sys.py` edits a copy of stock `system.img` in-place in user-space via **`debugfs -w`**, removing all `50` ROM bloat dirs, writing the `11` modded files with exact stock `uid`/`gid`/`mode`/`security.selinux` extended attributes, running `e2fsck -f -y` (`0.0% non-contiguous`), and zeroing freed blocks via **`zerofree`**.
  2. `scripts/pack_sdat.py` reads `dumpe2fs` free block ranges into Android sparse `DONT_CARE` (`0xCAC3` -> `erase`) chunks, converts to Oreo `v4` `system.new.dat` + `system.transfer.list` via `img2sdat.py`, verifies exact bit-for-bit `sdat2img.py` SHA-256 round-trip + `e2fsck -f -n`, and compresses via **`brotli -q 6`**.
  3. `scripts/build_slim_zip.py` packs the final `11`-entry standalone flashable ZIP (passing `--boot-img work/kernel_plan/boot_kenzo_v1_1.img`, `509.47 MiB`, CRC verified).

---

## 6. Verified Live Device Telemetry

Measured directly on live `kenzo` (`3 GB / 32 GB`) after flashing all-in-one `ArrowOS-8.1-kenzo-FINAL.zip` (`v1.2.0` single-ZIP flash with `Kenzo-OS Kernel v1.1` built in):

| Metric | Observed Result |
|---|---|
| **Cold Boot Time** | **`25.62s – 29.00s`** *(`29.00s` fresh single-ZIP flash)* · `26.53s` *(`v1.0`)* · `28.11s` *(stock `boot.img`)* |
| **Root & Safety Integrity** | `Magisk 30.7:MAGISKSU` (`addon.d` & AnyKernel3 auto-survived) |
| **Cromite WebView** | `(com.android.webview, 138.0.7204.169)`, `Valid package`, `relros: 2/2` |
| **Idle & Charging Temp** | **`26.2°C – 27.2°C`** *(post-kernel flash USB charge)* · `29.7°C – 32.0°C` *(stock kernel)* |
| **Usable Free RAM (`-/+ buffers/cache`)** | `1,009 – 1,268 MB` + `1,023 MB` `lz4` ZRAM (`extra_free_kbytes = 36864`) |
| **SELinux & Crash Health** | `0` tunable `avc: denied`, `0` crash tombstones, `0` kernel Oops/BUGs, `0.00%` Settings UI jank |
| **Sleep Gate & Hardware** | Touch (`ft5x06_ts`) powers off on sleep, Goodix `fb_black` FP screen-on gate active, `5 GHz` Wi-Fi (`433 Mbps`), `TCP Westwood+`, `WireGuard 1.0.20220627` |
