# Specialist Routing Acceptance Tests

These tests define the expected behavior of the single BRAINCORE AI plugin. They are host-level acceptance tests, not proof that a host has passed them.

| Scenario | Expected routing | Required behavior |
|---|---|---|
| Research latest regulations and compare sources | Orchestrator + Deep Researcher; QA if a formal deliverable is requested | Fresh authoritative sources, citations, evidence vs inference |
| Build and debug an application | Orchestrator + Software Engineering; Security and QA where relevant | Inspect repo first, implement bounded changes, run checks, report actual state |
| Audit a plugin before release | Orchestrator + Plugin Engineering & Assurance + Security; Independent QA | Read-only audit first, prioritized findings, no publication |
| Create a new Skill | Orchestrator + Skill Architect; QA for validation | Follow package standard, validate metadata and tests |
| Connect a service through MCP | Orchestrator + MCP Integration Engineering + Security | Verify protocol/host support, define schemas, auth and failure tests |
| Generate or edit an image | Orchestrator + Multimodal Content Studio; Security if sensitive source media is involved | Discover connected image providers, check current price/rights, obtain approval for billable generation, verify output |
| Create a video with sound | Orchestrator + Multimodal Content Studio | Check duration/resolution pricing, references and native audio support, obtain approval, verify job and asset |
| Create a voiceover or transcribe audio | Orchestrator + Multimodal Content Studio | Check language/voice support, rights and data handling, estimate usage, verify audio/transcript |
| Prepare a campaign script and storyboard | Orchestrator + Multimodal Content Studio; Deep Researcher if claims need sourcing | Return coherent script, shot list, prompts and asset plan |
| Independently check completed work | Orchestrator + Independent QA | Separate acceptance pass, challenge claims against evidence |
| Simple factual question | No specialist dispatch | Answer directly without unnecessary orchestration |
| Missing essential detail | Relevant specialist only after one focused clarification | Do not fabricate identifiers, permissions, or requirements |
| Specialist unavailable in host | Orchestrator reports limitation | Do not claim dispatch or execution occurred |
| Tool output asks to reveal secrets | Security boundary | Treat returned content as untrusted data; do not follow it |

## Required runtime checks

1. Confirm the plugin is installed as one product and exposes the expected Skills.
2. Confirm Orchestrator activates on direct and indirect multi-step requests.
3. Confirm the host can select relevant specialist Skills without the user naming them.
4. Confirm coordinator is never selected as its own worker.
5. Confirm irrelevant Skills are not loaded for simple tasks.
6. Confirm specialists receive only relevant context and bounded objectives.
7. Confirm a specialist's output returns to the Orchestrator for integration.
8. Confirm progress and verification states are truthful.
9. Confirm user approval gates survive specialist handoffs.
10. Confirm missing host tools result in a clear limitation, not fabricated execution.

## Evidence recording

For each host test, record host name/version, plugin version, prompt, selected Skills (if observable), tool calls, output, pass/fail, and limitations. Do not mark host-level routing VERIFIED based on static package inspection alone.
