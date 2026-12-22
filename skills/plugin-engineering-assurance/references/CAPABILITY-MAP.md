# Plugin Autopilot capability adaptation map

**Status:** Internal provenance and design record  
**Target:** BRAINCORE AI first-party Skill `plugin-engineering-assurance` v1.0.0

This document records capability areas observed in the installed Plugin Autopilot Skill set and how BRAINCORE AI adapts them. It is not a copy or redistribution of third-party Skill source.

| Observed capability area | BRAINCORE AI adaptation | Primary owner / boundary |
|---|---|---|
| Agentic repository discovery | Workflow inventory, disposition, product boundary, runtime classification | Plugin Engineering and Assurance; implementation delegated to Software Engineering |
| Plugin runtime audit | Manifest, declared components, tool exposure, auth, lifecycle, error-path review | Plugin Engineering and Assurance |
| Plugin guideline audit | Current official contract verification via Deep Researcher | Deep Researcher verifies sources; Plugin Engineering maps requirements |
| Skill behavior audit | Trigger, authority, instruction conflict, tool-routing and fallback review | Skill Architect owns Skill structure; this Skill audits plugin context |
| Privacy review | Data-flow inventory, minimization, retention, external transfer and secret review | Plugin Engineering and Assurance |
| Permission audit | Least privilege, authentication vs authorization, approval gates | Plugin Engineering and Assurance; security-sensitive changes require approval |
| Metadata and listing quality | Truthful capability claims, supported host, publisher facts, support/legal metadata | Plugin Engineering and Assurance; owner supplies identity/legal facts |
| Plugin evaluation | Positive, negative, edge, outage, replay and privacy scenarios | Plugin Engineering defines; Software Engineering executes; QA independently reviews |
| Submission readiness | Package integrity, clean install, legal/support facts, submission state gates | Plugin Engineering and Assurance; no submission/publication without approval |
| Host workspace operations | Discover actual read/list/search/grep/write/patch/shell/Python capabilities | Orchestrator discovers live host tools; no Skill grants capabilities |
| Brand and listing assets | Validate required assets and factual metadata; create only when requested | Design specialist when available; legal/brand approval remains with owner |
| Package build and verification | Allowlist, deterministic archive, clean extraction, hash and content inspection | Software Engineering executes; QA reviews evidence |

## Adaptation principles

1. Keep the BRAINCORE AI Orchestrator as the only coordinator.
2. Use the smallest sufficient first-party specialist set; do not create one Skill for every checklist.
3. Reuse existing Software Engineering, Deep Researcher, Skill Architect, and Independent QA responsibilities.
4. Treat Plugin Autopilot as an optional reference/tool provider, not a dependency or authority.
5. Do not copy third-party prompts, scripts, hooks, proprietary text, or assets.
6. Discover host tools and permissions at runtime; package metadata is not a permission grant.
7. Preserve approval gates for paid actions, production changes, merges, publication, deletion, and sensitive access changes.
8. Require actual test evidence before claiming compatibility or release readiness.
