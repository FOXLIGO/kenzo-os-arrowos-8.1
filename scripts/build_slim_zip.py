#!/usr/bin/env python3
"""Package final flashable ArrowOS-8.1-kenzo-FINAL.zip from stock source ZIP metadata,
boot.img, baked system.new.dat.br, and clean OpenGApps dirty-flash cleanup updater-script.
"""

import argparse
import hashlib
import json
import os
import zipfile

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MOUNT_SYS = 'ifelse(is_mounted("/system"), "", mount("ext4", "EMMC", "/dev/block/bootdevice/by-name/system", "/system", ""));'


def build_slim_updater_script(stock_script: str, opengapps_bloat: list[str]) -> str:
    lines = stock_script.replace("\r\n", "\n").splitlines()
    new_lines, inserted_cleanup = [], False
    for line in lines:
        if line.strip() == 'mount("ext4", "EMMC", "/dev/block/bootdevice/by-name/system", "/system", "");':
            new_lines.append(MOUNT_SYS)
            continue
        if (
            not inserted_cleanup
            and line.strip() == 'unmount("/system");'
            and new_lines
            and '"restore"' in "\n".join(new_lines[-3:])
        ):
            new_lines.append('ui_print("Cleaning unused OpenGApps setup bloat (if any)...");')
            for path in opengapps_bloat:
                new_lines.append(f'delete_recursive("{path}");')
            inserted_cleanup = True
        new_lines.append(line)
    if not inserted_cleanup:
        raise RuntimeError("Failed to insert OpenGApps cleanup block in updater-script")

    final_lines = []
    for line in new_lines:
        final_lines.append(line)
        if line.startswith('ui_print("Target:'):
            final_lines.append(
                'ui_print("Kenzo OS Slim Edition (50 bloat dirs purged + Cromite WebView 138 + Kenzo-OS Kernel v1.1)");'
            )
    return "\n".join(final_lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Build standalone ArrowOS-8.1-kenzo-FINAL.zip.")
    parser.add_argument("--source-zip", default=os.path.join(REPO_ROOT, "source", "Arrow-v8.1-kenzo-OFFICIAL-20180901.zip"))
    parser.add_argument("--sdat-dir", default=os.path.join(REPO_ROOT, "work", "stage_slim", "out"))
    parser.add_argument("--boot-img", default="", help="Optional custom boot.img path (defaults to boot.img inside source ZIP)")
    parser.add_argument("--debloat-json", default=os.path.join(REPO_ROOT, "configs", "debloat_list.json"))
    parser.add_argument("--out-zip", default=os.path.join(REPO_ROOT, "builds", "ArrowOS-8.1-kenzo-FINAL.zip"))
    args = parser.parse_args()

    opengapps_bloat = json.load(open(args.debloat_json, "r", encoding="utf-8"))["opengapps_setup_bloat_dirs"]
    os.makedirs(os.path.dirname(args.out_zip), exist_ok=True)
    tmp_zip = args.out_zip + ".tmp"

    with zipfile.ZipFile(args.source_zip, "r") as zsrc:
        slim_us = build_slim_updater_script(
            zsrc.read("META-INF/com/google/android/updater-script").decode("utf-8"),
            opengapps_bloat,
        )
        copy_entries = [
            "META-INF/com/android/metadata",
            "META-INF/com/android/otacert",
            "META-INF/com/google/android/update-binary",
            "install/bin/backuptool.functions",
            "install/bin/backuptool.sh",
            "file_contexts.bin",
        ]
        with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zout:
            for name in copy_entries:
                zout.writestr(name, zsrc.read(name))
            if args.boot_img:
                if not os.path.isfile(args.boot_img):
                    raise FileNotFoundError(f"Custom boot.img not found: {args.boot_img}")
                zout.write(args.boot_img, "boot.img")
            else:
                zout.writestr("boot.img", zsrc.read("boot.img"))
            zout.writestr("META-INF/com/google/android/updater-script", slim_us.encode("utf-8"))
            zout.write(os.path.join(args.sdat_dir, "system.patch.dat"), "system.patch.dat")
            zout.write(os.path.join(args.sdat_dir, "system.transfer.list"), "system.transfer.list")
            zout.write(
                os.path.join(args.sdat_dir, "system.new.dat.br"),
                "system.new.dat.br",
                compress_type=zipfile.ZIP_STORED,
            )

    with zipfile.ZipFile(tmp_zip, "r") as zver:
        bad = zver.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP CRC error on {bad}")

    os.replace(tmp_zip, args.out_zip)
    h = hashlib.sha256()
    with open(args.out_zip, "rb") as f:
        while chunk := f.read(4 * 1024 * 1024):
            h.update(chunk)
    print(f"Built {args.out_zip} ({os.path.getsize(args.out_zip):,} bytes), SHA256={h.hexdigest().upper()}")


if __name__ == "__main__":
    main()
