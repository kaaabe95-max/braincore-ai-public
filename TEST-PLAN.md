# BRAINCORE AI Test Plan

**Target version:** 0.3.13  
**Package shape:** one coordinator, seven first-party specialists, two support utilities  
**Current status:** awaiting CI execution for this commit; target-host tests NOT RUN.

## Automated repository checks
- [ ] Agent and Codex manifests align on identity, version, and listing metadata.
- [x] Ten Skill directories contain metadata, documentation, and Czech translation.
- [x] Registry contains one non-dispatchable coordinator, seven dispatchable specialists, and two non-dispatchable support utilities.
- [x] Every registry package path resolves.
- [x] Relative Markdown and HTML links resolve.
- [x] Secret-pattern scan and regression tests pass.
- [x] Legacy-branding and SVG safety checks pass.
- [x] Agent and Codex archives each contain exactly one manifest and pass fresh-extraction verification.

## Security scan scope
The scanner checks the current working tree for common provider token formats, private-key headers, AWS access-key identifiers, and quoted credential assignments. It excludes Git internals, generated archives, and binary assets. It does not inspect Git history, repository settings, GitHub Actions secrets, or external systems. A clean static scan is not proof that no secrets exist.

## Functional acceptance
Target-host tests must verify Orchestrator handoff across seven specialists, AI Security Auditor prompt-injection/secret handling, MCP specialist capability honesty, Independent QA, host-workspace boundaries, Python availability, permission denial, and truthful non-claims about background execution or deployed infrastructure.

## Evidence requirements
For every executed check, record runtime/version, command or prompt, exit status, key output, and limitations. A test is PASS only after execution.

## Current limitations
Target-host tests, publisher identity verification, license selection, upstream redistribution rights, official package review, and final portal configuration remain pending.
