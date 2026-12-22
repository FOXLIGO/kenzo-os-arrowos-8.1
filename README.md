<div align="center">

# Kenzo OS v2.0 — ArrowOS 8.1 Slim Edition

**Lightweight · Wi-Fi-Only · Thermally Tuned · Rebranded · SukiSU-Nova + Linux 4.0 OverlayFS**  
*Fully based on ArrowOS 8.1 (Android 8.1.0 Oreo) for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)***

[![Device](https://img.shields.io/badge/Device-Xiaomi%20Redmi%20Note%203%20(kenzo%2Fkate)-FF6900?style=for-the-badge&logo=xiaomi&logoColor=white)](docs/FLASHING_GUIDE.md)
[![Android](https://img.shields.io/badge/Android-8.1.0%20Oreo-3DDC84?style=for-the-badge&logo=android&logoColor=white)](#)
[![ROM](https://img.shields.io/badge/ROM-v2.0.1%20(495.2%20MiB)-success?style=for-the-badge&logo=github)](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.1)
[![Kernel](https://img.shields.io/badge/Kernel-3.10.108%20(SukiSU%20%7C%20Clean)-blueviolet?style=for-the-badge)](kernel/README.md)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/FOXLIGO/kenzo-os-arrowos-8.1/validate.yml?branch=main&style=for-the-badge&label=CI%20Validation)](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/actions/workflows/validate.yml)

[**Download ROM v2.0.1**](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.1) · [**Kernel v2.0 (SukiSU+OVL)**](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v2.0-sukisu-ovl) · [**Kernel v1.1 (No SukiSU)**](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v1.1) · [**Docs**](docs/ARCHITECTURE.md) · [**Changelog**](CHANGELOG.md)

</div>

---

## Quick Downloads — Choose What You Need

| What you want | File to download | Size | Notes |
|---|---|---|---|
| **Full All-in-One ROM (Recommended)** | **[`KenzoOS-v2.0.1-FINAL.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.1)** | `495.2 MiB` | Slim ROM + Phase A/B/C + **Kernel v2.1 (`SukiSU + OVL + FQ_CODEL + Native 8.1 Fix`)** built in |
| **Kernel WITH SukiSU + OverlayFS (`v2.1`, Latest)** | **[`Kenzo-OS-Kernel-v2.1-SukiSU-OVL-kenzo-AK3.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v2.1-sukisu-ovl)** | `12.6 MiB` | `SukiSU-Nova v3.0.0` + Linux `v4.0` `overlayfs` + **`FQ_CODEL`** + native `8.1` `rules.c` fix ([source repo](https://github.com/FOXLIGO/android_kernel_xiaomi_msm8956)) |
| **Kernel WITHOUT SukiSU (Magisk-safe)** | **[`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v1.1)** | `12.5 MiB` | Clean `-O2` / `Westwood+` / `WireGuard` kernel for **Magisk** or non-root users |
| **Root Manager App (for SukiSU)** | **[`SukiSU_Nova_v3.0.0_kenzo.apk`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.0)** | `11.9 MiB` | Android `8.1`-patched manager — **install normally** (do *not* put in `/system/app`) |
| **Systemless Module Mounter (for SukiSU)** | **[`Kenzo-OverlayFS-Metamodule-v1.0.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.0)** | `1.9 KiB` | Flash in SukiSU Nova → `Modules` to mount `/system` modules (e.g., AdBlock `hosts`) |
| **Custom Boot Logo (Optional)** | **[`splash_kenzo_os.img`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/v2.0.0)** | `11.0 MiB` | Kenzo OS splash logo (preserves Fastboot bunny). Backup stock `splash` first! |

> **Easy rule:** Want the complete v2.0 setup? Download **`KenzoOS-v2.0-FINAL.zip` + `SukiSU_Nova_v3.0.0_kenzo.apk` + `Kenzo-OverlayFS-Metamodule-v1.0.zip`**. Prefer **Magisk** or **no SukiSU**? Flash **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** instead of the SukiSU kernel.

---

## Which Kernel Should I Pick?

| Feature | **Kernel v2.0 (`SukiSU + OverlayFS`)** | **Kernel v1.1 (`No SukiSU / Clean`)** |
|---|---|---|
| Base & Tuning | `3.10.108`, `-O2`, `crypto/` `-O3`, `Westwood+`, `WireGuard 1.0.20220627`, power-button-only wake, screen-on Goodix FP | Same base & tuning |
| Built-in Root | **SukiSU-Ultra `builtin` (`v3.0.0`, `uapi 6`)** | None *(use **Magisk** or stay unrooted)* |
| Native `overlayfs` | **Yes** *(backported Linux `v4.0` + `CONFIG_TMPFS_XATTR=y`)* | No |
| SELinux | **Enforcing** | **Enforcing** |
| Best For | `KenzoOS v2.0` users who want Magisk-free root + OverlayFS modules | Users on **Magisk 30.7** or wanting zero built-in root |

---

## What's New in Kenzo OS v2.0 (Simple Summary)

### Phase A — Modern Updates, Rebrand & Extra Slimming
- **Rebranded Identity:** `KenzoOS-v2.0` props (`build.prop` + ramdisk `default.prop`) — zero `ArrowOS` leftovers in About Phone.
- **Updated Security & System Assets:**
  - **`113` modern Mozilla Root CA certs** (`ISRG Root X1` & `X2` included — fixes old Oreo HTTPS errors).
  - **`tzdata2026e` + `tzlookup.xml`** (up-to-date timezones).
  - **`NotoColorEmoji v2.047`** (`10 MB`, crisp modern emojis).
- **Extra Bloat Cut:** Removed `vim` (`/usr/share/vim` & `/xbin/vim`), `17` unused accent overlays (kept `Black`, `Blue`, `Teal`, `White`), `97` ringtones (`5` kept), `70` notifications (`5` kept), `19` alarms (`4` kept), and `63` rare/CJK fonts (`4` Devanagari fonts kept, `110` total).
- **Better GPU Idle:** `adreno_idler_active=N` baked into `init.arrow.rc` (`u:r:init:s0`).

### Phase B — UI Polish & Modern Keyboard
- **Rebranded `Settings.apk`:** `KENZO OS` theme-aware header + `33` string updates (signed with matching AOSP `platform` key).
- **Replaced old `LatinIME` (`36.8 MB`) with `HeliBoard v4.2`:** Fast, modern, privacy-friendly keyboard built right into `/system/app/HeliBoard/`.
- **Kept clean essentials:** `Trebuchet` launcher + **`Cromite SystemWebView 138.0.7204.169`**.

### Phase C — Built-In SukiSU-Nova v3.0.0 + Backported Linux v4.0 OverlayFS
- **Kernel-level Root (`SukiSU-Ultra builtin`):** `KSU_VERSION=30201`, `ksud 3.0.0 (uapi: 6)`, clean stock ramdisk (no Magisk needed).
- **Real Linux `v4.0` `overlayfs` on Linux `3.10.108`:** Backported `multi-lowerdir`, `upperdir`, `workdir`, `CONFIG_TMPFS_XATTR=y`, `RENAME_EXCHANGE`/`RENAME_WHITEOUT`, and SELinux `xattr` fallback — tested with 4 live torture tests (`Enforcing`, `0` crashes, `0` overlay AVC denials).
- **`Kenzo-OverlayFS-Metamodule-v1.0.zip`:** Tiny `2.5 KB` metamodule script (required by SukiSU v3.0's design even on newer Android 14/15 phones) so systemless `/system` modules like AdBlock `hosts` mount cleanly on boot.
- **Size:** **`495.10 MiB` (`519,152,376` B)** — *even smaller* than `v1.2.0` (`509.47 MiB`), with everything baked in!

---

## Live Verified Results (`kenzo` / `efb4e900`)

| Check | Result |
|---|---|
| **Cold Boot Time** | **`37s`** (`KenzoOS-v2.0-FINAL.zip` dirty flash, `0` crashes) |
| **Kernel & SELinux** | `3.10.108-Kenzo-OS-g40c466db-dirty #2` · **`Enforcing`** · `nodev overlay` |
| **OverlayFS Mount** | `KSU on /system/etc type overlay` (`rc=0`, `91,982`-line AdBlock `hosts` live, `u:object_r:system_file:s0`) |
| **Debloat & RAM** | `60` base bloat dirs + extra accents/audio/fonts/`vim` purged · `1,023 MB` `lz4` ZRAM · `extra_free_kbytes=36864` |
| **Web Engine & IME** | `Cromite WebView 138.0.7204.169` · `HeliBoard v4.2` default · `113` Mozilla CA certs · `tzdata2026e` |
| **Root & Modules** | `SukiSU-Nova v3.0.0` (`30201-6`) · `Zygisk Next 1.5.3` active · Goodix FP (`gx_fpd`) active |
| **Idle Thermals** | `~26°C – 29°C` cool idle, power-button-only wake, screen-on-only Goodix fingerprint |

---

## Super Simple Install Guide

### Option 1: Full Kenzo OS v2.0 (Fresh / Clean Flash)
1. Boot into **TWRP** (`Vol Up + Power`) and back up `Boot + System + Data`.
2. **Wipe → Advanced Wipe:** `Dalvik / ART Cache`, `System`, `Data`, `Cache`.
3. **Install:**
   1. `KenzoOS-v2.0-FINAL.zip` *(installs ROM + Kernel v2.0 SukiSU+OverlayFS)*
   2. *(Optional)* **OpenGApps ARM64 8.1 Pico**
4. **Reboot System.**
5. Once booted, install **`SukiSU_Nova_v3.0.0_kenzo.apk`** normally like any APK.
6. *(Optional, for `/system` modules like AdBlock `hosts`)* Open **SukiSU Nova → Modules → Install** and pick **`Kenzo-OverlayFS-Metamodule-v1.0.zip`**, then reboot.

### Option 2: Dirty Flash over ArrowOS 8.1 / Kenzo OS v1.x
- **From Magisk?** First remove `/system/addon.d/99-magisk.sh` in TWRP (so Magisk doesn't re-patch over SukiSU), then flash **`KenzoOS-v2.0-FINAL.zip`** (`70-gapps.sh` preserves GApps automatically!).
- **From older Kenzo OS without Magisk?** Just flash **`KenzoOS-v2.0-FINAL.zip`** directly in TWRP and reboot.

### Option 3: Kernel-Only Flash (Keep Your Current ROM)
- **Want SukiSU + OverlayFS:** Uninstall Magisk first (do **not** mix Magisk + SukiSU), flash **`Kenzo-OS-Kernel-v2.0-SukiSU-OVL-kenzo-AK3.zip`** in TWRP, then install `SukiSU_Nova_v3.0.0_kenzo.apk` (+ optional `Kenzo-OverlayFS-Metamodule-v1.0.zip`).
- **Want NO SukiSU / Keep Magisk:** Flash **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** in TWRP and reboot — AnyKernel3 preserves your Magisk ramdisk.

### Optional: Custom Boot Logo (`splash_kenzo_os.img`)
> Back up stock splash first! (`dd if=/dev/block/bootdevice/by-name/splash of=/sdcard/splash_stock.img`)  
> Then flash `splash_kenzo_os.img` to the **Splash / Boot Logo** partition (`dd` or `fastboot flash splash splash_kenzo_os.img`). Frame 2 Fastboot bunny is preserved verbatim.

### Known Notes (Honest Disclosure)
- If dirty-flashing over OpenGApps, `70-gapps.sh` recreates an empty symlink-only `/system/app/LatinIME/lib64/arm64/` folder (no APK — harmless; `HeliBoard v4.2` stays default).
- On first boot after dirty-flashing from stock `LatinIME`, double-check **Settings → System → Languages & input** has `HeliBoard` selected.
- After running ADB root tests, revoke **Shell** root in **SukiSU Nova → Superuser**.

---

## Repository Structure

```text
kenzo-os-arrowos-8.1/
├── .github/workflows/validate.yml  # CI check: Python syntax, JSON manifest & LF line endings
├── configs/
│   ├── debloat_list.json           # Machine-readable list of 60 base purged directories
│   └── system/                     # Tracked system/vendor configs (v2.0 build.prop & init.arrow.rc)
├── docs/                           # Architecture, debloat list & detailed flashing guides
├── kernel/
│   ├── anykernel3/anykernel.sh     # AnyKernel3 flash config
│   ├── patches/                    # 22 clean git patches (Kenzo-OS Kernel v1.1 base)
│   ├── sukisu-overlayfs/           # SukiSU-Nova v3.0.0 + Linux v4.0 OverlayFS backport patches
│   ├── build_kenzo_kernel.sh       # Reproducible Linux / WSL1 build script
│   ├── pack_ak3.py                 # Clean AnyKernel3 ZIP packager
│   └── README.md                   # Side-by-side Kernel v2.0 vs v1.1 docs & credits
├── scripts/                        # Offline WSL1 ext4/sparse/brotli ROM build pipeline
├── CHANGELOG.md                    # Full v1 -> v1.2.0 -> v2.0 release history
├── LICENSE                         # Apache License 2.0
└── README.md
```

---

## Credits & Acknowledgments

- **[ArrowOS Team](https://arrowos.net/)** — Base Android 8.1 Oreo ROM & `msm8956` kernel (`ArrowOS-Devices/android_kernel_xiaomi_msm8956`)
- **[LineageOS](https://github.com/LineageOS)** — `msm8956` kernel base & `lineageos_kenzo_defconfig`
- **[SukiSU-Ultra](https://github.com/SukiSU-Ultra/SukiSU-Ultra) / KernelSU** — Built-in root solution (`v3.0.0`, `uapi 6`)
- **Linux Kernel `v4.0` OverlayFS authors** — Mainline `fs/overlayfs` backported cleanly to `3.10.108`
- **[HeliBoard](https://github.com/Helium314/HeliBoard)** — Modern privacy-first keyboard (`v4.2`)
- **[Cromite (`uazo`)](https://github.com/uazo/cromite)** — SystemWebView `138.0.7204.169`
- **[Mozilla NSS CA Bundle](https://wiki.mozilla.org/CA/Included_Certificates)** · **IANA `tzdata2026e`** · **Google `Noto Color Emoji v2.047`**
- **[Jason A. Donenfeld (`zx2c4`)](https://www.wireguard.com/)** — `wireguard-linux-compat v1.0.20220627`
- **[`osm0sis`](https://github.com/osm0sis/AnyKernel3)** — `AnyKernel3` boot flasher
- **[xpirt](https://github.com/xpirt/img2sdat)** — `img2sdat` & `sdat2img`
- **Adarsh-MR, Lord Boeffla, `arter97`, `savoca`, `flar2`, `topjohnwu`, & OpenGApps**

Maintained by **[@FOXLIGO](https://github.com/FOXLIGO)**.
