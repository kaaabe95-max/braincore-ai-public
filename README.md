# BRAINCORE AI

**Version:** 0.3.12
**Status:** public release preparation candidate, not submitted to a plugin directory
**Target pricing:** Free, pending final directory-portal configuration

BRAINCORE AI coordinates multi-step project work through one Orchestrator, five specialist Skills, and two baseline support utilities. It is designed to behave like a coordinated technical team: plan the work, route the right parts to specialists, inspect evidence, and verify deliverables before reporting completion.

This repository is a separate public preparation copy. The existing private version is preserved separately and is not modified by this repository.

## Packaged Skill system

### Coordinator

- **Autonomous Work Orchestrator** — converts goals into bounded plans, selects the smallest sufficient specialist set, coordinates handoffs, and verifies results.

### Five specialist Skills

1. **Deep Researcher** — evidence-led research, source comparison, and structured findings.
2. **Software Engineering Specialist** — architecture, implementation, debugging, and repository workflows.
3. **Independent QA Specialist** — independent testing, risk analysis, and acceptance verification.
4. **Plugin Engineering and Assurance** — plugin architecture, permissions, privacy, compatibility, evaluation, packaging, and release readiness.
5. **Skill Architect** — design, validation, versioning, and maintenance of reusable Skills.

### Two baseline support utilities

- **Host Workspace Operator** — uses host-provided file and repository capabilities only when available and authorized.
- **Sandbox Python Executor** — performs deterministic local computation and file validation only when host-native Python is available.

The two utilities are support tools, not specialist workers. They do not grant filesystem access, shell or Python permissions, background execution, or an MCP dependency. Their upstream English Skill instructions are preserved verbatim; BRAINCORE adds Czech translations and integration documentation.

## What this package is, and is not

- It is a Skills-only package containing portable instructions and references.
- It does not include a hosted backend, model access, API credits, a background agent, an MCP server, or unrestricted access to user accounts or files.
- Actual tool availability and execution depend on the host platform, connected tools, permissions, and conversation context.
- The package does not promise that a Skill is automatically activated or that a task runs continuously between conversations.

## Package formats

The repository maintains two source manifests:

- `plugin.json` for the Agent Plugin package.
- `.codex-plugin/plugin.json` for the Codex Plugin package.

The release workflow must build **separate archives**, each containing exactly one manifest. The Agent Plugin archive must not contain `.codex-plugin/plugin.json`; the Codex archive must not contain the root `plugin.json`.

## Documentation

- [Public information site](https://kaaabe95-max.github.io/braincore-ai-public/)
- [Privacy notice](https://kaaabe95-max.github.io/braincore-ai-public/privacy.html)
- [Terms of use](https://kaaabe95-max.github.io/braincore-ai-public/terms.html)
- [Support](https://kaaabe95-max.github.io/braincore-ai-public/support.html)
- [Release checklist](https://github.com/kaaabe95-max/braincore-ai-public/blob/main/RELEASE-CHECKLIST.md)
- [Test plan](https://github.com/kaaabe95-max/braincore-ai-public/blob/main/TEST-PLAN.md)
- [Submission test cases](https://github.com/kaaabe95-max/braincore-ai-public/blob/main/SUBMISSION-TEST-CASES.md)
- [Host workspace capability profile](./docs/host-workspace-capability-profile.md)
- [Discovery test set](./docs/discovery-test-set.md)
- [Candidate workflow dispositions](./docs/candidate-dispositions.md)
- [Attributions](./ATTRIBUTIONS.md)

## Release gates still open

- Confirm the publisher/developer identity required by the destination directory.
- Select and review a repository/package license. No license is inferred or invented.
- Complete third-party rights and attribution review for the bundled upstream support utilities.
- Run the positive, negative, and edge-case tests in the actual target host.
- Complete independent package, privacy, and directory-listing review.
- Confirm final portal metadata and pricing configuration.

No directory submission or publication is authorized by the presence of this repository. Do not describe the plugin as published until the directory confirms approval and availability.
