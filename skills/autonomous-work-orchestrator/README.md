# AUTONOMOUS WORK ORCHESTRATOR

- **Skill ID:** `autonomous-work-orchestrator`
- **Version:** `1.4.1`
- **Status:** English primary version; repository-validated; target-platform functional testing not yet verified
- **Main file:** [SKILL.md](./SKILL.md)

## Purpose

Coordinates substantial projects from goal to verified delivery. It selects relevant available specialist Skills and tools, plans dependencies, performs authorized work in batches, respects approval gates, and reports what was actually completed and tested.

## Specialist Skills

- A relevant domain-specialist Skill, when available in the active environment.
- DEEP RESEARCHER — for evidence-led research and source verification.
- SKILL ARCHITECT — for Skill design, validation, and maintenance.
- SOFTWARE ENGINEERING SPECIALIST — for websites, applications, APIs, databases, coding, debugging, code review, and software testing.
- INDEPENDENT QUALITY ASSURANCE SPECIALIST — for read-only acceptance review and evidence-based verification.

The first-party specialist index is [references/specialist-registry.json](./references/specialist-registry.json). It describes packaged Skills and capability families; it does not provide external tools or customer credentials.

A specialist must actually be available before it can be selected. The Orchestrator does not create tools, access, permissions, or background execution.

## Package contents

- `SKILL.md` — English primary orchestration workflow.
- `README.md` — package overview and usage notes.
- `CHANGELOG.md` — version history.
- `references/specialist-registry.json` — first-party specialist discovery metadata.
- `translations/cs/` — version-aligned Czech source files.

## Compatibility

Portable Markdown instructions with Agent Skills-style metadata. Import, recognition, activation, and functional behavior must be verified separately for each target platform.


## Public distribution note

This public BRAINCORE AI package copy does not grant account access, permissions, model credits, or persistent background execution. Use only host-provided tools and authorized context.
