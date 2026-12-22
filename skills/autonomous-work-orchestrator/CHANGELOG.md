# Changelog

## [1.4.1] - 2026-12-20

### Changed
- Made the Orchestrator's coordinator-only role explicit and prohibited self-dispatch as a worker.
- Limited specialist dispatch to registry entries marked `worker-specialist` and `dispatchable: true`.
- Added fail-safe behavior for missing or invalid specialist registry data.


## [1.4.0] - 2026-12-20

### Added
- Added a machine-readable first-party specialist registry with task triggers, package paths, capability families, and honest fallback rules.
- Added explicit routing to the Software Engineering Specialist for website, application, API, database, and coding work.
- Added runtime capability resolution states and clarified that registry entries do not grant external tools, accounts, credentials, or permissions.

## [1.3.0] - 2026-12-20

### Added
- Added a version-aligned Czech instruction variant for the international Core bundle.

### Changed
- Clarified specialist names and package contents for the standalone commercial bundle.


## [1.2.0] - 2026-12-19

### Changed
- Generalized specialist selection so the Orchestrator no longer depends on a specific private product or domain Skill.
- Clarified that domain specialists are optional and must be confirmed as available in the active environment before use.


## [1.1.0] - 2026-12-19

### Added
- Automation-first execution: discover and reuse available tools, connected apps, plugins, MCP servers, APIs, and authorized computer access before assigning routine manual work to the user.
- End-to-end workflow automation and explicit minimization of user effort, with human involvement reserved for identity, secure authorization, physical actions, consent, consequential judgment, and required approvals.
- Cost-benefit, security, privacy, least-privilege, observability, and maintainability checks before building new integrations.
- Clear distinction between one-time tool execution and verified durable background automation.


## [1.0.0] - 2026-12-19

### Added
- Initial orchestration Skill for proactive, tool-aware, multi-step project execution.
- Specialist Skill routing, full-task reconnaissance, dependency mapping, and coordinated execution batches.
- Clear distinction between instructions, available tools, access, authorization, and verified execution.
- Approval gates for paid, destructive, production, privacy-sensitive, and irreversible actions.
- Precise completion states, failure recovery, and truthful delivery reporting.
- Communication guidance that reduces routine confirmations and repetitive progress narration.

### Limitations
- Import, recognition, activation, and functional behavior in target AI platforms remain untested.
