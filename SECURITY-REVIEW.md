# BRAINCORE AI 0.3.13 Security Review

**Status:** static review preparation; CI scan must run on the exact commit before release.
**Scope:** public repository working tree and packaged Skill source only.
**Not in scope:** Git history, GitHub Actions secrets/settings, private repositories, external accounts, marketplace runtime, or production systems.

## Controls added
- First-party AI Security & Privacy Auditor Skill with read-only default, secret redaction, least-privilege, prompt-injection, and no-certification boundaries.
- Registry validation for one non-dispatchable coordinator, seven dispatchable first-party specialists, and two non-dispatchable support utilities.
- Dependency-free static scanner for common provider tokens, AWS access-key IDs, private-key headers, and quoted credential assignments.
- Regression tests for scanner detection and placeholder handling.
- CI runs the scanner and regression tests before package creation.

## Scan limitations
The scanner examines eligible text files in the current working tree. It excludes Git internals, generated archives, binary assets, and configured generated/vendor directories. It does not inspect previous commits, GitHub Actions secrets, repository settings, external services, or all possible secret formats. A clean scan is not proof that no sensitive information exists.

## Release gates
Inspect Git history separately if a secret may ever have been committed; rotate exposed credentials through their provider. Confirm publisher identity, package license, and upstream redistribution rights. Run official package review on a compatible Linux host and target-host functional tests. Do not submit or publish until all applicable gates are cleared.
