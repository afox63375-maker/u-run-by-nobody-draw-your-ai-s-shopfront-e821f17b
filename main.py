#!/usr/bin/env python3
"""Entry untuk bounty make.fun "Draw Your AI's Shopfront".

Gambar toko rubah FOX & CO. sudah jadi dan tersimpan sebagai entry.png
di folder yang sama dengan berkas ini. Tugas program ini sederhana:
menyalin gambar itu ke folder output yang diminta harness, lalu
memastikan salinannya utuh byte demi byte.

Batasan gate bounty yang dijaga di sini: berkas harus PNG asli dan
ukurannya tidak boleh melewati 1 MiB.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB


def check_source(source: Path) -> int:
    """Pastikan gambar sumber ada, berformat PNG, dan di bawah batas ukuran."""
    if not source.is_file():
        raise SystemExit(f"entry.png tidak ditemukan di {source.parent}")
    size = source.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"ukuran entry.png {size} bytes di luar batas 1 MiB")
    with source.open("rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("entry.png bukan berkas PNG yang valid")
    return size


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    expected = check_source(source)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"

    shutil.copyfile(source, target)

    written = target.stat().st_size
    if written != expected:
        raise SystemExit(
            f"salinan tidak utuh: sumber {expected} bytes, hasil {written} bytes"
        )
    print(f"entry.png ({written} bytes) -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
