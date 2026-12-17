#!/bin/bash
# Reproducible Kenzo-OS Kernel (3.10.108) Build Script for Ubuntu / WSL1
# Base: ArrowOS-Devices/android_kernel_xiaomi_msm8956 (arrow-8.x @ 684a9611)
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKDIR="${WORKDIR:-$HOME/kenzo_kernel}"
SRC="$WORKDIR/src"
OUT="$WORKDIR/out_kenzo"
TC_DIR="$WORKDIR/toolchains/aarch64-linux-android-4.9"
WG_DIR="$WORKDIR/wireguard-linux-compat"
BASE_COMMIT="684a9611780209a5ef337eaf1e86901c6dd56ebf"
WG_TAG="v1.0.20220627"
JOBS="${JOBS:-$(nproc)}"

mkdir -p "$WORKDIR/toolchains" "$OUT"

if [ ! -d "$SRC/.git" ]; then
    echo "=== Cloning ArrowOS msm8956 kernel source ($BASE_COMMIT) ==="
    git clone --branch arrow-8.x --depth=1 \
        https://github.com/ArrowOS-Devices/android_kernel_xiaomi_msm8956.git "$SRC"
fi

if [ ! -d "$TC_DIR/bin" ]; then
    echo "=== Cloning AOSP aarch64-linux-android-4.9 toolchain (oreo-release) ==="
    git clone --depth=1 --branch oreo-release \
        https://android.googlesource.com/platform/prebuilts/gcc/linux-x86/aarch64/aarch64-linux-android-4.9 \
        "$TC_DIR"
fi

if [ ! -d "$WG_DIR/.git" ]; then
    echo "=== Cloning WireGuard wireguard-linux-compat ($WG_TAG) ==="
    git clone --depth=1 --branch "$WG_TAG" \
        https://git.zx2c4.com/wireguard-linux-compat "$WG_DIR" 2>/dev/null || \
    git clone --depth=1 --branch "$WG_TAG" \
        https://github.com/WireGuard/wireguard-linux-compat.git "$WG_DIR"
fi

cd "$SRC"
git checkout -B kenzo-os "$BASE_COMMIT"

echo "=== Vendoring WireGuard $WG_TAG into net/wireguard/ ==="
rm -rf net/wireguard
mkdir -p net/wireguard
cp -a "$WG_DIR/src/." net/wireguard/
sed -i 's/tristate/bool/;s/default m/default y/' net/wireguard/Kconfig

echo "=== Applying Kenzo-OS patch series ==="
git am "$SCRIPT_DIR"/patches/*.patch

cp "$SCRIPT_DIR/lineageos_kenzo_defconfig" "$SRC/arch/arm64/configs/lineageos_kenzo_defconfig"

export CCACHE_DIR="${CCACHE_DIR:-$WORKDIR/.ccache}"
export ARCH=arm64
export SUBARCH=arm64
if command -v ccache >/dev/null 2>&1; then
    export CROSS_COMPILE="ccache $TC_DIR/bin/aarch64-linux-android-"
else
    export CROSS_COMPILE="$TC_DIR/bin/aarch64-linux-android-"
fi
export KBUILD_BUILD_USER="${KBUILD_BUILD_USER:-Foxligo}"
export KBUILD_BUILD_HOST="${KBUILD_BUILD_HOST:-Kenzo-OS}"

make O="$OUT" HOSTCFLAGS="-O2 -fcommon" lineageos_kenzo_defconfig
make -j"$JOBS" O="$OUT" HOSTCFLAGS="-O2 -fcommon" Image.gz-dtb

echo "=== Build Complete ==="
ls -lh "$OUT/arch/arm64/boot/Image.gz-dtb"
strings "$OUT/vmlinux" | grep -E "^Linux version " | head -n 2
