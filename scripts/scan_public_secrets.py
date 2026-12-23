#!/usr/bin/env python3
"""Bounded static scan for common secret patterns in the public working tree."""
from __future__ import annotations
import argparse
import re
from pathlib import Path

PATTERNS = {
    "provider_token": re.compile(r"\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{20,})\b"),
    "aws_access_key_id": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private_key_header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "quoted_credential_assignment": re.compile(r"(?i)\b(?:api[_-]?key|client[_-]?secret|password|access[_-]?token|refresh[_-]?token)\s*[:=]\s*['\"][A-Za-z0-9/_+=.-]{20,}['\"]"),
}
EXCLUDED_DIRS = {".git", "dist", "__pycache__", ".venv", "node_modules"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".py", ".js", ".ts", ".html", ".xml", ".sh", ".ps1", ".env", ".ini", ".cfg"}

def scan_text(text: str) -> list[str]:
    return [name for name, pattern in PATTERNS.items() if pattern.search(text)]

def scan_tree(root: Path) -> list[tuple[str, str]]:
    findings = []
    for path in root.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {".env", ".npmrc", ".pypirc"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        findings.extend((path.relative_to(root).as_posix(), category) for category in scan_text(content))
    return findings

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    root = parser.parse_args().root.resolve()
    findings = scan_tree(root)
    if findings:
        for path, category in findings:
            print(f"FAIL: possible {category} in {path}")
        print(f"Found {len(findings)} possible secret pattern(s). Values are intentionally not printed.")
        return 1
    print("PASS: no configured secret patterns found in the scanned working tree.")
    print("Scope excludes Git history, GitHub settings/secrets, binary assets, generated archives, and excluded directories.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
