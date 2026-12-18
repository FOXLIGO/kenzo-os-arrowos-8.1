# Flashing & Setup Guide — Kenzo OS (ArrowOS 8.1)

Supported devices: **Xiaomi Redmi Note 3 (`kenzo`)** & **Redmi Note 3 SE (`kate`)** with an unlocked bootloader and **TWRP Recovery**.

---

## Downloads
Grab the verified release archives from **[GitHub Releases](../../releases)**:
- **All-in-One ROM (`v1.2.0`, Includes `Kenzo-OS Kernel v1.1`):** `ArrowOS-8.1-kenzo-FINAL.zip` (`509.47 MiB` / `534,215,497` bytes) + `.sha256` (`D46438A2862324786E15E8CFE517D76D21184611735ADEF9AB6377E9BF1BB3DC`)
- **Standalone Kernel (`kernel-v1.1`, only needed if keeping another ArrowOS 8.1 ROM):** `Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip` (`12.54 MiB` / `13,148,064` bytes) + `.sha256` (`FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D`)

Always verify the SHA-256 checksum before flashing!

---

## Option A — Clean Flash (Fresh Install / New Device)

1. **Boot into TWRP Recovery** (`Vol Up + Power`) and decrypt `/data` if prompted.
2. *(Recommended)* Take a **Boot + System + Data** backup in TWRP first.
3. Go to **Wipe -> Advanced Wipe** and wipe:
   - `Dalvik / ART Cache`
   - `System`
   - `Data`
   - `Cache`
   *(Do **NOT** wipe Internal Storage unless starting completely from zero.)*
4. Go to **Install** and flash:
   1. `ArrowOS-8.1-kenzo-FINAL.zip` *(flashes both baked `/system` + `Kenzo-OS Kernel v1.1` `boot.img` automatically)*
   2. **OpenGApps ARM64 8.1 Pico** *(if you want Google Play Store & GMS — optional)*
   3. **Magisk ZIP (v30.7 or compatible)** *(optional, for root)*
5. Wipe `Cache/Dalvik` if prompted and **Reboot System**.
   *(First boot runs ~25–35 seconds; `SetupWizard` and unused OpenGApps bloat stay clean.)*

---

## Option B — Dirty Flash (Updating From ArrowOS 8.1 Without Data Loss)

If you are already running ArrowOS 8.1 (with existing apps, logins, Wi-Fi passwords, OpenGApps Pico, and Magisk):

1. Boot into **TWRP** -> decrypt `/data` (required so `addon.d` can access `/data/adb/magisk` and `/sdcard`).
2. *(Safety)* Create a quick **Boot + System** Nandroid backup before testing.
3. Go to **Install -> select `ArrowOS-8.1-kenzo-FINAL.zip`** *(single ZIP already contains `Kenzo-OS Kernel v1.1`)*.
   - `backuptool.sh` preserves `OpenGApps` (`70-gapps.sh`), `hosts` (`50-cm.sh`), and `Magisk` (`99-magisk.sh` automatically re-patches `boot.img`).
   - `updater-script` cleans any `10` unwanted OpenGApps setup/TTS/sync packages right after restore.
4. *(Recommended Safety if `/data` was skipped)* Queue **Magisk ZIP** after `FINAL.zip` only if `99-magisk.sh` was unavailable.
5. **Reboot System** — all user apps, logins, Wi-Fi networks, root, custom kernel, and `/data` settings remain active.

---

## Option C — Kernel-Only Flash (Keep Everything Untouched)

Already running ArrowOS 8.1 or Kenzo OS and only want **`Kenzo-OS Kernel v1.1`** (`3.10.108-Kenzo-OS`)?

1. Boot into **TWRP Recovery** -> take a quick **Boot** backup (`64 MB`).
2. Flash **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`**.
   - Uses AnyKernel3 `split_boot` + `flash_boot` to swap `Image.gz-dtb` in-place while patching and preserving your existing **Magisk 30.7** ramdisk automatically (no Magisk reflash needed).
3. **Reboot System** — verify **Settings -> System -> About phone -> Kernel version** (`3.10.108-Kenzo-OS-g40c466db`).

---

## Optional Post-Boot `/data` Tweaks (Not Baked in `/system`)

These live user-space settings live inside `/data` (`Settings.Global`, `appops`, `PackageManager`) and complement the ROM well on 3 GB RAM:

### 1. Snappier UI (`0.5x` Animation Scales)
Enable **Settings -> System -> Developer options** (or run via ADB):
```bash
adb shell settings put global window_animation_scale 0.5
adb shell settings put global transition_animation_scale 0.5
adb shell settings put global animator_duration_scale 0.5
```

### 2. Faster Idle Doze (Lower Standby Drain)
Enters Light Doze after `3` min and Deep Doze quickly without waiting on GPS/motion checks:
```bash
adb shell settings put global device_idle_constants \
  "light_after_inactive_to=180000,light_pre_idle_to=180000,inactive_to=600000,sensing_to=0,locating_to=0,motion_inactive_to=300000,idle_after_inactive_to=300000"
```

### 3. Restrict Background Churn on Heavy Third-Party Apps
```bash
adb shell cmd appops set <package.name> RUN_IN_BACKGROUND ignore
```

### 4. Profile-Guided ART Compile (`root`)
Force immediate `speed` compilation on core UI and `speed-profile` on heavy daily apps:
```bash
adb shell su -c "cmd package compile -m speed -f com.android.systemui com.android.settings org.lineageos.trebuchet com.android.webview"
adb shell su -c "cmd package compile -m speed-profile -f com.google.android.youtube com.android.vending"
```

---

## Rebuilding From Source (Windows + WSL1)

If you want to customize [`configs/system/`](../configs/system/) or [`configs/debloat_list.json`](../configs/debloat_list.json) and rebuild the slim ZIP offline:

1. Extract stock `Arrow-v8.1-kenzo-OFFICIAL-20180901.zip` into `source/` and run `sdat2img.py` to produce `extracted_readonly/system.img`.
2. Download a compatible **Cromite SystemWebView APK** (`minSdk <= 27`) into `configs/system/app/webview/webview.apk` (see [`configs/system/app/webview/README.md`](../configs/system/app/webview/README.md)).
3. Inside Ubuntu WSL (`e2fsprogs`, `zerofree`, `brotli`, `python3`):
   ```bash
   python3 scripts/build_slim_sys.py
   python3 scripts/pack_sdat.py
   python3 scripts/build_slim_zip.py --boot-img work/kernel_plan/boot_kenzo_v1_1.img
   ```
   Output ZIP is written and CRC-verified at `builds/ArrowOS-8.1-kenzo-FINAL.zip`.

---

## Troubleshooting & Rollback
- **Roll back anytime:** Boot TWRP (`Vol Up + Power`) -> **Restore** -> select your pre-flash **Boot + System** backup (`~30s`).
- **Play Store missing after dirty flash:** Flash **OpenGApps ARM64 8.1 Pico** in TWRP (your Google account & app data in `/data` remain intact).
- **Root missing after dirty flash:** Flash **Magisk ZIP** in TWRP (`99-magisk.sh` failed or `/data` was locked during OTA).
