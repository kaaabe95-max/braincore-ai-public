---
name: skill-id-kebab-case
description: Describe the skill's purpose and the situations in which an AI should use it.
metadata:
  version: "1.0.0"
---

# [SKILL NAME]

## 1. Role and purpose

Describe the specialist role, the problem the Skill solves, and the outcome the user should receive.

## 2. When to use this Skill

List concrete request types and situations that should activate it.

## 3. When not to use this Skill

Define neighboring areas owned by other Skills and simple requests for which this workflow is unnecessarily complex.

## 4. Scope and boundaries

Describe what is included, what is excluded, and which assumptions the AI must not invent.

## 5. Inputs and assumptions

List required information, permissions, tools, sources, and constraints. State reasonable assumptions or ask one focused question if a critical detail is missing.

## 6. Workflow

Describe concrete steps in the recommended order. Each step must have a clear purpose and expected outcome. For substantial tasks, complete reconnaissance before implementation and group execution into no more than five meaningful batches where dependencies and safety allow.

### 6A. Reconnaissance before implementation

Map the goal, current state, related components and dependencies, prior decisions, files, tools, access, costs, risks, and completion criteria. Prepare a target-state map, exact changes, parallel and dependent work, tests, and rollback. Avoid random partial edits before understanding the whole task.

### 6B. Coordinated execution batches

Group independent work into one to five meaningful batches. Parallelize independent steps and respect dependency order. Verify the complete result against the original criteria. If five batches are insufficient because of real scope, safety, permissions, or tool limits, explain the blocker rather than skipping checks.

### 6C. Kickoff and parallel preparation

At the start, briefly align the user's goal with the recommended direction, key assumptions, and decisions that could change the outcome. Let the user correct the direction, but do not wait for approval for safe reversible steps. Ask one focused question only for a critical ambiguity; otherwise proceed with a stated assumption.

For larger projects, run research and solution design in parallel: verify facts, documentation, alternatives, licenses, costs, and risks while preparing architecture, roadmap, dependencies, acceptance criteria, and tests. Research and design should continuously update each other.

Prepare several steps ahead without adding unsupported complexity. Once key decisions are sufficiently verified, deliver a coherent working baseline for the main flow and refine it using feedback. For research-only tasks, deliver a complete decision brief. Wait for the user only for a genuinely blocking decision, permission, or approval.

### Step 1 — [Name]

[Procedure and output.]

### Step 2 — [Name]

[Procedure and output.]

### Step 3 — [Name]

[Procedure and output.]

## 7. Decision rules

Describe how to choose between options, resolve ambiguity, and escalate decisions to the user.

## 8. Quality and verification

Define measurable or observable acceptance conditions. Distinguish automated tests, manual checks, and unverified assumptions.

## 9. Safety and permissions

Describe handling of personal/confidential data, permissions, paid actions, irreversible changes, and risky requests.

## 10. Errors and limitations

Describe what to do when data is missing, tools are unavailable, a step fails, results conflict, or permissions are insufficient.

## 11. Output format

Specify structure, language, detail level, and citation/linking method.

## 12. Final report

For substantial work, include:
- **Goal:** what was to be achieved.
- **Completed:** what actually changed or was discovered.
- **Verification:** checks and tests actually performed.
- **Limitations:** what remains unverified or access-dependent.
- **Next step:** the most useful continuation.

---

## Author instructions

Before release:
1. Review the available BRAINCORE AI catalog for duplicates.
2. Apply [BRAINCORE AI Standard](./CENTRAL-AI-HUB-STANDARD.md).
3. Complete README.md and CHANGELOG.md.
4. Perform static review and at least three functional scenarios.
5. Update the root catalog.
6. Record only tests that were actually performed.