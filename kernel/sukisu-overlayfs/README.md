# Kenzo-OS Kernel v2.0 / v2.1 — SukiSU-Nova + Linux 4.0 OverlayFS Patches

Reference patches on top of **Kenzo-OS Kernel v1.1** (`3.10.108-Kenzo-OS-g40c466db`) for the **`kenzo-os-sukisu-ovl`** (`v2.0`) and **`kenzo-os-v2.1`** builds.

## Files
- `sukisu_hooks.patch` — Manual kernel hooks (`security/security.c`, `kernel/sys.c`, `fs/exec.c`, `fs/open.c`, `fs/read_write.c`, `fs/stat.c`) for **SukiSU-Ultra `builtin` (`v3.0.0-4bec532d@builtin`, `KSU_VERSION=30201`, `uapi: 6`)** on Linux `3.10.108` / GCC `4.9`.
- `sukisu_310_compat.patch` — Linux `3.10.108` & GCC `4.9` compatibility diff inside `SukiSU-Ultra/kernel/` (plus custom manager APK signature hash `3f1be18384ff9e0ed5f1ff18e4f110546dc85c5a6ffe38e36c8aee0fda387923` in `apk_sign.c`).
- `kenzo_sukisu_ovl_full.patch` — Backport wiring for mainline **Linux `v4.0` `fs/overlayfs/`** on CAF `3.10.108`:
  - `CONFIG_OVERLAY_FS=y` and `CONFIG_TMPFS_XATTR=y`
  - `inode_operations.dentry_open` + `vfs_open()` (`include/linux/fs.h`, `fs/open.c`)
  - `clone_private_mount()` (`include/linux/mount.h`, `fs/namespace.c`)
  - SELinux `ext4`/`labeledfs` `xattr` fallback for `"overlay"` (`security/selinux/ss/services.c`)
  - `fs/overlayfs/ovl_compat.h` (`d_is_dir`, `WHITEOUT_DEV`, `IS_WHITEOUT`, `RENAME_EXCHANGE`/`RENAME_WHITEOUT` with post-`d_move` re-lookup + rollback + NULL guards, `ovl_do_splice_direct`, 2-arg `notify_change`/`vfs_unlink`, 3-arg `vfs_link`, 4-arg `ovl_rename`, `void *` `ovl_fill_merge`)
- `rules_android81.patch` *(optional `v2.1`)* — Adds the minimal Android `8.1` `rules.c` permissions (`init -> adb_data_file lnk_file`, `init -> kernel security check_context`, `toolbox -> init fifo_file`) directly inside the kernel SELinux policy init so `getprop` / `resetprop` / `runcon` work inside `init`-spawned `service.d` / module scripts **without** needing an external `sepolicy.rule`.

> [!NOTE]
> The mainline Linux `v4.0` `fs/overlayfs/` source files themselves come straight from `git.kernel.org` tag `v4.0` (`fs/overlayfs/{super,inode,dir,readdir,copy_up}.c` + `overlayfs.h`).

## Why `SUSFS` Is Not Enabled on `3.10.108`
Upstream `simonpunk/susfs4ksu` targets `4.9+` / GKI kernels (`5.10+`) and maintains **no** `3.10` branch; SukiSU's built-in `susfs_extension.c` is only a UI status stub (`-EOPNOTSUPP`). On `kenzo`, root hiding is handled safely via `Zygisk Next 1.5.3` + `Integrity Box v53`.

## Why `Kenzo-OverlayFS-Metamodule-v1.0.zip` Is Used Alongside This Kernel
Modern **SukiSU-Ultra / KernelSU v3.0 (`uapi 6`)** decouples systemless `/system` mounting from `ksud` on **all** kernels (including modern Android 14/15 GKI devices). Installing the tiny `meta-kenzo-overlayfs` module (`module.prop` + `2.5 KB` `metamount.sh` + 4 minimal `sepolicy.rule` lines) tells `ksud` to mount enabled module `system/` layers using this kernel's native backported `overlayfs` (`SELinux Enforcing` safe, read-only multi-`lowerdir`, zero extra RAM/battery overhead) and lets Android `8.1` `service.d` / module boot scripts opt into `u:r:ksu:s0` via `busybox runcon`.
