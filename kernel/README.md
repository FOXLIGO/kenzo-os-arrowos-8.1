# Kenzo-OS Kernel (`3.10.108-Kenzo-OS`)

**Zero-bug, stability-first custom Linux `3.10.108` kernel** built cleanly from **ArrowOS 8.1 upstream source** (`ArrowOS-Devices/android_kernel_xiaomi_msm8956`, `arrow-8.x`) for **Xiaomi Redmi Note 3 (`kenzo` / `kate`)**, packaged as a **Magisk-preserving AnyKernel3** flashable ZIP.

| Detail | Value |
|---|---|
| **Kernel Version** | `3.10.108-Kenzo-OS-g197e300a` (`Foxligo@Kenzo-OS #1`) |
| **Upstream Base** | `ArrowOS-Devices/android_kernel_xiaomi_msm8956` (`arrow-8.x` @ `684a9611`) |
| **Toolchain** | AOSP `aarch64-linux-android-4.9` (`oreo-release`, GCC `4.9.x 20150123`) |
| **Compiler Optimization** | `-O2` kernel-wide + `-O3` (`crypto/`) |
| **Flash Package** | `Kenzo-OS-Kernel-v1.0-kenzo-AK3.zip` (`13,153,425` bytes / `12.54 MiB`) |
| **Package SHA-256** | `43AA0471BC697A6FD9DC4B606584E296C0B023491188662BAD3774D46E640557` |
| **Magisk Compatibility** | `split_boot` + `flash_boot` AnyKernel3 flow (auto-preserves `Magisk 30.7` ramdisk) |

---

## Included Category-A Upgrades

Every change was chosen strictly for latency, efficiency, and upstream correctness with zero risky hardware overrides:

1. **Compiler Speed Optimization (`-O2` + `crypto/` `-O3`):**
   - Disabled `CONFIG_CC_OPTIMIZE_FOR_SIZE` (`-Os` -> `-O2`) across the kernel (`Makefile` updated cleanly to guard `-Wmaybe-uninitialized` under `-O2` just like upstream `-Os`), plus `-O3` on `crypto/` (`d38c7a16`).
2. **Networking (`TCP Westwood+` & `MSG_FASTOPEN`):**
   - Enabled `CONFIG_TCP_CONG_WESTWOOD=y` + `CONFIG_DEFAULT_WESTWOOD=y` (`westwood` default congestion control; `reno` and `cubic` retained) and default `MSG_FASTOPEN` client support (`tcp_fastopen = 1`).
3. **Power-Efficient Workqueues & Telemetry Cleanup:**
   - Enabled `CONFIG_WQ_POWER_EFFICIENT_DEFAULT=y` (`/sys/module/workqueue/parameters/power_efficient = Y`).
   - Disabled unused silicon trace debug subsystem (`# CONFIG_CORESIGHT is not set`) and applied `10` targeted `dmesg` spam-pruning commits.
4. **`LZ4` Compression & Crypto Parity:**
   - Enabled `CONFIG_LZ4_COMPRESS=y`, `CONFIG_LZ4HC_COMPRESS=y`, `CONFIG_LZ4_DECOMPRESS=y`, `CONFIG_CRYPTO_LZ4=y`, `CONFIG_CRYPTO_LZ4HC=y` alongside `lz4` ZRAM.
5. **Upgraded WireGuard (`v1.0.20220627`):**
   - Replaced stale `0.0.20180809` tree & broken `zx2c4` build-time fetcher with `WireGuard/wireguard-linux-compat` `v1.0.20220627` built statically (`CONFIG_WIREGUARD=y`).
6. **Upstream Core Stability Fixes:**
   - `UPSTREAM: Input: evdev - use kvfree() in evdev_release()` (`da714d78` / `be05d3d8`)
   - `uid_sys_stats: fix overflow when io usage delta is negative` (`cd539c71`)
   - `sched/rt: Reduce rq lock contention by eliminating locking of non-feasible target` (`f8efa2c0`, non-HMP `rt.c` contention cleanup cleanly skipped)

---

## Intentionally Excluded (Zero-Bug & Cool-Charging Policy)

To keep battery thermals cool, USB/AC charging at stock Qualcomm PMIC behavior, and hardware 100% bug-free across `kenzo`/`kate` panels and Goodix/FPC sensors, all risky kernel mods were excluded:

- **No** `FORCE_FAST_CHARGE` or `2000mA` USB/AC current overrides
- **No** CPU/GPU overclocking or undervolting
- **No** `STATE_NOTIFIER` or `FINGERPRINT_BOOST` hacks
- **No** disabling eMMC CRC (`NO_MMC_CRC`)
- Retained `CONFIG_CPU_BOOST=y` (`40 ms` SELinux-clean input boost in `init.arrow.rc`), `boeffla_wakelock_blocker v1.1.0`, `adreno_idler`, `KCAL`, `sound_control`, `wake_gestures`, `FPC1020`, and `Goodix GF318M`.

---

## Live Verification Results (`efb4e900`)

Flashed over live **Kenzo OS (`ArrowOS 8.1` + `Magisk 30.7`)** via TWRP `twrp install`:

- **TWRP Flash & Magisk Survival:** `RC=0` (`13s`), AnyKernel3 auto-detected and preserved existing `1,867,186 B` `Magisk 30.7` ramdisk (`30.7:MAGISKSU` verified post-boot).
- **Cold Boot Time (`/proc/uptime` to `sys.boot_completed=1`):** **`26.53s`** *(vs `28.11s` stock kernel baseline)*.
- **TCP & WireGuard:** `westwood` default (`westwood reno cubic`), `tcp_fastopen = 1`, `WireGuard 1.0.20220627` loaded (`ip link add dev wgtest0 type wireguard` creation/teardown passed), `ping 1.1.1.1` & `8.8.8.8` `0%` packet loss.
- **5 GHz Wi-Fi & Bluetooth:** `wlan0` connected at **`5745 MHz` (`433 Mbps`)**, Bluetooth toggle (`80:1D:00:92:8A:9E`) `0` crashes.
- **Hardware & Sensors:** Goodix fingerprint (`gx_fpd` running, enrolled print intact), **`41/41`** sensors running, `2` camera devices initialized, audio/KCAL/sound_control/adreno_idler (`Y`) active.
- **Thermals & UI Smoothness:** Battery **`26.7°C – 27.2°C`** while USB-charging normally; Settings UI scroll `60/60` frames rendered (`0` janky frames, `0.00%`); `0` fatal crash logs, `0` kernel Oops/BUGs.

---

## Building From Source

Inside **Ubuntu 22.04 (native Linux or WSL1 `LxFS` such as `/root/kenzo_kernel`)** with `build-essential bc bison flex libssl-dev libelf-dev device-tree-compiler ccache git xz-utils lz4 zip unzip python-is-python3 python2`:

```bash
bash kernel/build_kenzo_kernel.sh
```

Then package into a clean AnyKernel3 flashable ZIP using an untouched checkout of [`osm0sis/AnyKernel3`](https://github.com/osm0sis/AnyKernel3):

```bash
python3 kernel/pack_ak3.py \
  --image ~/kenzo_kernel/out_kenzo/arch/arm64/boot/Image.gz-dtb \
  --ak3-dir /path/to/AnyKernel3 \
  --out builds/Kenzo-OS-Kernel-v1.0-kenzo-AK3.zip
```

---

## Kernel Credits & Acknowledgments

- **[ArrowOS Team](https://github.com/ArrowOS-Devices/android_kernel_xiaomi_msm8956)** — Upstream `msm8956` Oreo kernel source (`arrow-8.x`)
- **[LineageOS](https://github.com/LineageOS)** — `msm8956` base kernel bringup & `lineageos_kenzo_defconfig` foundation
- **Adarsh-MR / caf-8956 upstream contributors** — Upstream Category-A scheduler/TCP/dmesg/uid_sys_stats commits
- **[Lord Boeffla](https://github.com/andip71)** — `boeffla_wakelock_blocker v1.1.0`
- **[Jason A. Donenfeld (`zx2c4` / WireGuard)](https://www.wireguard.com/)** — `wireguard-linux-compat v1.0.20220627`
- **[`osm0sis`](https://github.com/osm0sis/AnyKernel3)** — `AnyKernel3` Magisk-preserving boot image flasher
- **`arter97`**, **`savoca`**, & **`flar2`** — `adreno_idler`, `KCAL`, `sound_control`, and `wake_gestures` drivers already integrated in the ArrowOS base tree
