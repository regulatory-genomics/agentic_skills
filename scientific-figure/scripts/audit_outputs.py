#!/usr/bin/env python3
"""Verify promised static figure outputs and print their hashes."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("stem", type=Path, help="output stem without extension")
    parser.add_argument("--formats", default="svg,pdf,png")
    args = parser.parse_args()
    formats = [item.strip().lstrip(".") for item in args.formats.split(",") if item.strip()]
    rows = []
    missing = []
    for fmt in formats:
        path = args.stem.with_suffix(f".{fmt}")
        if not path.is_file() or path.stat().st_size == 0:
            missing.append(str(path))
            continue
        rows.append({"path": str(path), "bytes": path.stat().st_size, "sha256": sha256(path)})
    report = {"stem": str(args.stem), "formats": formats, "missing": missing, "files": rows}
    print(json.dumps(report, indent=2))
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
