# Model Provider and Billing Policy

BRAINCORE AI supports a provider-neutral multimodal generation layer. The Skill package contains routing instructions, not model weights or a hosted generation service.

## Capability adapters
Each provider adapter must declare supported modalities (text, image, video, audio, speech-to-text), generation/edit operations, model discovery, parameter schema, asynchronous job lifecycle, usage/cost reporting, account identity, data-retention terms, and license/usage restrictions.

## Optional initial model set
Checked against the EmpirioLabs catalog on 2026-12-23. This is a snapshot, not a permanent price list or a promise that a customer has access.

| Capability | Candidate | Observed price | Notes |
|---|---|---:|---|
| Image | FLUX.2 Klein 4B | $0.0085/image | Apache 2.0 model weights; hosted service terms still need review |
| Video | MiniMax H3 | $0.10/sec 768p; $0.163/sec 2K | 4–15 seconds, native stereo audio; 6s estimate $0.60 / $0.978 |
| Speech | Qwen Audio 3.1 TTS | $0.27/M input tokens + $2.12/M generated audio tokens | Exact cost varies with generated audio length |
| Text | DeepSeek V4 Flash | $0.44/M input + $1.32/M output tokens | Scripts, captions, prompt writing and planning |

Prices are USD, exclude taxes and possible provider-specific fees, and may change. Always fetch current model details and calculate the exact request estimate before billing.

## Public product requirements
- Never ship a developer's personal API key or route customer requests through a developer's private account without an explicit, reviewed commercial design.
- Prefer customer-owned provider connections or a secure server-side BYOK flow.
- If the product pays for generation, implement per-user quotas, explicit pricing, idempotency, append-only usage ledger, refund/settlement rules, and abuse controls before enabling generation.
- Store provider credentials in server-side secret storage, never in browser code or Skill text.
- Separate generation metadata from private source media and define retention/deletion behavior.
- Verify provider terms, model license, output rights, commercial use, and prohibited-content rules before enabling a model for public sale.
- Model discovery is dynamic; never rely on stale model IDs, pricing, or unsupported parameters.
