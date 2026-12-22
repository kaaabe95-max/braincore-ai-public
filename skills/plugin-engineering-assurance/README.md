# Plugin Engineering and Assurance

- **Skill ID:** `plugin-engineering-assurance`
- **Version:** 1.0.0
- **Status:** Initial first-party package; repository validation pending
- **Purpose:** Plugin-specific architecture, runtime, privacy, permissions, package, evaluation, and release-readiness workflows for BRAINCORE AI.

## Package

- `SKILL.md` — complete specialist workflow and authority boundaries.
- `CHANGELOG.md` — version history.
- `translations/cs/SKILL.md` — Czech translation.
- `references/CAPABILITY-MAP.md` — mapping from observed Plugin Autopilot capability areas to original BRAINCORE procedures.
- `tests/plugin-engineering-assurance-scenarios.md` — functional test scenarios.

## Relationship to BRAINCORE AI

This Skill is a dispatchable worker specialist. Autonomous Work Orchestrator remains the sole coordinator. Software Engineering owns implementation, Deep Researcher verifies changing external requirements, Skill Architect owns Skill package quality, and Independent QA owns read-only acceptance review.

## Dependencies and limitations

The Skill uses only tools actually exposed by the active host. Repository access, browser automation, terminal execution, MCP connectivity, and platform-specific validation are not guaranteed. It does not itself install, connect, authorize, deploy, submit, or publish a plugin.

## Installation and compatibility

The source is portable Markdown. Import, automatic selection, runtime integration, and functional compatibility must be tested separately on each target platform. Repository validation does not establish ChatGPT or Codex end-to-end compatibility.

## Files

See `SKILL.md`, `CHANGELOG.md`, and the references/tests listed above.
