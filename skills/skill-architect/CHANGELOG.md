# Changelog

## [1.3.1] - 2026-12-22

### Changed
- Renamed the bundled standard path to BRAINCORE-AI-STANDARD.md to align the package with its current product identity.
- Added a narrow, documented exception for versionless upstream support utilities while preserving mandatory versioning for BRAINCORE-authored Skills.
- Clarified provenance and versioning requirements for baseline utility packages.

## [1.3.0] - 2026-12-20

### Changed
- Added an English primary version for the international BRAINCORE AI package.
- Preserved Czech source and reference documents under `translations/cs/`.
- Clarified catalog, access, and compatibility limitations for standalone use.

## [1.2.0] - 2026-12-20

### Added
- Bundled the BRAINCORE AI Standard, quality checklist, Skill template, and functional scenarios so the Skill package is self-contained.

### Changed
- Clarified fallback behavior when a current catalog or newer standard is unavailable.
- Removed repository-internal links and development-only references from customer-facing package documentation.

## [1.1.0] - 2026-12-19

### Added
- Proactive kickoff and complete package mapping before editing individual Skill files.
- Review-ready baseline package workflow with a clear distinction between repository validation and target-platform testing.

## [1.0.0] - 2026-12-18

### Added
- Initial Skill design and lifecycle workflow.
- Catalog duplicate analysis and NEW / EXTEND / NO NEW SKILL decision.
- Standard-aligned package creation and quality checks.
- Functional scenario planning and truthful test-status reporting.
- Versioning, release reporting, and safe repository handoff rules.

### Verification
- Initial Skill package added to the BRAINCORE AI catalog.
- Automated repository structure and metadata validation: PASS.
- Functional scenarios: NOT TESTED in a target platform.
- Target-platform compatibility: NOT VERIFIED.
