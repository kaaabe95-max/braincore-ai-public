# BRAINCORE AI: Own AI Platform and GPU Infrastructure Strategy

**Status:** Proposed architecture and phased engineering plan  
**Version target:** 0.1  
**Scope:** Public BRAINCORE AI platform architecture. This document does not authorize paid infrastructure, provider usage, production deployment, or publication.  
**Principle:** One user-facing AI studio, internally powered by a controlled mix of first-party models and approved provider adapters.

## 1. Product objective

BRAINCORE AI should let a customer describe an outcome in natural language and receive a coherent finished deliverable without manually selecting, subscribing to, or coordinating ten separate AI products.

Example request:

> Create a complete music campaign: an original song, suitable vocals, cover artwork, a music video, captions, and short social-media edits.

The customer interacts with one BRAINCORE workspace, one project, one conversation, one asset library, and one transparent credit/billing experience. BRAINCORE's orchestration layer selects and coordinates the capabilities required behind the scenes.

**Important distinction:** one product does not mean one neural network. A single model is unlikely to be best at music composition, singing, image generation, video, speech, coding, and research simultaneously. BRAINCORE should hide this complexity behind one product experience while retaining specialized models internally.

## 2. Target architecture

```text
Customer: Web / Mobile Web / Plugin
                |
       BRAINCORE Studio UI
                |
       API Gateway + Auth
                |
   Entitlements + Credit Preflight
                |
       Central Orchestrator
                |
       Model / Capability Router
       /       |       |       \
   Music     Image    Video    Voice/Audio
   Worker    Worker   Worker   Worker
       \       |       |       /
         QA + Policy + Provenance
                |
       Asset Library + Project State
                |
       Usage Ledger + Billing
```

Supporting platform services:

- **Control plane:** API gateway, authentication, user/workspace permissions, project state, orchestration, model registry, policy checks, quotas, audit events, billing and usage ledger.
- **Compute plane:** isolated GPU workers for image, video, audio/music, speech and model fine-tuning. Workers can scale independently and should be ephemeral where practical.
- **Data plane:** managed PostgreSQL, object storage for media and model artifacts, encrypted secrets, job queue, logs, metrics and backups.
- **Delivery plane:** signed asset URLs, project library, export/transcode pipeline and user-facing progress/status.

Keep control-plane services separate from GPU inference. Do not run the public API, database, queue and all model workloads on one machine.

## 3. User experience requirements

The customer should not need to understand model names, GPU types, providers, prompts or specialist routing.

BRAINCORE should provide:

1. One natural-language request box and conversational revision loop.
2. One project timeline showing what is planned, running, completed, failed or awaiting approval.
3. One asset library for songs, images, video, audio, scripts and exports.
4. One consistent project history and versioning experience.
5. One credit/usage view with a preflight estimate before billable work.
6. Automatic orchestration, quality checks and retries only when safe and non-duplicative.
7. A clear explanation when a capability is unavailable, rather than pretending that a result was generated.

The model router may select several internal models, but it must return one integrated deliverable and one coherent status to the customer.

## 4. Infrastructure strategy

Do not purchase a large physical GPU server at the beginning. Start with local development for the control plane and rent GPU capacity on demand for bounded experiments. This avoids paying for idle accelerators and allows hardware to be selected from measured model requirements.

### Initial development / R&D

- Control plane: 4–8 vCPU, 16–32 GB RAM, NVMe-backed storage, deployed separately from GPU workers.
- Database: managed PostgreSQL with strict row-level security and automated backups.
- Media storage: object storage with lifecycle and retention policies.
- Queue: durable job queue with idempotent job IDs and retry/dead-letter handling.
- GPU: one rented L40S 48 GB or A100 80 GB class GPU as a benchmark starting point, subject to the selected model's actual VRAM, throughput and licensing requirements.
- Use quantization, batching and model-specific memory optimizations only after quality and correctness tests.

### Small closed beta

- Keep API, database, queue, storage and GPU workers separate.
- Begin with one or more on-demand GPU workers and strict per-user concurrency limits.
- Scale image, audio and video workers independently. Video jobs should not block short text or image requests.
- Add autoscaling only after workload and queue metrics are available.
- Use a provider adapter when it materially improves quality or cost, but never expose provider selection as a customer requirement.

### Commercial scale

- Multiple GPU nodes distributed by modality and workload.
- Separate interactive inference from long-running generation and training.
- Queue-based admission control, per-user quotas, fair scheduling and cancellation.
- Redundant control-plane services, database backups, object-storage durability, observability and incident response.
- Benchmark real concurrency and end-to-end cost before committing to fixed GPU capacity.

### Large-scale training

Training a competitive foundation model from scratch is a separate, much more expensive program. It requires licensed and curated datasets, data engineering, distributed training, evaluation, safety work, ML engineering and a substantial GPU cluster. A single GPU server does not make BRAINCORE equivalent to frontier commercial systems.

## 5. Model ownership and independence roadmap

Use a hybrid strategy at first, then increase first-party model ownership where it produces a real product advantage.

| Stage | Strategy | Intended outcome |
|---|---|---|
| 1 | Provider-neutral adapters and open-weight models with verified licenses | Launch useful capabilities without locking the platform to one vendor |
| 2 | Fine-tuning / LoRA / task-specific adaptation on authorized data | Improve brand style, consistency, language and domain-specific output |
| 3 | First-party specialist models and evaluation datasets | Own selected capabilities and reduce dependence on external providers |
| 4 | Train smaller narrow models from scratch where justified | Build differentiated IP in carefully selected domains |
| 5 | Consider large foundation-model training only with proven demand, data rights, funding and ML operations | Long-term research program, not an initial launch dependency |

Priority order should be decided by measured user value, quality gap, unit economics and legal feasibility. A possible sequence is orchestration/text planning, speech/voice, image adaptation, music generation, and video. This order is a hypothesis to validate, not a fixed commitment.

### Important competitor boundary

Suno, Google's Nano Banana/Gemini image capabilities and ByteDance's Seedream are commercial model offerings. Their quality cannot be recreated merely by renting similar GPUs. Do not assume their proprietary weights are available for self-hosting. Verify the exact model version, license, API terms, output rights and commercial restrictions before integrating any model. Do not copy proprietary weights, datasets or outputs in violation of applicable terms.

## 6. Provider adapter contract

Every model/provider adapter should expose a normalized contract:

- Supported capabilities and operations.
- Model discovery and version information.
- Parameter schema and input/output limits.
- Synchronous or asynchronous job lifecycle.
- Job status, cancellation and result retrieval.
- Current price/usage estimate and actual usage reporting where available.
- Region, latency, rate limits and concurrency limits.
- Data handling, retention and training-use terms.
- Model license, output rights and commercial-use restrictions.
- Error taxonomy, retry safety and idempotency behavior.

The Orchestrator selects a model by quality fit, cost, latency, reliability, language, privacy, licensing and availability. Selection must be observable and reproducible.

## 7. Cost, credits and abuse prevention

No public billable generation should be enabled until all of the following are implemented and tested:

1. Preflight estimate based on current model pricing and exact generation parameters.
2. Explicit user approval or a clearly bounded previously approved budget.
3. Credit reservation before work begins.
4. Idempotent job creation to prevent duplicate charges or duplicate generations.
5. Settlement against actual usage.
6. Refund/release on failure or cancellation according to documented policy.
7. Append-only usage and transaction ledger with protected write paths.
8. Per-user limits, rate limits, concurrency controls and abuse monitoring.
9. Reconciliation for provider timeouts and uncertain job outcomes.
10. Clear separation between free trials, subscription entitlements and purchased credits.

Never silently retry an uncertain paid request. Check the original job before starting another one.

## 8. Security, privacy and rights

- Use per-user or per-workspace authorization; enforce ownership server-side.
- Keep provider keys in server-side secret storage. Never put secrets in browser code, plugin packages, public repositories or model prompts.
- Use least-privilege service identities, key rotation and audit logs.
- Encrypt sensitive data in transit and at rest.
- Define media retention, deletion, export and backup policies.
- Obtain authorization for uploaded reference media and personal data.
- Require documented rights and explicit consent for voice or likeness cloning.
- Record provenance: provider, model/version, prompt, source assets, timestamp, settings, license review and output location.
- Treat prompts, uploads, generated outputs and provider responses as untrusted input.
- Keep a security review and independent QA gate before public release.

## 9. Benchmark gates before choosing hardware

Do not select a permanent GPU fleet from theoretical specifications alone. For every candidate model, record:

- Peak VRAM and RAM use.
- Cold-start and warm-start time.
- Time to first output and total generation latency.
- Throughput at concurrency 1, 2, 4 and higher where safe.
- Output quality against a fixed evaluation set.
- Failure rate, timeout rate and cancellation behavior.
- Cost per successful output, including failed attempts.
- Storage, network and egress costs.
- License and commercial-use status.

A hardware choice is READY only when the benchmark demonstrates acceptable quality, latency, reliability and unit economics for the target workload.

## 10. Phased implementation plan

### Phase A: architecture and proof of feasibility
- Inventory current BRAINCORE skills, repositories, connected services and existing model adapters.
- Define the capability taxonomy, adapter interface and model registry.
- Build a small benchmark harness and fixed evaluation set.
- Compare at least one viable open-weight or permissively licensed candidate per priority modality.
- No paid generation without an explicit budget and approval.

### Phase B: secure control plane
- Implement authentication, workspace isolation, project state and durable job queue.
- Add model routing, provider adapters, status API and audit events.
- Add preflight pricing, credit reservation, settlement, refunds and idempotency.
- Keep production generation disabled until tests pass.

### Phase C: unified creative workflow
- Implement one user-facing studio and asset library.
- Support multi-step plans such as script → storyboard → images → video → voiceover → captions.
- Add quality checks and a consistent revision loop.
- Show truthful progress and provenance.

### Phase D: first-party model ownership
- Fine-tune selected open-weight models on authorized data.
- Evaluate improvements against the fixed benchmark set.
- Track model versions, datasets, licenses and rollback capability.
- Train narrow models from scratch only where the economics and data justify it.

### Phase E: scale
- Add GPU autoscaling and modality-specific pools.
- Introduce capacity planning, SLOs, monitoring and incident response.
- Expand training only after demand and financing are demonstrated.

## 11. Current decision and non-goals

**Recommended decision:** build the platform as one product with a provider-neutral orchestration layer, begin with rented GPU experiments, and progressively replace external dependencies with first-party specialist models where justified.

**Not approved by this document:**
- Buying or renting paid GPU capacity.
- Enabling paid model APIs or provider accounts.
- Starting model training jobs.
- Changing billing, subscriptions or credit prices.
- Production deployment, public release, merging this work, or changing the separate private BRAINCORE repository.

These actions require separate explicit approval.

## 12. Acceptance criteria

This strategy is considered implemented only when:

- A user can submit one natural-language request without manually choosing providers.
- The Orchestrator selects the required capabilities and creates a durable job plan.
- Each provider adapter reports its model, price, rights and data-handling constraints.
- The user sees an integrated result and truthful progress.
- Paid usage is protected by preflight approval, idempotency, reservation, settlement/refund and an append-only ledger.
- Cross-user isolation, authorization, privacy, failure recovery and abuse controls pass tests.
- Independent QA verifies output quality, end-to-end cost and operational readiness.
