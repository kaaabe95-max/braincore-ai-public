# SKILL ARCHITECT

- **Identifier:** `skill-architect`
- **Version:** `1.3.0`
- **Status:** Repository-validated; target-platform functional testing not yet verified
- **Category:** Skill design, governance, and quality engineering

## Purpose

Designs, creates, validates, documents, and maintains reusable AI Skills. It checks for overlap with an available catalog, prepares a complete package, and applies explicit quality, safety, versioning, and release criteria.

## Main capabilities

- Analyze a Skill request and define its scope.
- Compare the request with an available catalog and avoid unnecessary duplicates.
- Decide whether to create a new Skill or extend an existing one.
- Design platform-aware, tool-aware, and security-aware instructions.
- Produce the required package files and test scenarios.
- Check metadata, links, versioning, safety, and catalog consistency.
- Prepare a truthful release report.

## Package contents

- `SKILL.md` — complete operating instructions.
- `README.md` — package overview and usage notes.
- `CHANGELOG.md` — version history.
- `references/CENTRAL-AI-HUB-STANDARD.md` — bundled Skill quality and governance standard.
- `references/QUALITY-CHECKLIST.md` — bundled review checklist.
- `references/SKILL-TEMPLATE.md` — reusable package template.
- `tests/skill-architect-scenarios.md` — functional test specifications.

## Requirements and limitations

The Skill can inspect an external catalog, repository, or platform only when the active environment provides the necessary access and tools. If a catalog or reference is unavailable, it must state that limitation and must not claim a completed duplicate or compatibility check.

Markdown portability does not prove automatic activation or functional compatibility. Test status must remain **NOT TESTED** until scenarios are actually executed in a named environment.

## Compatibility

- **Portable source:** Markdown instructions are designed to be platform-neutral.
- **Imported / Recognized / Functionally tested / Verified compatible:** Not yet verified by this package.
- Platform-specific installation and activation must be checked against current official documentation.

## Quality status

**PASS WITH LIMITATIONS — repository-validated.** The package passed repository metadata, structure, and relative-link validation. Functional scenarios remain NOT TESTED in a target platform. Platform import, recognition, activation, and compatibility are not verified.

## Files

- [SKILL.md](./SKILL.md)
- [CHANGELOG.md](./CHANGELOG.md)
- [Functional scenarios](../../tests/skill-architect-scenarios.md)
- [Bundled standard](./references/CENTRAL-AI-HUB-STANDARD.md)
- [Quality checklist](./references/QUALITY-CHECKLIST.md)
- [Skill template](./references/SKILL-TEMPLATE.md)
