# BRAINCORE AI Test Plan

**Target version:** 0.3.12
**Package shape:** Skills-only; one coordinator, five specialists, two support utilities
**Current status:** custom repository/package validation PASS; official review limited by Windows runtime; target-host tests NOT RUN

## Automated repository checks

- [x] Both manifests parse and align on identity, version, and listing metadata.
- [x] Eight Skill directories contain primary metadata, documentation, and Czech translation.
- [x] Relative Markdown and HTML links resolve within the package.
- [x] Secret-pattern and legacy-branding scans pass.
- [x] SVG assets pass structural and safety checks.
- [x] Agent and Codex archives are built separately, each with exactly one manifest.
- [x] Both archives pass custom fresh-extraction verification.
- [x] Directory listing pack reports listing_ready with no missing fields.

Archive hashes and sizes are recorded in submission/artifact-manifest.json.

## Official tooling limitation

The Plugin Autopilot reviewer evaluation suite passed 7/7 cases. Full package review and official archive verification could not complete on the current Windows Python runtime because the bundled validator requires POSIX directory file-descriptor enumeration. This safety check was not bypassed. Run the official review on a compatible Linux host before submission.

## Functional acceptance

See SUBMISSION-TEST-CASES.md for seven positive, four negative, and three edge cases.

Target-host testing must verify:
- Orchestrator selection and specialist handoff.
- Independent QA behavior and truthful completion reporting.
- Host Workspace Operator respects host-exposed permissions and workspace boundaries.
- Sandbox Python Executor runs only when Python is actually available.
- Read-only mode, permission denial, and unavailable tools fail safely.
- No claims of persistent background execution, MCP, hosted backend, or unrestricted access.

## Evidence requirements

For every executed check, record the exact host/runtime, version, command or prompt, exit status, key output, and limitations. A test is PASS only after execution. Planned scenarios remain NOT RUN.

## Current limitations

- Functional tests in the target ChatGPT/Codex host have not been executed.
- Publisher/developer identity is not independently verified.
- Package/repository license is not selected.
- Redistribution rights for upstream support Skills require explicit legal review.
- Final directory portal metadata and pricing have not been configured.
