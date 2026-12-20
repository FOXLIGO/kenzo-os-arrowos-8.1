#!/bin/bash
# Reproducible Kenzo-OS Kernel v2.0 (3.10.108 + SukiSU-Nova v3.0.0 + Linux v4.0 OverlayFS) Build Script
# For Ubuntu 22.04 (native Linux or WSL1 LxFS)
# Base: kenzo-os (40c466db) built by kernel/build_kenzo_kernel.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKDIR="${WORKDIR:-$HOME/kenzo_kernel}"
SRC="$WORKDIR/src"
OUT="$WORKDIR/out_ovl"
TC_DIR="$WORKDIR/toolchains/aarch64-linux-android-4.9"
SUKISU_DIR="$WORKDIR/sukisu_ref"
OVL_DIR="$WORKDIR/ovl_v40"
JOBS="${JOBS:-$(nproc)}"
KSU_CERT_SIZE="${KSU_CERT_SIZE:-0x347}"
KSU_CERT_HASH="${KSU_CERT_HASH:-3f1be18384ff9e0ed5f1ff18e4f110546dc85c5a6ffe38e36c8aee0fda387923}"

mkdir -p "$OUT"

if [ ! -d "$SRC/.git" ]; then
    echo "ERROR: $SRC not found. Run kernel/build_kenzo_kernel.sh first to set up base kenzo-os (40c466db)."
    exit 1
fi

if [ ! -d "$TC_DIR/bin" ]; then
    echo "ERROR: Toolchain missing at $TC_DIR. Run kernel/build_kenzo_kernel.sh first."
    exit 1
fi

if [ ! -d "$SUKISU_DIR/kernel" ]; then
    echo "=== Cloning SukiSU-Ultra (builtin branch) ==="
    git clone --depth=1 -b builtin https://github.com/SukiSU-Ultra/SukiSU-Ultra.git "$SUKISU_DIR"
fi

if [ ! -d "$OVL_DIR" ]; then
    echo "=== Fetching mainline Linux v4.0 fs/overlayfs/ from git.kernel.org ==="
    mkdir -p "$OVL_DIR"
    for f in Kconfig Makefile copy_up.c dir.c inode.c overlayfs.h readdir.c super.c; do
        curl -fsSL "https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/plain/fs/overlayfs/$f?h=v4.0" \
            -o "$OVL_DIR/$f"
    done
fi

cd "$SRC"
echo "=== Checking out isolated branch kenzo-os-sukisu-ovl from kenzo-os ==="
git checkout -B kenzo-os-sukisu-ovl kenzo-os

# Symlink SukiSU builtin driver
ln -sfn "$SUKISU_DIR/kernel" "$SRC/drivers/kernelsu"

# Copy Linux v4.0 overlayfs sources into fs/overlayfs/
rm -rf "$SRC/fs/overlayfs"
mkdir -p "$SRC/fs/overlayfs"
cp -a "$OVL_DIR/." "$SRC/fs/overlayfs/"

# Apply reference patches (SukiSU hooks + Linux 3.10 v4.0 overlayfs compat wiring)
echo "=== Applying SukiSU hooks + OverlayFS backport patch ==="
if [ -f "$SCRIPT_DIR/sukisu-overlayfs/kenzo_sukisu_ovl_full.patch" ]; then
    git apply --check "$SCRIPT_DIR/sukisu-overlayfs/kenzo_sukisu_ovl_full.patch"
    git apply "$SCRIPT_DIR/sukisu-overlayfs/kenzo_sukisu_ovl_full.patch"
else
    echo "ERROR: Missing $SCRIPT_DIR/sukisu-overlayfs/kenzo_sukisu_ovl_full.patch"
    exit 1
fi

echo "NOTE: Configure custom SukiSU manager cert ($KSU_CERT_SIZE / $KSU_CERT_HASH) in"
echo "      $SUKISU_DIR/kernel/manager/apk_sign.c if building with a custom-signed APK,"
echo "      and apply Linux 3.10/GCC 4.9 compat edits inside $SUKISU_DIR/kernel/ before building."

cp "$SCRIPT_DIR/lineageos_kenzo_defconfig" "$SRC/arch/arm64/configs/lineageos_kenzo_defconfig"
cat <<'EOF' >> "$SRC/arch/arm64/configs/lineageos_kenzo_defconfig"
CONFIG_KSU=y
CONFIG_OVERLAY_FS=y
CONFIG_TMPFS_XATTR=y
EOF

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
