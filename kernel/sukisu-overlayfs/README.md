# Kenzo-OS Kernel v2.0 — SukiSU-Nova + Linux 4.0 OverlayFS Patches

Reference patches on top of **Kenzo-OS Kernel v1.1** (`3.10.108-Kenzo-OS-g40c466db`) for the **`kenzo-os-sukisu-ovl`** build (`Kenzo-OS-Kernel-v2.0-SukiSU-OVL-kenzo-AK3.zip` and baked into `KenzoOS-v2.0-FINAL.zip`).

## Files
- `sukisu_hooks.patch` — Manual kernel hooks (`security/security.c`, `kernel/sys.c`, `fs/exec.c`, `fs/open.c`, `fs/read_write.c`, `fs/stat.c`) for **SukiSU-Ultra `builtin` (`v3.0.0-4bec532d@builtin`, `KSU_VERSION=30201`, `uapi: 6`)** on Linux `3.10.108` / GCC `4.9`.
- `kenzo_sukisu_ovl_full.patch` — Backport wiring for mainline **Linux `v4.0` `fs/overlayfs/`** on CAF `3.10.108`:
  - `CONFIG_OVERLAY_FS=y` and `CONFIG_TMPFS_XATTR=y`
  - `inode_operations.dentry_open` + `vfs_open()` (`include/linux/fs.h`, `fs/open.c`)
  - `clone_private_mount()` (`include/linux/mount.h`, `fs/namespace.c`)
  - SELinux `ext4`/`labeledfs` `xattr` fallback for `"overlay"` (`security/selinux/ss/services.c`)
  - `fs/overlayfs/ovl_compat.h` (`d_is_dir`, `WHITEOUT_DEV`, `IS_WHITEOUT`, `RENAME_EXCHANGE`/`RENAME_WHITEOUT` with post-`d_move` re-lookup + rollback + NULL guards, `ovl_do_splice_direct`, 2-arg `notify_change`/`vfs_unlink`, 3-arg `vfs_link`, 4-arg `ovl_rename`, `void *` `ovl_fill_merge`)

> [!NOTE]
> The mainline Linux `v4.0` `fs/overlayfs/` source files themselves come straight from `git.kernel.org` tag `v4.0` (`fs/overlayfs/{super,inode,dir,readdir,copy_up}.c` + `overlayfs.h`).

## Why `Kenzo-OverlayFS-Metamodule-v1.0.zip` Is Used Alongside This Kernel
Modern **SukiSU-Ultra / KernelSU v3.0 (`uapi 6`)** decouples systemless `/system` mounting from `ksud` on **all** kernels (including modern Android 14/15 GKI devices). Installing the tiny `meta-kenzo-overlayfs` module (`module.prop` + `2.5 KB` `metamount.sh` + 4 minimal `sepolicy.rule` lines) tells `ksud` to mount enabled module `system/` layers using this kernel's native backported `overlayfs` (`SELinux Enforcing` safe, read-only multi-`lowerdir`, zero extra RAM/battery overhead) and lets Android `8.1` `service.d` / module boot scripts opt into `u:r:ksu:s0` via `busybox runcon`.

## Verified Companion APK
- `SukiSU_Nova_v3.0.0_kenzo.apk` patches 5 unguarded Android 10 (API 29) `Window.set{NavigationBar,StatusBar}ContrastEnforced` calls so the manager runs cleanly on Android `8.1` (API 27) and is signed with the matching local cert trusted in `apk_sign.c` (`3f1be18384ff9e0ed5f1ff18e4f110546dc85c5a6ffe38e36c8aee0fda387923`). Install it normally in `/data/app` (do **not** place it in `/system/app/`).
