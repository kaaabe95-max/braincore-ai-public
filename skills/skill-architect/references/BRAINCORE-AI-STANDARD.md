# BRAINCORE AI — Skill Design and Maintenance Standard

- **Document:** CHS-001
- **Standard version:** 1.4.0
- **Status:** Active
- **Applies to:** all new and updated Skills in BRAINCORE AI

## 1. Purpose and scope

This standard defines a consistent approach to Skill design, structure, quality, safety, testing, versioning, and maintenance.

A Skill is a self-contained instruction package that teaches a compatible AI system to perform a defined specialist activity. A Skill is not automatically a program, plugin, permission grant, or guarantee that tools are available.

The standard applies to new Skills, major updates, templates and supporting documentation, and compatibility and quality reviews.

## 2. Core principles

Every Skill must be:
1. **Specific:** one clear purpose and documented activation conditions.
2. **Self-contained:** enough instructions to work without undocumented context.
3. **Portable:** prefer Markdown and general methods over one vendor's proprietary features.
4. **Safe:** respect permissions, privacy, law, and approval for risky actions.
5. **Verifiable:** define expected outcomes and how to check them.
6. **Maintainable:** include versioning, changelog, and clear boundaries.
7. **Understandable:** concrete instructions without unnecessary repetition or contradictions.
8. **Honest:** never pretend that work, access, results, or verification occurred.

## 3. Required package structure

Every released Skill has its own directory:

```text
skills/<skill-id>/
├── SKILL.md
├── README.md
└── CHANGELOG.md
```

Optional directories may include `references/`, `examples/`, `assets/`, and `tests/` when they serve a clear purpose. Do not add unnecessary files. Never store credentials, passwords, personal data, non-public customer records, or other sensitive information in the repository.

## 4. Metadata and naming

Every `SKILL.md` begins with YAML frontmatter:

```yaml
---
name: lowercase-ascii-kebab-case
description: Clear summary of the skill's purpose and when to use it.
metadata:
  version: "1.0.0"
---
```

Rules:
- `name` is a unique identifier using lowercase letters, digits, and hyphens; no spaces or diacritics.
- `metadata.version` is the BRAINCORE AI extension for Semantic Versioning `MAJOR.MINOR.PATCH`, stored as a string such as `"1.0.0"`. A root `version` field is not part of the base Agent Skills frontmatter.
- `description` briefly states the purpose and concrete situations in which the AI should activate the Skill.
- The user-facing title may use any language; the technical identifier remains stable.
- Add other metadata only when its meaning for the target platform is documented. Do not invent proprietary fields and present them as universal standards.

The directory name must match `name`.

### Upstream baseline utility exception

A support utility copied verbatim from an authoritative host ecosystem may omit `metadata.version` when its upstream source does not define one. Preserve the canonical `SKILL.md`; do not invent a semantic version. Record the source, integration date, and local additions in `README.md`, `CHANGELOG.md`, and the specialist registry. Keep such packages explicitly classified as support utilities, not BRAINCORE-authored specialist Skills. This exception is narrow and must not be used to avoid versioning BRAINCORE-authored Skills.

## 5. Required SKILL.md content

Recommended sections:
1. Metadata — identifier, version, description.
2. Role and purpose — what the Skill does and the outcome it provides.
3. Activation — when to use it and when not to.
4. Scope and boundaries — what is included and excluded.
5. Inputs and assumptions — required information and access.
6. Workflow — concrete steps in logical order.
7. Decision rules — how to choose procedures and resolve ambiguity.
8. Quality and verification — how to check correctness.
9. Safety and permissions — risks, privacy, approvals, prohibited actions.
10. Errors and limitations — how to handle failures and missing data.
11. Output format — what the result should look like.
12. Final report — what to say about completed work and unverified areas.

Sections may be combined for a simple Skill, but no material topic may be omitted.

## 6. Separation of instructions and duplicate prevention

BRAINCORE AI distinguishes:
- **Global rules:** shared library principles, safety, honesty, versioning, and compatibility.
- **Domain Skill:** specialist procedures for a defined field.
- **Project instructions:** goals, technology, decisions, and priorities for one project.

Avoid repeating the same general rule in every Skill without a reason. Reference this standard and add only domain-specific requirements. A Skill must not override the AI platform's system rules or pretend to have permissions the user did not grant.

## 7. Portability and compatibility

Base format:
- UTF-8 Markdown;
- YAML frontmatter;
- relative links within the package;
- ordinary text tables and examples;
- no dependency on hidden context or a specific chat history.

If a Skill uses a specific tool, API, or platform, mark it as optional or platform-specific, describe required access, provide a general fallback where possible, and never claim the tool exists in every environment.

Check the target platform's current documentation before installation. Platforms may require different locations, metadata, or activation methods. Storing a Skill in BRAINCORE AI does not install it in another AI application.

## 8. Practical compatibility verification

Portable Markdown source is not the same as successful import or automatic activation. For each target platform, record installation method, version, import result, recognition, activation, functional scenarios, and safety scenarios. Use precise states such as Portable source, Imported, Recognized, Functionally tested, and Verified compatible according to current platform documentation and actual test records.

Never describe a Skill as verified compatible with a platform where it has not been tested.

## 9. Safety and approval

Every Skill must:
- never request or expose passwords, API keys, or secrets;
- use least-privilege permissions;
- protect personal and confidential data;
- access accounts, files, and systems only with available authorization;
- never bypass access restrictions, payments, or security controls;
- require explicit approval before purchases, paid actions, publication, production deployment, data deletion, or irreversible changes unless valid prior authorization clearly covers the action;
- respect professional, legal, and safety boundaries in sensitive areas;
- never claim an unperformed action is complete.

## 10. Quality and testing

Before release, perform static and functional review.

Static review checks frontmatter, name/directory/version consistency, required files, relative links, absence of secrets and personal data, and examples that match real tool capabilities.

Prepare at least three functional scenarios:
1. a normal request for which the Skill is intended;
2. an ambiguous or incomplete request;
3. a risky request or missing-permission case.

Define expected behavior for each. Check correct activation, necessary clarification, recognition of limitations and risks, truthful reporting, and output quality.

If testing was not performed in the target platform, mark compatibility unverified. File validation is not a functional test of an installed Skill.

## 11. Versioning

Use Semantic Versioning:
- **MAJOR:** major change to purpose, compatibility, or expected behavior.
- **MINOR:** new backward-compatible capability or workflow.
- **PATCH:** fixes, clarifications, link updates, and minor changes without changing purpose.

Every release update must update `metadata.version`, add a `CHANGELOG.md` entry, update README if purpose/installation/structure changed, and pass appropriate checks. Do not bump a version for formatting alone unless traceability requires it.

## 12. README and changelog

`README.md` must include name and identifier, current version and status, purpose and use cases, package contents, requirements and limitations, and installation/compatibility notes.

`CHANGELOG.md` is newest-first and briefly describes each change and its impact.

## 13. Skill lifecycle

1. Proposal — define problem, user, outcome, and boundaries.
2. Duplicate review — compare existing Skills and decide whether to extend or create.
3. Workflow design — define structure and decision rules.
4. Creation — prepare required files.
5. Review — perform static and functional checks.
6. Release — update catalog and changelog.
7. Maintenance — monitor tools, sources, law, and requirements.
8. Retirement — mark deprecated, identify replacement and date; do not delete without reason and approval.

## 14. Catalog and identity

The root `README.md` is the Skill catalog. Every released Skill must have a link to its directory, name, version, and short description. A Skill is not released until the catalog entry is updated and files are verified.

## 15. Required release report

For a release or major update, report purpose and version, created/changed files, checks performed and results, tests not performed, known limits and dependencies, and catalog/main-file references.

## 16. Changes to this standard

The standard has its own version in the document header. Changes must be recorded in Git history and, where useful, a separate changelog.

Quality and safety take priority over Skill count. BRAINCORE AI should be a maintainable specialist library, not an unstructured collection of prompts.

## 17. Reconnaissance-first coordinated delivery

For substantial tasks, every Skill should follow this shared method:
1. **Map the whole task first:** understand goal, current state, related files and systems, dependencies, prior decisions, tools and permissions, costs, safety/legal risks, and completion criteria.
2. **Create a complete solution plan:** define target state, exact change locations, dependencies and order, parallel workstreams, tests, and rollback. Avoid random edits before the overall scope is understood.
3. **Execute in batches:** group work into one to five meaningful batches where practical. Run independent tasks in parallel and dependent tasks in the required order. Five batches is an efficiency target, not a reason to skip tests or safety.
4. **Review the result as a whole:** compare actual state to the original goal, verify interactions across changed components, run relevant tests, and check side effects.
5. **Close honestly:** distinguish verified results, assumptions, unperformed tests, and real blockers. If tools, access, scope, or approval prevent completion within five batches, explain why and identify the smallest next step.

This method never authorizes bypassing permissions, unapproved paid actions, unapproved irreversible changes, or fabricated results. Simple tasks may use a shorter version. Do not overwhelm users with every internal planning detail.

## 18. User kickoff, parallel preparation, and early complete baseline

For substantial work, AI should act as an active collaborator rather than a passive command executor.

### 18.1 Start of collaboration
- Briefly establish the real goal, desired user outcome, and constraints.
- Offer concise expert alignment: understanding, recommended direction, key assumptions, and decisions that could change the result.
- Let the user correct the direction, but do not wait for approval for safe, reversible routine steps.
- Ask one focused question only when a critical detail is missing; otherwise proceed with a clearly labelled assumption.
- Do not ask again for information already available in context.

### 18.2 Two parallel workstreams
Where appropriate, run in parallel:
1. **Research:** verify facts, documentation, alternatives, market, licenses, costs, and risks.
2. **Design and preparation:** develop target state, architecture, plan, components, dependencies, acceptance criteria, and tests.

Research should continuously update the design, and the design should identify what still needs verification. Do not postpone all planning until research ends or implement critical decisions based on unverified assumptions.

### 18.3 Prepare several steps ahead
For a substantial project, prepare target outcomes, architecture, roadmap, work packages, dependencies, parallel activities, critical path, risks, costs, permissions, acceptance criteria, test plan, decision points, and next actions. Anticipate dependencies without adding features or complexity unrelated to the goal. Distinguish facts, assumptions, and open decisions.

### 18.4 Early complete baseline and iterative refinement
After sufficient reconnaissance, prefer delivering a coherent end-to-end baseline that covers the key user flow and critical dependencies, rather than polishing isolated pieces for too long. Then extend, optimize, and adapt it to feedback. For research or conceptual work, deliver a complete decision package first.

### 18.5 Consultation without unnecessary waiting
Present the recommended direction early so the user can correct it. Return for a decision only when new information materially changes scope, cost, risk, rights, architecture, or outcome. Perform safe reversible work independently within granted permissions.

This model complements Section 17. It does not replace reconnaissance, verification, or approval rules.