#!/usr/bin/env python3
"""Update version.json with real APK size and SHA-256 checksum."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Update version.json from a built APK.")
    parser.add_argument("--apk", required=True, help="Path to the signed APK file.")
    parser.add_argument("--version-name", required=True, help="e.g. v1.0.0")
    parser.add_argument("--version-code", required=True, type=int, help="Strictly increasing integer.")
    parser.add_argument("--min-supported-version-code", type=int, default=1)
    parser.add_argument("--force-update", action="store_true")
    parser.add_argument("--changelog", required=True)
    parser.add_argument("--url", action="append", default=[], help="Download URL (repeatable).")
    parser.add_argument("--manifest", default=str(Path(__file__).resolve().parent.parent / "version.json"))
    args = parser.parse_args()

    apk_path = Path(args.apk)
    if not apk_path.is_file():
        raise SystemExit(f"APK not found: {apk_path}")

    size_bytes = apk_path.stat().st_size
    digest = sha256_file(apk_path)

    manifest_path = Path(args.manifest)
    payload = {
        "version_code": args.version_code,
        "version_name": args.version_name,
        "force_update": args.force_update,
        "min_supported_version_code": args.min_supported_version_code,
        "apk_size_bytes": size_bytes,
        "sha256": digest,
        "changelog": args.changelog,
        "apk_urls": args.url,
    }
    manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    print(f"Updated {manifest_path} (size={size_bytes}, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
