# BRAINCORE AI Unified Plugin Architecture

**Target:** one installable BRAINCORE AI plugin, not separately installed products.
**Version target:** 0.4.0
**Status:** architecture and packaging baseline in progress. No remote MCP endpoint is deployed.

## Product behavior

The user addresses BRAINCORE AI once. The Orchestrator interprets the request, classifies the work, selects the smallest sufficient set of specialist Skills, coordinates their work, and verifies the combined result. Specialist Skills are capabilities inside the same plugin package, not separate products the user must choose manually.

The host model remains responsible for interpreting the conversation and selecting/using packaged Skills. The package must never claim that a registry file itself executes code or forces the host to load a Skill.

## Architecture

1. **One plugin manifest and one listing.** The root manifest identifies BRAINCORE AI. The package includes the Orchestrator and first-party specialists under one skills directory.
2. **Orchestrator control plane.** autonomous-work-orchestrator owns task intake, work plan, specialist selection, dependency ordering, approvals, and final acceptance.
3. **Specialist workers.** Research, Software Engineering, Independent QA, Plugin Engineering & Assurance, Skill Architect, AI Security & Privacy Auditor, MCP Integration Engineering, and Multimodal Content Studio. The media specialist handles image/video/audio/speech generation, transcription, scripts, and storyboards through user-authorized provider adapters. Specialists return bounded findings or deliverables to the Orchestrator.
4. **MCP runtime.** A future remote MCP service exposes only the narrow tools needed for project status, task plans, progress events, specialist catalog discovery, and user-approved integrations. It does not pretend to execute Skills itself.
5. **Progress surface.** The plugin should expose a compact task board with current phase, selected specialists, completed/blocked items, verification evidence, and next action. The UI must not imply background execution when no durable job is running.
6. **Persistence.** Task state must be stored per authenticated user/workspace, with ownership checks and retention controls. No shared in-memory global task store for a public multi-user service.
7. **Security.** OAuth 2.1 or another platform-approved per-user authentication mechanism, least-privilege scopes, server-side authorization, audit events, redaction, rate limits, and explicit confirmation for destructive, paid, production, or externally visible actions.

## Specialist routing contract

- Match the user's intended outcome, not just keywords.
- Select only skills actually present in the installed package and exposed by the host.
- Select the minimum sufficient set; allow parallel specialists only for independent work.
- Orchestrator is coordinator-only and is never dispatched as its own worker.
- Registry metadata is discovery data, not an execution mechanism.
- If the host cannot load or delegate to a specialist, the Orchestrator must disclose the limitation and use only capabilities actually available.
- QA performs a distinct verification pass after implementation; do not treat the implementer's self-check as independent QA.
- Security review is read-only by default and cannot grant itself access.
- Every specialist handoff includes objective, relevant context, constraints, expected output, and acceptance criteria.

## MCP tool contract (planned)

| Tool | Purpose | Side effects |
|---|---|---|
| braincore_get_specialists | Return the installed first-party specialist catalog and routing metadata | Read-only |
| braincore_create_work_plan | Persist a user's approved task plan | Creates task records |
| braincore_update_work_item | Update a task state and attach bounded evidence | Mutates task state |
| braincore_get_work_status | Return current project/task progress | Read-only |
| braincore_record_decision | Record a user decision or approval reference | Mutates audit record |

No tool may execute a payment, deployment, merge, deletion, credential change, or production mutation merely because a task exists. Those actions require a separate explicit confirmation path and server-side authorization.

## Release gates

- Implement and test MCP server with per-user authentication and persistent storage.
- Add plugin manifest dependency only after a stable HTTPS /mcp endpoint exists and is verified.
- Add optional UI only after the status API and authorization model are tested.
- Run direct, indirect, ambiguous, negative, authorization-failure, cross-tenant, replay, and failure-recovery tests.
- Run independent QA and AI security/privacy review.
- Keep this work on a feature branch and draft PR until the owner explicitly approves merge or publication.

## Non-goals

- No claim of always-on background work unless a durable scheduler/worker exists.
- No unrestricted computer or account access.
- No automatic purchases, paid API usage, production deployments, merges, or destructive operations. Billable media generation requires a preflight estimate and explicit user approval.
- No use of third-party Skills without verified redistribution rights.
- No change to the separate private BRAINCORE AI repository.
