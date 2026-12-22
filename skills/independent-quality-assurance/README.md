# Independent Quality Assurance Specialist

- **Skill ID:** `independent-quality-assurance`
- **Version:** 1.0.0
- **Status:** First-party preview

## Purpose

Provides an independent, evidence-based acceptance review for substantial software, product flows, research, documents, generated files, and automations.

## When to use

Use before a material handoff or release, when the user asks whether a workflow really works, or when several specialists need an independent acceptance check.

## Ownership

This Skill reviews and reports. Software Engineering owns implementation; Deep Researcher owns source research; the Orchestrator owns coordination and final delivery.

## Package

- `SKILL.md` — workflow, decision rules, safety boundaries, and output contract.
- `CHANGELOG.md` — version history.
- `tests/independent-quality-assurance-scenarios.md` — functional test specifications.

## Requirements and limits

- Uses only tools and access actually available in the active host.
- Read-only by default; no automatic fixes, merges, deployments, purchases, or external communications.
- A static check, screenshot, or build is not proof of full end-to-end behavior.
- Target-platform functional testing is recorded separately from repository validation.

## Verification

Repository validation checks package structure and metadata. The scenarios in the tests directory are specifications until executed in a named target platform.

