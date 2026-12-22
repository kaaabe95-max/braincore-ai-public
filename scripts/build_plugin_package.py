#!/usr/bin/env python3
"""Build a deterministic single-manifest BRAINCORE AI plugin archive."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tempfile
import zipfile
from pathlib import Path

from validate_public_package import validate

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = (
    "README.md",
    "ATTRIBUTIONS.md",
)
DIRECTORIES = ("assets", "docs", "skills")


def stage_package(target: str, destination: Path) -> None:
    for name in ROOT_FILES:
        source = ROOT / name
        if not source.is_file():
            raise FileNotFoundError(f"Required package file missing: {source}")
        shutil.copy2(source, destination / name)
    for name in DIRECTORIES:
        source = ROOT / name
        if not source.is_dir():
            raise FileNotFoundError(f"Required package directory missing: {source}")
        shutil.copytree(source, destination / name)
    license_file = ROOT / "LICENSE"
    if license_file.is_file():
        shutil.copy2(license_file, destination / "LICENSE")
    if target == "agent":
        shutil.copy2(ROOT / "plugin.json", destination / "plugin.json")
    else:
        manifest_dir = destination / ".codex-plugin"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / ".codex-plugin" / "plugin.json", manifest_dir / "plugin.json")


def write_deterministic_zip(stage: Path, output: Path) -> dict:
    output.parent.mkdir(parents=True, exist_ok=True)
    entries = sorted(p for p in stage.rglob("*") if p.is_file())
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in entries:
            relative = path.relative_to(stage).as_posix()
            info = zipfile.ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (0o100644 & 0xFFFF) << 16
            info.flag_bits |= 0x800
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    with zipfile.ZipFile(output) as archive:
        names = archive.namelist()
    manifests = [n for n in names if n == "plugin.json" or n == ".codex-plugin/plugin.json"]
    return {
        "archive": str(output),
        "bytes": output.stat().st_size,
        "files": len(names),
        "manifest_paths": manifests,
        "sha256": digest,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("agent", "codex"), required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    source_check = validate(ROOT, args.target, ROOT / "submission" / "listing.json")
    if source_check["errors"]:
        print(json.dumps(source_check, indent=2))
        return 1

    manifest_path = ROOT / "plugin.json" if args.target == "agent" else ROOT / ".codex-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    version = manifest["version"]
    default_name = f"braincore-ai-{args.target}-plugin-{version}.zip"
    output = args.output or (ROOT / "dist" / default_name)
    if not output.is_absolute():
        output = ROOT / output

    with tempfile.TemporaryDirectory(prefix=f"braincore-{args.target}-stage-") as temp:
        stage = Path(temp)
        stage_package(args.target, stage)
        stage_check = validate(stage, args.target, ROOT / "submission" / "listing.json")
        if stage_check["errors"]:
            print(json.dumps(stage_check, indent=2))
            return 1
        result = write_deterministic_zip(stage, output)

    expected_manifest = "plugin.json" if args.target == "agent" else ".codex-plugin/plugin.json"
    if result["manifest_paths"] != [expected_manifest]:
        raise RuntimeError(f"Archive must contain exactly {expected_manifest}, got {result['manifest_paths']}")
    print(json.dumps({"status": "PASS", "target": args.target, "source_validation": source_check, "stage_validation": stage_check, **result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
