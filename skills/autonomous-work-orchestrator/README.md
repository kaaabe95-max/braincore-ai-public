# Autonomous Work Orchestrator

- **ID:** `autonomous-work-orchestrator`
- **Version:** `1.5.0`
- **Status:** repository structure and registry updated; target-host execution remains unverified
- **Role:** coordinator for the BRAINCORE AI Skill team

## Purpose

Turns a user goal into a bounded multi-step plan, selects the smallest sufficient set of specialist Skills, coordinates their work, and verifies the result before reporting completion.

The Orchestrator is a coordinator, not a substitute for specialist expertise. It does not imply continuous background execution, an MCP server, unrestricted host access, or capabilities that the current platform does not expose.

## Five specialist Skills

1. **Deep Researcher** — evidence-led research, source comparison, and structured findings.
2. **Software Engineering Specialist** — architecture, implementation, debugging, and repository workflows.
3. **Independent QA Specialist** — independent testing, risk analysis, and acceptance verification.
4. **Plugin Engineering and Assurance** — plugin architecture, permissions, privacy, compatibility, evaluation, packaging, and release readiness.
5. **Skill Architect** — design, validation, versioning, and maintenance of reusable Skills.

## Two baseline support utilities

- **Host Workspace Operator** — uses host-provided file and repository capabilities when available and authorized.
- **Sandbox Python Executor** — performs deterministic local computation and file validation when host-native Python is available.

Support utilities are listed separately in `references/specialist-registry.json`. They are not specialist workers and do not grant filesystem access, shell permissions, Python access, or an MCP dependency.

## Routing and verification

- Read the specialist registry before selecting a worker.
- Dispatch only the smallest sufficient specialist set.
- Use support utilities only when the host exposes the corresponding capability.
- Keep task ownership, dependencies, and acceptance criteria explicit.
- Verify outputs independently; never mark unexecuted tests as passed.
- Preserve user changes and require approval for destructive, paid, production, or irreversible actions.

## Package contents

- `SKILL.md` — primary English orchestration instructions.
- `references/specialist-registry.json` — five specialists and two non-dispatchable support utilities.
- `translations/cs/` — Czech instructions and documentation.

## Compatibility

Portable Agent Skills-style Markdown. Actual tool availability and activation depend on the host platform and must be tested separately.

## Quality status

**PASS WITH LIMITATIONS — repository-level checks only.** Registry structure and package references are maintained in this repository. Functional routing, specialist handoff, and host capability detection still require target-platform tests.
