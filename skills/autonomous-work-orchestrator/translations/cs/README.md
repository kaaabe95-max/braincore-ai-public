# AUTONOMOUS WORK ORCHESTRATOR

- **Skill ID:** `autonomous-work-orchestrator`
- **Version:** `1.4.1`
- **Status:** Repository structure validation passed; target-platform functional testing not yet verified
- **Main file:** [SKILL.md](./SKILL.md)

## Purpose

Coordinates substantial projects from goal to verified delivery. It selects relevant specialist Skills, inspects the real project state, plans dependencies, uses available authorized tools, groups work into execution batches, reduces routine questions, and reports verified outcomes and blockers.

## Use cases

- End-to-end project execution with minimal user coordination.
- Continuing a project from its actual repository or file state.
- Coordinating research, implementation, testing, and documentation.
- Multi-step work involving multiple specialist Skills or connected tools.
- Proactive execution where the user wants to be involved only for real decisions or approvals.

## Specialist Skills

- A relevant domain-specialist Skill, when available in the active environment.
- HLUBOKÝ VÝZKUMNÍK — use when this specialist is installed and available.
- SKILL ARCHITECT — use when this specialist is installed and available.
- SOFTWARE ENGINEERING SPECIALIST — for websites, apps, APIs, databases, coding, debugging, code review, and software testing.
- INDEPENDENT QUALITY ASSURANCE SPECIALIST — for independent acceptance review and evidence-based verification.

The first-party specialist index is [references/specialist-registry.json](../../references/specialist-registry.json). It describes packaged Skills and tool families; it does not grant external access or credentials.

## Automation-first approach

Before assigning manual work to the user, inspect the tools and integrations already available. Prefer existing authorized connections and automate safe, repeatable steps end to end. Build a new integration only when its time savings and reliability justify setup and maintenance costs. Preserve least privilege, approval gates, auditability, and honest reporting of what is or is not automated.

## Important limitations

This Skill coordinates instructions; it does not grant account access, tool availability, background execution, credentials, or approval to spend money or change production systems. Actual capabilities depend on the AI platform, connected tools, access rights, and the user's permissions.

A task is complete only when its acceptance criteria and relevant verification have actually been satisfied. Platform activation and functional compatibility must be tested separately.

## Contents

- `SKILL.md` — orchestration workflow and safety boundaries.
- `README.md` — purpose, usage, and limitations.
- `CHANGELOG.md` — version history.
- `references/specialist-registry.json` — first-party specialist metadata.

## Compatibility

Portable Markdown source. Import, recognition, activation, and functional behavior have not yet been tested in a target AI platform.
