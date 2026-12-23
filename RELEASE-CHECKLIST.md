# BRAINCORE AI 0.3.13 — Release Checklist

**Status:** PREPARATION ONLY · NOT SUBMITTED · NOT PUBLISHED  
**Target pricing:** Free, pending final portal configuration  
**Private version:** preserved separately.

## Product scope
- [x] One Orchestrator.
- [x] Seven first-party specialist Skills, including AI Security & Privacy Auditor and MCP Integration Engineering.
- [x] Two baseline support utilities.
- [x] English primary Skills and Czech translations for all ten Skills.
- [x] No claim of hosted backend, model/API access, persistent background execution, or deployed MCP server.

## Package validation
- [x] CI validation and secret scan pass on source commit `966b614e3d164b4689edcb3a9d2a965adffa8e28` (run 51237776829).
- [x] Agent and Codex archives built separately with exactly one manifest each.
- [x] Both archives pass fresh-extraction verification.
- [x] CI records archive sizes, file counts, and SHA-256 for 0.3.13.

## Security and privacy
- [x] AI Security & Privacy Auditor added.
- [x] Static secret-pattern scanner and regression tests added to CI.
- [x] Registry validation covers coordinator, specialists, support utilities, and package paths.
- [ ] Review Git history separately; working-tree scans do not inspect old commits or GitHub Actions secrets.
- [ ] Complete independent privacy and security review.

## Legal and external dependencies
- [ ] Confirm publisher/developer identity.
- [ ] Select an explicit repository/package license.
- [ ] Complete upstream support Skill redistribution rights review.
- [ ] Run official package review on a compatible Linux host.
- [ ] Run target-host functional tests.
- [ ] Review Agensi's terms and obtain answers before marketplace upload.

**No marketplace submission, publication, or merge to main is authorized by this checklist.**
