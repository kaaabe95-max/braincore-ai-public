# BRAINCORE AI

**Version:** 0.3.13  
**Status:** public release preparation candidate, not submitted  
**Target pricing:** Free, pending final directory-portal configuration

BRAINCORE AI coordinates multi-step project work through one Orchestrator, seven specialist Skills, and two baseline support utilities. It plans work, routes tasks to specialists, inspects evidence, and verifies deliverables before reporting completion.

This is a separate public preparation repository. The existing private version is preserved separately and is not modified here.

## Packaged Skills

### Coordinator
- **Autonomous Work Orchestrator** — plans bounded work, selects specialists, coordinates handoffs, and verifies results.

### Seven specialists
1. **Deep Researcher** — evidence-led research and source comparison.
2. **Software Engineering Specialist** — architecture, implementation, debugging, and repository workflows.
3. **Independent QA Specialist** — testing, risk analysis, and acceptance verification.
4. **Plugin Engineering and Assurance** — plugin architecture, permissions, privacy, compatibility, packaging, and release readiness.
5. **Skill Architect** — design, validation, versioning, and maintenance of reusable Skills.
6. **AI Security & Privacy Auditor** — threat modeling, prompt-injection review, secret exposure, privacy, and security verification.
7. **MCP Integration Engineering** — MCP server/client architecture, schemas, transports, authentication, authorization, and integration testing.

### Two baseline support utilities
- **Host Workspace Operator** — uses host-provided workspace capabilities only when available and authorized.
- **Sandbox Python Executor** — performs deterministic local computation only when host-native Python is available.

The two utilities are not worker specialists. Their upstream instructions are preserved with provenance; redistribution rights remain a release gate.

## Product boundaries
This is a Skills-only package. It does not include a hosted backend, model access, API credits, a background agent, a deployed MCP server, or unrestricted access to user accounts/files. Actual capabilities depend on the host, connected tools, permissions, and conversation context.

## Package formats
- `plugin.json` is the Agent Plugin manifest.
- `.codex-plugin/plugin.json` is the Codex Plugin manifest.
- CI builds separate archives, each with exactly one manifest.

## Release gates
Publisher identity, package license, upstream redistribution rights, official Linux package review, target-host functional tests, independent privacy/security review, and final portal configuration remain pending. No marketplace submission or publication is authorized by this repository.
