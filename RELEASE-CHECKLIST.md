# BRAINCORE AI 0.3.12 — Release Checklist

**Status:** PREPARATION ONLY · NOT SUBMITTED · NOT PUBLISHED
**Target pricing:** Free, pending final portal configuration
**Private version:** preserved separately; this public preparation branch does not modify it.

## Product scope

- [x] One Orchestrator Skill.
- [x] Five specialist Skills.
- [x] Two baseline support utilities: Host Workspace Operator and Sandbox Python Executor.
- [x] English primary Skills and Czech translations.
- [x] No claim of hosted backend, model/API access, persistent background execution, or MCP server.

## Branding and listing

- [x] Product-specific square icon and light/dark horizontal SVG lockups created.
- [x] Brand rationale documented.
- [x] Manifest has five concise capabilities and three starter prompts.
- [x] Website, support, privacy, and terms URLs point to HTTPS pages verified with HTTP 200.
- [x] Official directory listing pack reports listing_ready with no missing fields.
- [ ] Publisher/developer identity must be confirmed against the actual directory publisher account.
- [ ] Final directory listing must be reviewed in the destination portal.

## Package validation

- [x] Agent and Codex manifests are aligned.
- [x] Agent archive built separately with exactly one manifest.
- [x] Codex archive built separately with exactly one manifest.
- [x] Custom validator passed for both source targets.
- [x] Both archives passed fresh-extraction verification.
- [x] Both archives contain eight Skills and 79 files.

| Package | Size | Manifest | SHA-256 |
|---|---:|---|---|
| Agent Plugin | 164,293 bytes | plugin.json | d393743f2b2131cfa9ebdba4dcfa38e1c27026777e82fe093833466c6ab3f6d8 |
| Codex Plugin | 164,328 bytes | .codex-plugin/plugin.json | 0393c56403e847d60393f58b26ca0f1313221857850859604dfa9f58c2e011ad |

Full machine-readable evidence: submission/artifact-manifest.json.

## Official review limitation

- [x] Plugin Autopilot reviewer evaluation suite: 7/7 evaluation cases passed.
- [ ] Full official package review remains BLOCKED on the current Windows host because the bundled validator requires POSIX directory file-descriptor enumeration.
- [ ] Official archive verification must be rerun on a compatible Linux host. Do not bypass the validator's filesystem safety checks.
- [ ] Updated GitHub Actions workflow must run successfully on the feature branch.

## Documentation and privacy

- [x] Static information site deployed through GitHub Pages; latest Pages workflow run #3 succeeded.
- [x] Homepage, privacy, terms, and support pages returned HTTP 200 during the 2026-12-22 check.
- [x] Privacy notice explains host-managed file and Python processing.
- [x] Terms explain host permissions, user responsibility, and no inferred license.
- [x] Upstream support Skill provenance recorded in ATTRIBUTIONS.md.
- [ ] Complete legal review of upstream redistribution rights.
- [ ] Select an explicit repository/package license. No license is inferred or invented.

## Quality and acceptance

- [x] Custom repository/package validation passed for Agent and Codex targets.
- [x] Custom archive verification passed after fresh extraction for both targets.
- [x] Directory listing pack has no missing fields.
- [ ] Execute seven positive, four negative, and three edge cases in the actual target host.
- [ ] Complete independent privacy, security, and listing review.
- [ ] Confirm all public claims match verified behavior.

## Release blockers

1. Publisher identity confirmation.
2. License selection and third-party rights review.
3. Full official package review on a compatible Linux host.
4. Successful GitHub Actions run on the feature branch.
5. Target-host functional acceptance tests.
6. Final human review of directory listing and portal pricing.

**No directory submission, plugin publication, or merge to the public repository's main branch is authorized by this checklist.**
