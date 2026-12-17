#!/usr/bin/env python3
"""Convert raw system_mod.img into sparse (DONT_CARE free blocks), Oreo v4
system.new.dat + system.transfer.list, verify SHA256 round-trip via sdat2img.py,
and compress with brotli -q 6 to system.new.dat.br.
"""

import argparse
import hashlib
import os
import re
import struct
import subprocess

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BLK_SZ = 4096
MAX_RAW_BLOCKS = 16384


def get_free_block_mask(img_path, total_blocks):
    proc = subprocess.run(["dumpe2fs", img_path], capture_output=True, text=True, check=True)
    header_free = None
    free_mask = bytearray(total_blocks)
    in_header = True
    for line in proc.stdout.splitlines():
        if line.startswith("Group "):
            in_header = False
        if in_header and line.startswith("Free blocks:"):
            header_free = int(line.split(":")[1].strip())
        elif not in_header:
            m = re.search(r"Free blocks:\s*(.+)$", line)
            if m and m.group(1).strip():
                for tok in m.group(1).split(","):
                    tok = tok.strip()
                    if "-" in tok:
                        a, b = map(int, tok.split("-"))
                        free_mask[a : b + 1] = b"\x01" * (b + 1 - a)
                    elif tok:
                        free_mask[int(tok)] = 1
    if free_mask.count(1) != header_free:
        raise RuntimeError(f"Free block count mismatch: {free_mask.count(1)} vs {header_free}")
    return free_mask


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(4 * 1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def build_sparse(raw_path, sparse_path, free_mask):
    total_bytes = os.path.getsize(raw_path)
    total_blocks = total_bytes // BLK_SZ
    zero_blk = b"\x00" * BLK_SZ
    chunks = []
    cur_type, cur_start, cur_count = None, 0, 0

    with open(raw_path, "rb") as f:
        for b in range(total_blocks):
            is_zero = (f.read(BLK_SZ) == zero_blk)
            if free_mask[b]:
                if not is_zero:
                    raise RuntimeError(f"Non-zero free block at {b}; run zerofree first")
                ctype = 0xCAC3  # DONT_CARE
            else:
                ctype = 0xCAC2 if is_zero else 0xCAC1  # FILL0 / RAW

            if ctype == cur_type and not (ctype == 0xCAC1 and cur_count >= MAX_RAW_BLOCKS):
                cur_count += 1
            else:
                if cur_count:
                    chunks.append((cur_type, cur_start, cur_count))
                cur_type, cur_start, cur_count = ctype, b, 1
        if cur_count:
            chunks.append((cur_type, cur_start, cur_count))

    with open(raw_path, "rb") as fin, open(sparse_path, "wb") as fout:
        fout.write(struct.pack("<I4H4I", 0xED26FF3A, 1, 0, 28, 12, BLK_SZ, total_blocks, len(chunks), 0))
        for ctype, start_blk, count in chunks:
            if ctype == 0xCAC3:
                fout.write(struct.pack("<2H2I", 0xCAC3, 0, count, 12))
            elif ctype == 0xCAC2:
                fout.write(struct.pack("<2H3I", 0xCAC2, 0, count, 16, 0))
            else:
                fout.write(struct.pack("<2H2I", 0xCAC1, 0, count, 12 + count * BLK_SZ))
                fin.seek(start_blk * BLK_SZ)
                rem = count * BLK_SZ
                while rem > 0:
                    buf = fin.read(min(rem, 4 * 1024 * 1024))
                    fout.write(buf)
                    rem -= len(buf)


def main():
    parser = argparse.ArgumentParser(description="Pack system_mod.img into Oreo v4 brotli image.")
    parser.add_argument("--mod-img", default=os.path.join(REPO_ROOT, "work", "stage_slim", "system_mod.img"))
    parser.add_argument("--sparse-img", default=os.path.join(REPO_ROOT, "work", "stage_slim", "system_mod.simg"))
    parser.add_argument("--out-dir", default=os.path.join(REPO_ROOT, "work", "stage_slim", "out"))
    parser.add_argument("--quality", type=int, default=6)
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    img2sdat = os.path.join(REPO_ROOT, "scripts", "img2sdat", "img2sdat.py")
    sdat2img = os.path.join(REPO_ROOT, "scripts", "sdat2img.py")

    total_blocks = os.path.getsize(args.mod_img) // BLK_SZ
    free_mask = get_free_block_mask(args.mod_img, total_blocks)
    build_sparse(args.mod_img, args.sparse_img, free_mask)

    for fn in ("system.new.dat", "system.patch.dat", "system.transfer.list", "system.new.dat.br"):
        fp = os.path.join(args.out_dir, fn)
        if os.path.exists(fp):
            os.remove(fp)

    subprocess.run(["python3", img2sdat, args.sparse_img, "-o", args.out_dir, "-v", "4", "-p", "system"], check=True)

    tl = os.path.join(args.out_dir, "system.transfer.list")
    nd = os.path.join(args.out_dir, "system.new.dat")
    rt_img = os.path.join(args.out_dir, "_verify_roundtrip.img")
    if os.path.exists(rt_img):
        os.remove(rt_img)
    subprocess.run(["python3", sdat2img, tl, nd, rt_img], check=True)
    mod_sz = os.path.getsize(args.mod_img)
    if os.path.getsize(rt_img) < mod_sz:
        with open(rt_img, "r+b") as f:
            f.truncate(mod_sz)
    if sha256_file(args.mod_img) != sha256_file(rt_img):
        raise RuntimeError("Round-trip SHA256 mismatch between system_mod.img and sdat2img output!")
    subprocess.run(["e2fsck", "-f", "-n", rt_img], check=True)
    os.remove(rt_img)

    br = os.path.join(args.out_dir, "system.new.dat.br")
    subprocess.run(["brotli", "-q", str(args.quality), "-f", nd, "-o", br], check=True)
    subprocess.run(["brotli", "-t", br], check=True)
    print(f"Verified system.new.dat.br ({os.path.getsize(br):,} bytes) ready.")


if __name__ == "__main__":
    main()
