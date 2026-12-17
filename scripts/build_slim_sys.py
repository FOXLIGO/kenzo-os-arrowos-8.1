#!/usr/bin/env python3
"""Modify an extracted stock ArrowOS system.img in-place (WSL/Linux user-space):
1. Purges all 50 stock bloat directories listed in configs/debloat_list.json via debugfs.
2. Replaces all tuned config files and Cromite SystemWebView APK from configs/system/
   while preserving exact Android uid/gid/mode/security.selinux attributes.
3. Verifies filesystem consistency with e2fsck and zeros free blocks with zerofree.
"""

import argparse
import json
import os
import re
import shutil
import subprocess

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

CUSTOM_SPECS = [
    ("build.prop", "0100600", 0, 0, r"u:object_r:system_file:s0\000"),
    ("app/webview/webview.apk", "0100644", 0, 0, r"u:object_r:system_file:s0\000"),
    ("etc/init/dpmd.rc", "0100644", 0, 0, r"u:object_r:system_file:s0\000"),
    ("etc/init/init.arrow.rc", "0100644", 0, 0, r"u:object_r:system_file:s0\000"),
    ("media/bootanimation.zip", "0100644", 0, 0, r"u:object_r:system_file:s0\000"),
    ("vendor/bin/init.qcom.post_boot.sh", "0100755", 0, 2000, r"u:object_r:qti_init_shell_exec:s0\000"),
    ("vendor/etc/fstab.qcom", "0100644", 0, 0, r"u:object_r:vendor_configs_file:s0\000"),
    ("vendor/etc/thermal-engine.conf", "0100644", 0, 0, r"u:object_r:vendor_configs_file:s0\000"),
    ("vendor/etc/init/hw/init.qcom.rc", "0100644", 0, 0, r"u:object_r:vendor_configs_file:s0\000"),
    ("vendor/etc/init/hw/init.target.rc", "0100644", 0, 0, r"u:object_r:vendor_configs_file:s0\000"),
    ("vendor/etc/wifi/WCNSS_qcom_cfg.ini", "0100644", 0, 0, r"u:object_r:vendor_configs_file:s0\000"),
]


def run_debugfs(img_path, cmds, write=False):
    cmd = ["debugfs", "-w", img_path] if write else ["debugfs", img_path]
    payload = ("\n".join(cmds) + "\n").encode("utf-8")
    proc = subprocess.run(cmd, input=payload, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(f"debugfs failed: {proc.stderr.decode(errors='replace')}")
    return proc.stdout.decode("utf-8", errors="replace"), proc.stderr.decode("utf-8", errors="replace")


def parse_ls_entries(out_text):
    dirs_queue, all_dirs, all_files, found_roots = [], [], [], set()
    cur = None
    for line in out_text.splitlines():
        m = re.match(r"^debugfs:\s+ls -p (.+)$", line)
        if m:
            cur = m.group(1).strip()
            continue
        if cur and "/./" in line:
            found_roots.add(cur)
        if cur and line.startswith("/"):
            parts = line.split("/")
            if len(parts) < 7:
                continue
            mode, name = parts[2], parts[5]
            if name in (".", "..", ""):
                continue
            full = f"{cur}/{name}"
            if mode.startswith("040"):
                dirs_queue.append(full)
                all_dirs.append(full)
            else:
                all_files.append(full)
    return dirs_queue, all_dirs, all_files, found_roots


def collect_existing_tree(img_path, targets):
    out, _ = run_debugfs(img_path, [f"ls -p {t}" for t in targets])
    queue, all_dirs, all_files, found_roots = parse_ls_entries(out)
    while queue:
        batch, queue = queue[:64], queue[64:]
        bout, _ = run_debugfs(img_path, [f"ls -p {d}" for d in batch])
        sub_q, sub_d, sub_f, _ = parse_ls_entries(bout)
        queue.extend(sub_q)
        all_dirs.extend(sub_d)
        all_files.extend(sub_f)
    dirs_to_rm = sorted(set(all_dirs) | found_roots, key=lambda p: (-p.count("/"), p))
    return sorted(set(all_files)), dirs_to_rm, sorted(found_roots)


def main():
    parser = argparse.ArgumentParser(description="Trim bloat & bake configs into stock system.img.")
    parser.add_argument("--stock-img", default=os.path.join(REPO_ROOT, "extracted_readonly", "system.img"))
    parser.add_argument("--mod-img", default=os.path.join(REPO_ROOT, "work", "stage_slim", "system_mod.img"))
    parser.add_argument("--custom-root", default=os.path.join(REPO_ROOT, "configs", "system"))
    parser.add_argument("--debloat-json", default=os.path.join(REPO_ROOT, "configs", "debloat_list.json"))
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.mod_img), exist_ok=True)
    print(f"Copying {args.stock_img} -> {args.mod_img}...")
    shutil.copyfile(args.stock_img, args.mod_img)

    debloat = json.load(open(args.debloat_json, "r", encoding="utf-8"))
    bloat_targets = [p[len("/system"):] for p in debloat["rom_bloat_dirs"]]

    files_to_rm, dirs_to_rm, found_roots = collect_existing_tree(args.mod_img, bloat_targets)
    print(f"Found {len(found_roots)} bloat dirs ({len(files_to_rm)} files, {len(dirs_to_rm)} dirs total).")

    del_cmds = [f"rm {p}" for p in files_to_rm] + [f"rmdir {d}" for d in dirs_to_rm]
    run_debugfs(args.mod_img, del_cmds, write=True)

    mod_cmds = []
    for rel, mode, uid, gid, selabel in CUSTOM_SPECS:
        host_fp = os.path.join(args.custom_root, rel)
        img_fp = f"/{rel}"
        if not os.path.isfile(host_fp):
            raise FileNotFoundError(
                f"Missing payload: {host_fp} (see configs/system/app/webview/README.md for APK setup)"
            )
        mod_cmds.extend([
            f"rm {img_fp}",
            f"write {host_fp} {img_fp}",
            f"set_inode_field {img_fp} mode {mode}",
            f"set_inode_field {img_fp} uid {uid}",
            f"set_inode_field {img_fp} gid {gid}",
            f"ea_set {img_fp} security.selinux {selabel}",
        ])
    run_debugfs(args.mod_img, mod_cmds, write=True)

    proc = subprocess.run(["e2fsck", "-f", "-y", args.mod_img], capture_output=True, text=True)
    print(proc.stdout)
    if proc.returncode not in (0, 1):
        raise RuntimeError(f"e2fsck failed with rc={proc.returncode}")

    subprocess.run(["zerofree", "-v", args.mod_img], check=True)
    subprocess.run(["e2fsck", "-f", "-n", args.mod_img], check=True)
    print("SUCCESS: system_mod.img built and verified!")


if __name__ == "__main__":
    main()
