#!/usr/bin/env python3
"""Read-only public package preflight for BRAINCORE AI."""
from __future__ import annotations

import argparse
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

EXPECTED_SKILLS = {
    "autonomous-work-orchestrator",
    "hluboky-vyzkumnik",
    "host-workspace-operator",
    "independent-quality-assurance",
    "plugin-engineering-assurance",
    "sandbox-python-executor",
    "skill-architect",
    "software-engineering",
    "ai-security-privacy-auditor",
    "mcp-integration-engineering",
}
UPSTREAM_UNVERSIONED = {"host-workspace-operator", "sandbox-python-executor"}
PACKAGE_ROOT_FILES = {
    "README.md",
    "ATTRIBUTIONS.md",
}
PACKAGE_DIRS = {"assets", "docs", "skills"}
LEGACY_TERMS = re.compile(
    r"central[- ]ai[- ]hub|central-ai-hub-core|caih\s+core|kabecore",
    re.IGNORECASE,
)
SECRET_PATTERNS = [
    re.compile(r"\bsk-[A-Za-z0-9]{24,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:api[_-]?key|password|client_secret)\s*[:=]\s*['\"]?[A-Za-z0-9/_+=.-]{24,}"),
]
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(path: Path) -> dict[str, str | None]:
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    front = text[4:end]

    def field(name: str) -> str | None:
        match = re.search(rf"(?m)^{re.escape(name)}:\s*(.*?)\s*$", front)
        if not match:
            return None
        value = match.group(1).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        return value or None

    version = None
    match = re.search(r"(?m)^\s+version:\s*['\"]?([^'\"\s#]+)", front)
    if match:
        version = match.group(1)
    if version is None:
        match = re.search(r"(?m)^version:\s*['\"]?([^'\"\s#]+)", front)
        if match:
            version = match.group(1)
    return {"name": field("name"), "description": field("description"), "version": version}


def interface_for(manifest: dict, target: str) -> dict:
    if target == "agent":
        return manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
    return manifest.get("interface", {})


def load_manifest(root: Path, target: str) -> tuple[dict, dict, Path]:
    path = root / "plugin.json" if target == "agent" else root / ".codex-plugin" / "plugin.json"
    if not path.is_file():
        raise FileNotFoundError(f"Missing {target} manifest: {path}")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    interface = interface_for(manifest, target)
    if not isinstance(interface, dict):
        raise ValueError(f"{path}: interface metadata must be an object")
    return manifest, interface, path


def check_https(value: object, field: str, errors: list[str]) -> None:
    if not isinstance(value, str) or not value:
        fail(errors, f"interface.{field} is missing")
        return
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        fail(errors, f"interface.{field} must be a public HTTPS URL without embedded credentials")


def check_svg(path: Path, errors: list[str], square: bool = False) -> None:
    if not path.is_file():
        fail(errors, f"Missing SVG asset: {path}")
        return
    try:
        tree = ET.parse(path)
    except Exception as exc:
        fail(errors, f"Invalid SVG {path}: {exc}")
        return
    root = tree.getroot()
    if not root.tag.endswith("svg"):
        fail(errors, f"{path}: root element is not svg")
    viewbox = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    if not viewbox:
        fail(errors, f"{path}: missing viewBox")
    if square:
        width = root.attrib.get("width", "").replace("px", "")
        height = root.attrib.get("height", "").replace("px", "")
        if width and height and width != height:
            fail(errors, f"{path}: icon must be square")
        if viewbox:
            try:
                _, _, w, h = [float(x) for x in re.split(r"[ ,]+", viewbox.strip())]
                if w != h:
                    fail(errors, f"{path}: icon viewBox must be square")
            except Exception:
                fail(errors, f"{path}: invalid viewBox")
    for node in root.iter():
        tag = node.tag.split("}")[-1].lower()
        if tag in {"script", "foreignobject", "iframe", "image"}:
            fail(errors, f"{path}: disallowed SVG element {tag}")
        for key, value in node.attrib.items():
            key_l = key.lower()
            if key_l.startswith("on"):
                fail(errors, f"{path}: event handler attribute is not allowed")
            if key_l.endswith("href") and re.match(r"(?i)\s*(?:https?:|data:|javascript:)", value):
                fail(errors, f"{path}: external or data URL in SVG is not allowed")
            if "url(http" in value.lower() or "url(https" in value.lower():
                fail(errors, f"{path}: remote URL reference is not allowed")


def package_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for name in PACKAGE_ROOT_FILES:
        p = root / name
        if p.is_file():
            files.append(p)
    for dirname in PACKAGE_DIRS:
        d = root / dirname
        if d.is_dir():
            for p in d.rglob("*"):
                if p.is_file():
                    files.append(p)
    for p in files:
        if p.is_symlink():
            raise ValueError(f"Symlink is not allowed in package: {p}")
    return files


def check_links(root: Path, files: list[Path], errors: list[str]) -> None:
    markdown_link = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
    html_link = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
    for file in files:
        if file.suffix.lower() not in {".md", ".html"}:
            continue
        try:
            text = file.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            fail(errors, f"Text file is not valid UTF-8: {file}")
            continue
        links = markdown_link.findall(text) + html_link.findall(text)
        for raw in links:
            link = raw.strip().strip("<>")
            if not link or link.startswith("#"):
                continue
            parsed = urlparse(link)
            if parsed.scheme or parsed.netloc:
                continue
            path_part = link.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            target = (file.parent / path_part).resolve()
            try:
                target.relative_to(root.resolve())
            except ValueError:
                fail(errors, f"Relative link escapes package root: {file.relative_to(root)} -> {link}")
                continue
            if not target.exists():
                fail(errors, f"Broken relative link: {file.relative_to(root)} -> {link}")


def validate(root: Path, target: str, listing_path: Path | None) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    root = root.resolve()
    manifest, interface, manifest_path = load_manifest(root, target)

    agent_path = root / "plugin.json"
    codex_path = root / ".codex-plugin" / "plugin.json"
    if agent_path.is_file() and codex_path.is_file():
        warnings.append("Source checkout contains both manifests; the target-specific packager must exclude the other manifest.")
        agent_manifest = json.loads(agent_path.read_text(encoding="utf-8"))
        codex_manifest = json.loads(codex_path.read_text(encoding="utf-8"))
        agent_interface = interface_for(agent_manifest, "agent")
        codex_interface = interface_for(codex_manifest, "codex")
        if agent_manifest.get("name") != codex_manifest.get("name") or agent_manifest.get("version") != codex_manifest.get("version") or agent_manifest.get("description") != codex_manifest.get("description") or agent_interface != codex_interface:
            fail(errors, "Agent and Codex manifests are not aligned.")
        if codex_manifest.get("skills") not in ("./skills", "skills"):
            fail(errors, "Codex manifest must point to the packaged skills directory.")
    elif target == "agent" and codex_path.exists():
        fail(errors, "Agent package must not contain the Codex manifest.")
    elif target == "codex" and agent_path.exists():
        fail(errors, "Codex package must not contain the Agent Plugin root manifest.")

    if manifest.get("name") != "braincore-ai":
        fail(errors, "Manifest name must be braincore-ai.")
    if manifest.get("version") != "0.3.13":
        fail(errors, "Manifest version must be 0.3.13 for this release candidate.")
    if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
        fail(errors, "Top-level manifest description is required.")

    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        value = interface.get(field)
        if not isinstance(value, str) or not value.strip():
            fail(errors, f"interface.{field} is required.")
        elif len(value) > limit:
            fail(errors, f"interface.{field} exceeds {limit} characters.")

    if interface.get("category") != "Developer Tools":
        fail(errors, "interface.category must be Developer Tools.")
    capabilities = interface.get("capabilities")
    if not isinstance(capabilities, list) or not 1 <= len(capabilities) <= 5:
        fail(errors, "interface.capabilities must contain 1 to 5 entries.")
    elif any(not isinstance(x, str) or not x.strip() or len(x) > 120 or "\n" in x for x in capabilities):
        fail(errors, "Each capability must be a non-empty one-line string of at most 120 characters.")

    prompts = interface.get("defaultPrompt")
    if not isinstance(prompts, list) or not 1 <= len(prompts) <= 3:
        fail(errors, "interface.defaultPrompt must contain 1 to 3 prompts.")
    elif any(not isinstance(x, str) or not x.strip() or len(x) > 128 or "\n" in x or re.search(r"(?<![A-Za-z0-9._%+-])@[A-Za-z0-9_-]+", x) for x in prompts):
        fail(errors, "Starter prompts must be one-line strings of at most 128 characters and contain no app mentions.")

    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        check_https(interface.get(field), field, errors)

    for field in ("brandColor", "brandColorDark"):
        value = interface.get(field)
        if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
            fail(errors, f"interface.{field} must be a six-digit hex color.")

    for field in ("logo", "composerIcon"):
        value = interface.get(field)
        if not isinstance(value, str) or not value.startswith("./"):
            fail(errors, f"interface.{field} must be a relative path prefixed with ./")
        else:
            candidate = (root / value[2:]).resolve()
            if not candidate.is_file():
                fail(errors, f"interface.{field} asset is missing: {value}")
            elif candidate.suffix.lower() == ".svg":
                check_svg(candidate, errors, square=True)

    for asset in ("assets/icon.svg", "assets/logo-light.svg", "assets/logo-dark.svg"):
        check_svg(root / asset, errors, square=(asset == "assets/icon.svg"))
    if not (root / "assets/brand-rationale.md").is_file():
        fail(errors, "Missing assets/brand-rationale.md")

    skills_dir = root / "skills"
    actual = {p.name for p in skills_dir.iterdir() if p.is_dir()} if skills_dir.is_dir() else set()
    if actual != EXPECTED_SKILLS:
        fail(errors, f"Skill directory set mismatch. Expected {sorted(EXPECTED_SKILLS)}, found {sorted(actual)}.")

    for skill in sorted(EXPECTED_SKILLS):
        d = skills_dir / skill
        primary = d / "SKILL.md"
        if not primary.is_file():
            fail(errors, f"Missing {skill}/SKILL.md")
            continue
        try:
            metadata = parse_frontmatter(primary)
        except Exception as exc:
            fail(errors, str(exc))
            continue
        if metadata["name"] != skill:
            fail(errors, f"{primary}: name must match directory {skill}.")
        if not metadata["description"]:
            fail(errors, f"{primary}: description is required.")
        version = metadata["version"]
        if skill in UPSTREAM_UNVERSIONED:
            if version is not None:
                fail(errors, f"{primary}: preserve upstream versionless metadata; do not invent a version.")
        elif not version or not SEMVER.fullmatch(version):
            fail(errors, f"{primary}: BRAINCORE-authored Skill requires a semantic metadata.version.")
        for required in ("README.md", "CHANGELOG.md", "translations/cs/SKILL.md", "translations/cs/README.md", "translations/cs/CHANGELOG.md"):
            if not (d / required).is_file():
                fail(errors, f"Missing {skill}/{required}")
        translated = d / "translations/cs/SKILL.md"
        if translated.is_file():
            try:
                cs = parse_frontmatter(translated)
                if cs["name"] != skill:
                    fail(errors, f"{translated}: translated name does not match {skill}.")
                if not cs["description"]:
                    fail(errors, f"{translated}: Czech description is required.")
                if skill not in UPSTREAM_UNVERSIONED and cs["version"] != version:
                    fail(errors, f"{translated}: Czech Skill version must match primary version {version}.")
                if skill in UPSTREAM_UNVERSIONED and cs["version"] is not None:
                    fail(errors, f"{translated}: do not invent an upstream version.")
            except Exception as exc:
                fail(errors, str(exc))

    registry_path = skills_dir / "autonomous-work-orchestrator" / "references" / "specialist-registry.json"
    if registry_path.is_file():
        try:
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            specialists = registry.get("specialists", [])
            support = registry.get("support_skills", [])
            coordinators = [item for item in specialists if item.get("routing_role") == "coordinator"]
            workers = [item for item in specialists if item.get("routing_role") == "worker-specialist" and item.get("dispatchable") is True]
            expected_workers = EXPECTED_SKILLS - UPSTREAM_UNVERSIONED - {"autonomous-work-orchestrator"}
            if len(coordinators) != 1 or coordinators[0].get("id") != "autonomous-work-orchestrator" or coordinators[0].get("dispatchable") is not False:
                fail(errors, "Registry must contain exactly one non-dispatchable Orchestrator coordinator.")
            if {item.get("id") for item in workers} != expected_workers:
                fail(errors, "Registry dispatchable specialist set does not match packaged first-party specialists.")
            if {item.get("id") for item in support} != UPSTREAM_UNVERSIONED or any(item.get("dispatchable") is not False for item in support):
                fail(errors, "Registry support utilities must match the two non-dispatchable upstream utilities.")
            for item in specialists + support:
                package = item.get("package")
                if not package:
                    fail(errors, f"Registry entry {item.get('id')} has no package path.")
                    continue
                target_path = (registry_path.parent / package).resolve()
                if not target_path.is_file():
                    fail(errors, f"Registry package path does not resolve: {item.get('id')} -> {package}")
        except Exception as exc:
            fail(errors, f"Invalid specialist registry: {exc}")
    else:
        fail(errors, "Missing specialist registry.")

    files = package_files(root)
    check_links(root, files, errors)
    for file in files:
        if file.suffix.lower() not in {".md", ".html", ".json", ".yaml", ".yml", ".svg", ".txt"}:
            continue
        try:
            content = file.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            fail(errors, f"Invalid UTF-8 text file: {file.relative_to(root)}")
            continue
        if LEGACY_TERMS.search(content):
            fail(errors, f"Legacy internal branding found in {file.relative_to(root)}.")
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                fail(errors, f"Possible secret pattern found in {file.relative_to(root)}.")
                break

    if listing_path is None:
        candidate = root / "submission" / "listing.json"
        if candidate.is_file():
            listing_path = candidate
    if listing_path is not None and listing_path.is_file():
        listing = json.loads(listing_path.read_text(encoding="utf-8"))
        for key in ("name", "subtitle", "description", "category", "developerName", "websiteURL", "customerSupportURL", "privacyPolicyURL", "termsOfServiceURL", "version", "packageName"):
            if not isinstance(listing.get(key), str) or not listing[key].strip():
                fail(errors, f"Directory listing override is missing {key}.")
        for key in ("websiteURL", "customerSupportURL", "privacyPolicyURL", "termsOfServiceURL"):
            value = listing.get(key, "")
            if urlparse(value).scheme != "https" or not urlparse(value).netloc:
                fail(errors, f"Directory listing {key} must be HTTPS.")
        if len(listing.get("starterPrompts", [])) > 3:
            fail(errors, "Directory listing has more than three starter prompts.")
        if listing.get("capabilities") != capabilities:
            fail(errors, "Directory listing capabilities do not match the manifest.")
    else:
        warnings.append("No directory listing override supplied; portal-only metadata is not fully represented.")

    if not (root / "README.md").is_file() or not (root / "ATTRIBUTIONS.md").is_file():
        fail(errors, "README.md and ATTRIBUTIONS.md must be present in the package.")
    if not (root / "docs" / "privacy.html").is_file() or not (root / "docs" / "terms.html").is_file():
        fail(errors, "Privacy and terms pages must be included.")

    return {
        "target": target,
        "root": str(root),
        "manifest": str(manifest_path.relative_to(root)),
        "version": manifest.get("version"),
        "skill_count": len(actual),
        "package_file_count": len(files) + 1,
        "errors": errors,
        "warnings": warnings,
        "status": "PASS" if not errors else "FAIL",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("agent", "codex"), required=True)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--listing", type=Path)
    args = parser.parse_args()
    result = validate(args.root, args.target, args.listing)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
