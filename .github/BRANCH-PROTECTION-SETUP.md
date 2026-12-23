# Main branch protection

Recommended repository rule for `main`:
- Require a pull request before merging.
- Require the `Validate and package BRAINCORE AI / package` status check.
- Require branches to be up to date before merging.
- Require conversation resolution.
- Block force pushes and branch deletion.
- Do not grant routine automation identities a bypass.
- Keep publishing and release credentials out of pull-request workflows.

This file documents the intended policy only. The connected GitHub integration used for this change does not expose a branch-protection write operation. A repository administrator must enable the rule in GitHub Settings → Rules → Rulesets (or Branches → Branch protection rules). Until then, `main` remains unprotected.
