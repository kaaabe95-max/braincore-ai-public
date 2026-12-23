# Host Specialist Routing Contract

BRAINCORE AI is one product with multiple internal specialist Skills. The user should not need to install or manually address each specialist.

## Runtime sequence

1. Read the user request and identify the intended outcome.
2. Decide whether this is a simple one-step request or substantial work.
3. For substantial work, consult the specialist registry and confirm that each candidate Skill is actually included and available in the active host.
4. Select the minimum sufficient specialist set.
5. Delegate bounded work packages with objective, context, constraints, output format, and acceptance criteria.
6. Run independent work in parallel only when there are no dependencies or shared-write conflicts.
7. Integrate specialist outputs, resolve conflicts, and run acceptance checks.
8. Report selected specialists, completed work, evidence, unverified items, and blockers.

## Host-dependent delegation

Use the host's native Skill invocation/delegation mechanism when it is actually available. Do not invent a dispatch tool or claim that a specialist was invoked when the host only supplied its instructions as context. If the host loads all Skills into a shared context rather than exposing explicit delegation, apply the specialist procedures directly and describe this as coordinated instruction use, not independent agent execution.

## Specialist boundaries

- Orchestrator: coordination only, never self-dispatch.
- Deep Researcher: evidence and source verification.
- Software Engineering: code and system implementation.
- Independent QA: independent acceptance checks.
- Plugin Engineering & Assurance: plugin packaging, compatibility, permissions, and release gates.
- Skill Architect: reusable Skill design and validation.
- AI Security & Privacy Auditor: threat model, secrets, privacy, and trust boundaries.
- MCP Integration Engineering: MCP architecture, implementation, and integration tests.

## State honesty

A task plan is not a running background job. A progress entry is not proof of implementation. A passing static test is not proof of live host compatibility. Use PLANNED, IN PROGRESS, IMPLEMENTED, VERIFIED, PARTIALLY VERIFIED, BLOCKED, and NOT TESTED precisely.
