# Flashing & Setup Guide — Kenzo OS v2.0 (ArrowOS 8.1)

Supported devices: **Xiaomi Redmi Note 3 (`kenzo`)** & **Redmi Note 3 SE (`kate`)** with an unlocked bootloader and **TWRP Recovery**.

---

## Downloads (Verify SHA-256 Before Flashing!)

Grab releases from **[GitHub Releases](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases)**:

| Archive | Size | SHA-256 | Purpose |
|---|---|---|---|
| **`KenzoOS-v2.0.1-FINAL.zip`** (`v2.0.1`) | `495.20 MiB` | `CE80DBBB52E170CE733438773EB99E18A68AEA2CE9FF7EF6D1DAB27769D6F8D3` | **All-in-One ROM + Kernel v2.1 (`SukiSU + OVL + FQ_CODEL`)** |
| **`Kenzo-OS-Kernel-v2.0-SukiSU-OVL-kenzo-AK3.zip`** | `12.60 MiB` | `B87C58003248B84C9DFAF101E79B6400826BDBD5640C5FDB3F3C417FBE7F45E1` | Standalone Kernel **WITH** SukiSU + Linux 4.0 OverlayFS |
| **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** | `12.54 MiB` | `FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D` | Standalone Kernel **WITHOUT** SukiSU (Magisk-safe / non-root) |
| **`SukiSU_Nova_v3.0.0_kenzo.apk`** | `11.94 MiB` | `E76AE8006034103162BF854151D5C891AAA8B39ACDF127FEBADB5AC05DC09107` | Android `8.1`-patched root manager (install in `/data/app`) |
| **`Kenzo-OverlayFS-Metamodule-v1.0.zip`** | `1.88 KiB` | `AC1B54D5E4DB2088CAD1A249D38075D50020D7B3BA60A086E252D4FF1EF539BD` | SukiSU `/system` mounter + 4-line Android `8.1` `sepolicy.rule` |
| **`splash_kenzo_os.img`** *(optional)* | `11.00 MiB` | `D3E19BACBE5D56F87178A02AC45582135ABBCD75BEE60D6BA80C8044F8596DD5` | Custom boot logo (Fastboot bunny preserved) |

---

## Option A — Clean Flash (Fresh Kenzo OS v2.0 Setup)

1. Boot into **TWRP Recovery** (`Vol Up + Power`) and back up `Boot + System + Data`.
2. **Wipe → Advanced Wipe:** `Dalvik / ART Cache`, `System`, `Data`, `Cache` *(keep Internal Storage)*.
3. **Install:**
   1. **`KenzoOS-v2.0-FINAL.zip`** *(already includes `Kenzo-OS Kernel v2.0` — no separate kernel flash needed!)*
   2. *(Optional)* **OpenGApps ARM64 8.1 Pico**
4. **Reboot System** (`~35–40s`).
5. Install **`SukiSU_Nova_v3.0.0_kenzo.apk`** normally like any APK (do **not** place it in `/system/app/`).
6. *(Optional, for `/system` modules like AdBlock `hosts`)* In **SukiSU Nova → Modules → Install**, pick **`Kenzo-OverlayFS-Metamodule-v1.0.zip`** and reboot.

---

## Option B — Dirty Flash (Updating From ArrowOS 8.1 / Kenzo OS v1.x)

1. Boot into **TWRP** and decrypt `/data` (backup `Boot + System` first).
2. **Coming from Magisk?** Delete `/system/addon.d/99-magisk.sh` in TWRP first so Magisk doesn't re-patch over SukiSU. *(Do **not** mix Magisk and SukiSU.)*
3. Flash **`KenzoOS-v2.0-FINAL.zip`** — `70-gapps.sh` preserves OpenGApps (`Phonesky`/`GMS`/`GSF`) automatically and cleans `10` unused OpenGApps setup dirs.
4. **Reboot System**, install **`SukiSU_Nova_v3.0.0_kenzo.apk`** (if not installed), and confirm **HeliBoard** is active under **Settings → System → Languages & input**.

> **Note:** On dirty flash over OpenGApps, `70-gapps.sh` leaves an empty symlink-only `/system/app/LatinIME/lib64/arm64/` folder (no APK — completely harmless).

---

## Option C — Kernel-Only Flash (Keep Your Existing ROM)

- **WITH SukiSU + Linux 4.0 OverlayFS:** Uninstall Magisk first, flash **`Kenzo-OS-Kernel-v2.0-SukiSU-OVL-kenzo-AK3.zip`** in TWRP, then install `SukiSU_Nova_v3.0.0_kenzo.apk` (+ optional `Kenzo-OverlayFS-Metamodule-v1.0.zip`).
- **WITHOUT SukiSU (Magisk-safe / non-root):** Flash **`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`** in TWRP — AnyKernel3 automatically preserves your Magisk ramdisk.

---

## Optional Post-Boot Tweaks Preset

Run [`scripts/kenzo_v2_recommended_tweaks.sh`](../scripts/kenzo_v2_recommended_tweaks.sh) via root shell to apply:
- `0.5x` window/transition/animator scales
- Tighter `10m` Doze standby constants *(note: GMS Phenotype may sync back defaults over Wi-Fi)*
- Safe Boeffla Wi-Fi wakelock blocklist (`qcom_rx_wakelock;wlan_wow_wl;wlan_extscan_wl`)
- Subtle KCAL display profile (`sat=265`, `cont=258`, neutral white balance)
- Clean `+2 dB` Sound Control headphone/speaker boost

### Android `8.1` SukiSU `service.d` / Module Script Tip
On Android `8.1` Oreo, `ksud` spawns `service.d` and `modules/*/service.sh` in `u:r:init:s0`, where `getprop` / `settings` / `ime` may hit SELinux denials. With **`Kenzo-OverlayFS-Metamodule-v1.0.zip`** installed (`sepolicy.rule` included), adding this loop-proof guard at the top of any custom root script switches it cleanly into `u:r:ksu:s0`:

```sh
if [ -z "$_KENZO_KSU" ] && [ -x /data/adb/ksu/bin/busybox ]; then
  export _KENZO_KSU=1
  exec /data/adb/ksu/bin/busybox runcon u:r:ksu:s0 /system/bin/sh "$0" "$@"
fi
```

---

## Optional Custom Boot Logo (`splash_kenzo_os.img`)
Always back up stock `splash` first:
```bash
dd if=/dev/block/bootdevice/by-name/splash of=/sdcard/splash_stock.img
```
Then flash `splash_kenzo_os.img` via `dd` or `fastboot flash splash splash_kenzo_os.img`.

---

## Rebuilding Kernels From Source (Ubuntu 22.04 / WSL1)
- **Clean Kernel v1.1:** `bash kernel/build_kenzo_kernel.sh`
- **Kernel v2.0 (SukiSU + OverlayFS):** `bash kernel/build_kenzo_v2_sukisu_ovl.sh`
- **Package AnyKernel3:** `python3 kernel/pack_ak3.py --image <Image.gz-dtb> --ak3-dir <AnyKernel3> --out <out.zip>`
