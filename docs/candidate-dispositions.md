# Repository Candidate Dispositions

The repository analysis identified Skills, references, agent definitions, operational documents, and CI workflows. The following decisions preserve a clear product boundary.

| Candidate | Disposition | Reason |
|---|---|---|
| Autonomous Work Orchestrator | Keep as coordinator Skill | User-facing multi-step routing and verification |
| Deep Researcher | Keep as specialist Skill | Distinct evidence-led research responsibility |
| Software Engineering Specialist | Keep as specialist Skill | Distinct implementation and repository responsibility |
| Independent QA Specialist | Keep as specialist Skill | Independent test and acceptance responsibility |
| Plugin Engineering and Assurance | Keep as specialist Skill | Distinct plugin security, compatibility, and release responsibility |
| Skill Architect | Keep as specialist Skill | Distinct reusable Skill lifecycle responsibility |
| Host Workspace Operator | Add as baseline support utility | Canonical host capability guidance required for repository/file-oriented workflows; not a specialist |
| Sandbox Python Executor | Add as baseline support utility | Deterministic local computation and package/file verification when host Python exists |
| `.github/workflows/package-plugin.yml` | Keep as CI infrastructure | Builds and validates release artifacts; not a reusable user-facing Skill |
| `.github/workflows/pages.yml` | Keep as CI infrastructure | Publishes static documentation; not a user-facing Skill |
| `RELEASE-CHECKLIST.md` | Keep as operational documentation | Release gate checklist, already covered by Plugin Engineering and Assurance |
| `skill-architect/references/QUALITY-CHECKLIST.md` | Keep as Skill reference | Supports the Skill Architect; does not need a separate Skill |
| `skills/hluboky-vyzkumnik/agents/openai.yaml` | Keep as an agent definition inside its Skill | Platform-specific configuration, not a standalone Skill |

## Outcome

The public package contains one coordinator, five specialists, and two baseline support utilities. No additional specialist was created from CI files, checklists, or reference documents.
