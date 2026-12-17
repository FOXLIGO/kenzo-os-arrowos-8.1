#!/usr/bin/env python3
"""Package built Kenzo-OS Image.gz-dtb into a clean AnyKernel3 flashable ZIP."""

import argparse
import shutil
import zipfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", type=Path, required=True, help="Path to Image.gz-dtb")
    parser.add_argument("--ak3-dir", type=Path, required=True, help="Path to clean osm0sis AnyKernel3 checkout")
    parser.add_argument(
        "--anykernel-sh",
        type=Path,
        default=Path(__file__).resolve().parent / "anykernel3" / "anykernel.sh",
        help="Path to Kenzo-OS anykernel.sh overlay",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("builds/Kenzo-OS-Kernel-v1.0-kenzo-AK3.zip"),
        help="Output ZIP path",
    )
    return parser.parse_args()


def normalize_lf(path: Path) -> bytes:
    raw = path.read_bytes()
    if b"\r\n" in raw:
        raw = raw.replace(b"\r\n", b"\n")
    assert b"\r" not in raw, f"Standalone CR found in {path}"
    return raw


def build_zip(image_path: Path, ak3_dir: Path, anykernel_sh: Path, out_zip: Path) -> None:
    if not image_path.is_file():
        raise FileNotFoundError(f"Kernel image not found: {image_path}")
    if not (ak3_dir / "tools" / "ak3-core.sh").is_file():
        raise FileNotFoundError(f"Invalid AnyKernel3 directory: {ak3_dir}")
    if not anykernel_sh.is_file():
        raise FileNotFoundError(f"anykernel.sh not found: {anykernel_sh}")

    skip_top = {".git", ".github"}
    skip_rel = {
        Path("anykernel.sh"),
        Path("modules/system/lib/modules/placeholder"),
        Path("patch/placeholder"),
        Path("ramdisk/placeholder"),
    }
    lf_names = {"anykernel.sh", "ak3-core.sh", "update-binary", "updater-script"}

    out_zip.parent.mkdir(parents=True, exist_ok=True)
    if out_zip.exists():
        out_zip.unlink()

    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for item in sorted(ak3_dir.rglob("*")):
            if not item.is_file():
                continue
            rel = item.relative_to(ak3_dir)
            if rel.parts[0] in skip_top or rel in skip_rel:
                continue
            arc = rel.as_posix()
            data = normalize_lf(item) if item.name in lf_names else item.read_bytes()
            zi = zipfile.ZipInfo(arc)
            zi.compress_type = zipfile.ZIP_DEFLATED
            is_exec = item.suffix == ".sh" or arc.startswith("tools/") or item.name == "update-binary"
            zi.external_attr = (0o755 if is_exec else 0o644) << 16
            zf.writestr(zi, data)

        for arc, data, mode in (
            ("anykernel.sh", normalize_lf(anykernel_sh), 0o755),
            ("Image.gz-dtb", image_path.read_bytes(), 0o644),
        ):
            zi = zipfile.ZipInfo(arc)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = mode << 16
            zf.writestr(zi, data)

    with zipfile.ZipFile(out_zip, "r") as zf:
        bad = zf.testzip()
        assert bad is None, f"Corrupt zip entry: {bad}"
        for name in zf.namelist():
            if Path(name).name in lf_names:
                assert b"\r" not in zf.read(name), f"CR found inside {name}"
        print(f"Created {out_zip} ({out_zip.stat().st_size:,} bytes, {len(zf.namelist())} files)")


def main() -> None:
    args = parse_args()
    build_zip(args.image, args.ak3_dir, args.anykernel_sh, args.out)


if __name__ == "__main__":
    main()
