#!/usr/bin/env python3
"""Write the entry image to /output/entry.png (or argv[1]/entry.png).

The picture ships beside this file in the repo snapshot; the program
copies it byte for byte after checking the PNG signature and the
1 MiB size gate.
"""

import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{source} is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{source} is {len(data)} bytes, over the 1 MiB gate")

    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
