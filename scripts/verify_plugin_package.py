#!/usr/bin/env python3
"""Verify a BRAINCORE AI archive after a fresh extraction."""
from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from validate_public_package import validate

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("agent", "codex"), required=True)
    parser.add_argument("--archive", type=Path, required=True)
    args = parser.parse_args()
    archive_path = args.archive.resolve()
    if not archive_path.is_file():
        parser.error(f"Archive not found: {archive_path}")

    expected_manifest = "plugin.json" if args.target == "agent" else ".codex-plugin/plugin.json"
    with zipfile.ZipFile(archive_path) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(set(names)):
            raise ValueError("Archive contains duplicate paths.")
        for info in infos:
            path = PurePosixPath(info.filename)
            if path.is_absolute() or ".." in path.parts or "\\" in info.filename:
                raise ValueError(f"Unsafe archive path: {info.filename}")
            mode = (info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                raise ValueError(f"Symlink entry is not allowed: {info.filename}")
        manifests = [n for n in names if n in {"plugin.json", ".codex-plugin/plugin.json"}]
        if manifests != [expected_manifest]:
            raise ValueError(f"Expected exactly {expected_manifest}, found {manifests}")
        with tempfile.TemporaryDirectory(prefix=f"braincore-{args.target}-verify-") as temp:
            stage = Path(temp)
            archive.extractall(stage)
            result = validate(stage, args.target, ROOT / "submission" / "listing.json")
            if result["errors"]:
                print(json.dumps(result, indent=2))
                return 1

    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    output = {
        "status": "PASS",
        "target": args.target,
        "archive": str(archive_path),
        "bytes": archive_path.stat().st_size,
        "files": len(names),
        "manifest_paths": manifests,
        "sha256": digest,
        "fresh_extraction_validation": result,
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
