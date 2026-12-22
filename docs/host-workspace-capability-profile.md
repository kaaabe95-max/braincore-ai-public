# Host Workspace Capability Profile

## Purpose

This profile describes how BRAINCORE AI uses host-provided workspace tools when available. It is a capability contract, not a permission grant and not a promise that every host exposes every tool.

## Capability matrix

| Capability | Intended use | Default boundary |
|---|---|---|
| Read | Inspect a known file or exact range | Read only; avoid unrelated files |
| List | Discover files and directories | Stay within the authorized workspace |
| Search | Retrieve relevant content for broad questions | Respect host indexing and truncation limits |
| Grep | Find exact terms, symbols, and patterns | Do not claim a full scan if results are partial |
| Patch | Apply a focused edit | Preserve unrelated changes and inspect the resulting diff |
| Write | Create or replace a requested file | Use only within the authorized scope |
| Shell | Run tests, Git, and repository checks | Inspect commands first; avoid destructive or unnecessary network operations |
| Python | Deterministic parsing, hashing, archive inspection, and validation | Use the host runtime actually available; no network or package installation is implied |

## Routing rules

1. Use the narrowest capability that can complete the task.
2. Prefer read/list/search/grep before mutation.
3. Inspect repository instructions before editing.
4. Preserve existing user changes and avoid broad rewrites.
5. Use patch before full-file replacement when practical.
6. Verify edits by re-reading changed sections and running relevant tests.
7. Do not expose secrets in output, logs, examples, or generated artifacts.
8. If a capability is unavailable, state that it was unavailable and keep dependent results unverified.

## Permission and safety model

- A Skill does not grant filesystem access, shell access, Python access, network access, or account permissions.
- The host platform remains the authority for tool availability, permission checks, confirmation prompts, and data handling.
- A support utility must not bypass read-only mode, user approval, or workspace boundaries.
- Destructive operations, production changes, paid actions, irreversible writes, and security changes require explicit authorization and appropriate safeguards.
- Do not use tools to inspect files, accounts, or systems outside the user's authorized scope.

## Data flow

When a user authorizes workspace work, selected file contents may be read and processed by the host model or connected host tools to produce the requested result. BRAINCORE AI does not operate a separate file-processing server or store workspace contents in a BRAINCORE backend. Host-provider privacy and retention policies apply.

## Validation status

This profile documents intended routing and safety behavior. Actual tool discovery and enforcement must be tested in each target host. Repository-level checks do not prove host-level capability availability.
