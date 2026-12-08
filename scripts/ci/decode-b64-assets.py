#!/usr/bin/env python3
"""Decode base64-encoded binary assets shipped as text files.

The GitHub snapshot upload used for this repository can only carry UTF-8
text, so binary assets (icons, provider logos, installer theme bundle) are
stored next to their target path with a `.b64` suffix. This script restores
each one to its real path and removes the `.b64` file. Run from anywhere;
paths are resolved relative to the repository root (two levels up).
"""
import base64
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = pathlib.Path(__file__).resolve().with_name("b64-assets.txt")


def main() -> int:
    entries = [
        line.strip()
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    for rel in entries:
        target = ROOT / rel
        encoded = pathlib.Path(str(target) + ".b64")
        if not encoded.is_file():
            print(f"missing encoded asset: {encoded}", file=sys.stderr)
            return 1
        data = base64.b64decode(encoded.read_text(encoding="ascii"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        encoded.unlink()
        print(f"decoded {rel} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
