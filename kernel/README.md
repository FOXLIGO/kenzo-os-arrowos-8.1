# Kenzo-OS Kernels (`3.10.108-Kenzo-OS`)

Clean, stability-first **Linux `3.10.108`** kernels built from **ArrowOS 8.1 upstream source** (`ArrowOS-Devices/android_kernel_xiaomi_msm8956`, `arrow-8.x`) for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)** — full public kernel source repo: **[`FOXLIGO/android_kernel_xiaomi_msm8956`](https://github.com/FOXLIGO/android_kernel_xiaomi_msm8956)** (`kenzo-os`, `kenzo-os-sukisu-ovl`, `kenzo-os-v2.1`).

## Compare Kernels (`v2.1` Latest SukiSU vs `v1.1` Clean)

| Detail | **`Kernel v2.1 (SukiSU + OVL + FQ_CODEL)`** | **`Kernel v1.1 (Without SukiSU / Clean)`** |
|---|---|---|
| **Download** | [`Kenzo-OS-Kernel-v2.1-SukiSU-OVL-kenzo-AK3.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v2.1-sukisu-ovl) | [`Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip`](https://github.com/FOXLIGO/kenzo-os-arrowos-8.1/releases/tag/kernel-v1.1) |
| **Size** | `13,215,250` B (`12.60 MiB`) | `13,148,064` B (`12.54 MiB`) |
| **SHA-256** | `58C108A5793776DE0077737BBAC2602A8BCF684059257FD04A4AE8DFE16FBAF1` | `FA6A352F159655FB8699D2FE86A90B0FADA8FA1B4F492D29F9EBFF93C403B84D` |
| **Source Branch** | `kenzo-os-v2.1` *(previous `v2.0`: `kenzo-os-sukisu-ovl`)* | `kenzo-os` |
| **Built-in Root** | **SukiSU-Ultra `builtin` (`v3.0.0`, `30201-6`)** | None *(Magisk-compatible / non-root)* |
| **Native `overlayfs`** | **Linux `v4.0` backport + `CONFIG_TMPFS_XATTR=y`** | Not included |
| **Extras in `v2.1`** | **4-line native Android `8.1` `rules.c` fix + `CONFIG_NET_SCH_FQ_CODEL=y`** | — |
| **SELinux** | **Enforcing** | **Enforcing** |
| **Recommended For** | Latest Magisk-free root + OverlayFS + `FQ_CODEL` (`KenzoOS v2.0` upgrade) | **Magisk 30.7** or root-free ArrowOS 8.1 users |
| **Extra Files** | Install `SukiSU_Nova_v3.0.0_kenzo.apk` (+ `Kenzo-OverlayFS-Metamodule-v1.0.zip` for `/system` modules) | None needed |

> **Important:** Do **not** run **SukiSU** and **Magisk** at the same time. If switching from Magisk to **Kernel v2.0**, uninstall Magisk first (or flash `KenzoOS-v2.0-FINAL.zip` after deleting `/system/addon.d/99-magisk.sh`). If you want to keep Magisk, stay on **Kernel v1.1**.

---

## Shared Base Upgrades (Both `v1.1` and `v2.0`)

| Detail | Value |
|---|---|
| **Upstream Base** | `ArrowOS-Devices/android_kernel_xiaomi_msm8956` (`arrow-8.x` @ `684a9611`) |
| **Toolchain** | AOSP `aarch64-linux-android-4.9` (`oreo-release`, GCC `4.9.x 20150123`) |
| **Compiler Flags** | `-O2` kernel-wide + `-O3` (`crypto/`) |
| **Networking** | `TCP Westwood+` default (`reno`/`cubic` kept) + `MSG_FASTOPEN` (`tcp_fastopen = 1`) + **`WireGuard v1.0.20220627`** |
| **Efficiency & Fixes** | `CONFIG_WQ_POWER_EFFICIENT_DEFAULT=y`, `LZ4`/`LZ4HC` crypto, `# CONFIG_CORESIGHT`, `evdev kvfree`, `uid_sys_stats` overflow fix, `sched/rt` rq lock fix, `10` `dmesg` spam cuts |
| **Sleep Wake Policy** | Power-button-only wake (`# CONFIG_WAKE_GESTURES`, `ft5x06_ts` full rail off on sleep) + screen-on-only Goodix `gf318m` FP |
| **Excluded (Safety)** | No `FORCE_FAST_CHARGE`, no CPU/GPU OC/UV, no `NO_MMC_CRC`, normal Qualcomm PMIC charging |

---

## Extra Features in `Kernel v2.0 (SukiSU + OverlayFS)`
Reference patches live in [`kernel/sukisu-overlayfs/`](sukisu-overlayfs/):
- **`SukiSU-Ultra` `builtin` (`v3.0.0-4bec532d@builtin`, `KSU_VERSION=30201`, `uapi: 6`)** via manual hooks (`security/security.c`, `kernel/sys.c`, `fs/{exec,open,read_write,stat}.c`).
- **Backported Linux `v4.0` `fs/overlayfs/`** (`super.c`, `inode.c`, `dir.c`, `readdir.c`, `copy_up.c`, `ovl_compat.h`) with `CONFIG_OVERLAY_FS=y`, `CONFIG_TMPFS_XATTR=y`, multi-`lowerdir=a:b:c`, `upperdir`, `workdir`, `vfs_open` + `clone_private_mount`, `RENAME_EXCHANGE`/`RENAME_WHITEOUT` (post-`d_move` re-lookup + rollback fix), and SELinux `ext4`/`labeledfs` `xattr` fallback.
- **Verified Live (`efb4e900`, `Enforcing`):** All 4 torture tests passed (RO multi-`lowerdir`, RW copy-up/whiteout/opaque `rm -rf`, `/system/etc` `hosts` `2,623,734` B AdBlock overlay, `tmpfs` `upperdir`+`workdir`), `0` crashes, `0` overlay AVC denials.

### Note on `Kenzo-OverlayFS-Metamodule-v1.0.zip`
Even with native `overlayfs` in the kernel, **SukiSU-Ultra v3.0 (`uapi 6`)** requires a metamodule (`metamodule=1`) to mount module `system/` layers — just like on modern Android 14/15 phones. Flash `Kenzo-OverlayFS-Metamodule-v1.0.zip` (`1.9 KiB`) in SukiSU Nova → `Modules` if you use `/system` modules (such as AdBlock `hosts`).

---

## Building `v1.1` From Source

Inside **Ubuntu 22.04 (Linux or WSL1 `LxFS`)**:

```bash
bash kernel/build_kenzo_kernel.sh
python3 kernel/pack_ak3.py \
  --image ~/kenzo_kernel/out_kenzo/arch/arm64/boot/Image.gz-dtb \
  --ak3-dir /path/to/AnyKernel3 \
  --out builds/Kenzo-OS-Kernel-v1.1-kenzo-AK3.zip
```

For `v2.0`, apply the patches in [`kernel/sukisu-overlayfs/`](sukisu-overlayfs/) + `SukiSU-Ultra` (`builtin` branch) + mainline Linux `v4.0` `fs/overlayfs/` on top of `kenzo-os` (`40c466db`) before compiling.

---

## Credits

- **[ArrowOS Team](https://github.com/ArrowOS-Devices/android_kernel_xiaomi_msm8956)** · **[LineageOS](https://github.com/LineageOS)** · **Adarsh-MR / CAF `msm8956` contributors**
- **[SukiSU-Ultra](https://github.com/SukiSU-Ultra/SukiSU-Ultra) / KernelSU** · **Linux `v4.0` OverlayFS authors**
- **[Lord Boeffla](https://github.com/andip71)** · **[`zx2c4` / WireGuard](https://www.wireguard.com/)** · **[`osm0sis` / AnyKernel3](https://github.com/osm0sis/AnyKernel3)** · `arter97` · `savoca` · `flar2`
