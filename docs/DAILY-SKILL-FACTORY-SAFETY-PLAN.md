# BRAINCORE AI Daily Skill Factory: Safe Operating Plan

**Status:** design proposal; not deployed, not scheduled, and no marketplace account has been connected.
**Owner intent:** daily demand research, product creation, independent QA, and controlled marketplace distribution.
**Timezone requested:** Europe/Prague, target 09:00 local time.

## 1. Executive decision

Build a repeatable product pipeline, not a daily content-spam generator. Research runs daily; a new Skill is created only when demand evidence and commercial scoring justify it. Quality and safety gates are mandatory. Marketplace publishing is limited to an explicit allowlist and pre-approved commercial boundaries.

The current ChatGPT automation scheduler supports recurring flexible dayparts, not a guaranteed exact recurring 09:00 execution. Its documented morning target is approximately 08:00. An existing AI MUSIC MAKER task already runs daily at 08:00 Europe/Prague. Therefore no BRAINCORE recurring task is created in this plan. A timezone-aware external scheduler must be selected and tested before promising 09:00.

## 2. Daily workflow

1. **Market intelligence**
   - Research public marketplace listings, reviews, community discussions, GitHub issues, product requests, search trends, and competitor releases.
   - Use at least two genuinely independent source classes for important demand claims.
   - Record query, source URL, access date, source type, evidence excerpt, and confidence.
   - Distinguish evidence of interest (views, stars, comments) from evidence of purchase (verified sales or seller dashboard data).
   - Never infer sales from listing count, installs, views, or a marketplace's promotional claims.

2. **Opportunity scoring**
   Score each candidate from 0 to 100:
   - demonstrated demand: 25
   - willingness to pay / monetization evidence: 20
   - practical user value: 20
   - differentiation: 15
   - feasibility and reliability: 10
   - discoverability / SEO: 10
   Default production threshold: 80/100, with no safety, rights, or factual-integrity failures. Scores are decision aids, not proof of market demand.

3. **Product design and creation**
   - Define one buyer persona, one job-to-be-done, required inputs, outputs, dependencies, and limitations.
   - Create a self-contained SKILL.md plus only necessary references/scripts/examples.
   - Include platform-neutral instructions where possible.
   - Avoid requiring buyers to hold developer-owned API keys or use the author's personal paid accounts.
   - Declare every external service, permission, and expected cost.
   - Never embed secrets, tokens, private data, or copyrighted training material without rights.

4. **Independent quality assurance**
   - A separate QA pass reviews the Skill without relying on the author's claims.
   - Test happy path, negative path, ambiguous input, prompt injection, missing permissions, tool failure, retries, and recovery.
   - Run scripts/tests in an isolated environment with least privilege.
   - Validate package structure, frontmatter, links, examples, reproducibility, and version.
   - Record exact commands, test cases, results, timestamps, and known limitations.
   - Any failed critical test blocks distribution. Never label unexecuted tests as passed.

5. **Commercial and legal review**
   - Verify source and asset licenses, marketplace terms, trademarks, privacy, and third-party API terms.
   - Check the proposed price against competitor offers and user value; do not claim guaranteed earnings.
   - Produce a plain-language product page, use cases, screenshots/illustrations only where licensed, changelog, and support statement.
   - Avoid deceptive claims, fabricated testimonials, invented customer numbers, and unsupported performance promises.

6. **Marketplace packaging and distribution**
   - Create an immutable release artifact with version, checksum, manifest, QA report, and source commit.
   - Submit only to verified marketplace integrations on the allowlist.
   - Prefer marketplaces that require their own human/security moderation before a listing goes live.
   - Store each submission's listing ID, URL, status, submitted version, and review outcome.
   - Update an existing listing only after regression tests and a version diff review.

## 3. Marketplace integration findings (checked 2026-12-24)

### Agensi
- Official creator quickstart says free listings can be published; paid listings require a payout method first.
- Submission is through Creator Studio or from the creator's own agent; new listings are security scanned and checked by a person.
- Official payout documentation says the creator receives 70% of net sale price excluding VAT; Agensi acts as merchant of record and handles VAT. Stripe Connect is listed for EEA, UK, Switzerland, Gibraltar, US and Canada; Zoneless is listed elsewhere.
- No documented public publishing API/official MCP integration was verified in this review. Treat as manual/agent-assisted until a supported API is confirmed.
- Source: https://www.agensi.io/docs/creator-quickstart
- Source: https://www.agensi.io/docs/earnings-and-payouts

### Sigrix
- Official sell page advertises 80% standard creator share, free listing, and human review. Founding seller 15% commission is full; standard is 20%.
- Public repository https://github.com/sigrix-io/sigrix-mcp documents seller MCP tools: create/update drafts, import/export SKILL.md, check drafts, submit for review, list own listings.
- Seller token is scoped to the seller's own drafts. The repository explicitly states the MCP integration does not approve or publish listings; submissions remain pending moderation.
- This is the strongest verified technical candidate for controlled draft creation and submission-for-review.
- The Sigrix MCP connector is not present among the currently available connected ChatGPT tools. It would require an explicit connection/configuration and a seller token stored securely outside source control.
- Sources: https://sigrix.io/sell
- Source: https://github.com/sigrix-io/sigrix-mcp

### MCP Market
- Sell page advertises GitHub sync or SKILL.md upload, seller-controlled pricing, version updates, storefront and sales dashboard.
- The public page does not document a seller API or unattended publishing contract. Do not automate publication until official API documentation and token scopes are confirmed.
- Source: https://mcpmarket.com/sell

### PromptBase
- Sell page explicitly accepts AI prompts and agent Skills (SKILL.md).
- It advertises 0% fee through a seller's own link and 20% through marketplace sales, with Stripe or Zoneless payouts.
- No verified publishing API/MCP integration found in this review.
- Source: https://promptbase.com/sell

## 4. Current connected-tool inventory in this ChatGPT environment

Available tool families observed in this session:
- Firecrawl: web search, scraping, mapping/crawling, and related research tools.
- Parallel: web search, fetch, research, decision and monitoring tools.
- GitHub: repository/file/branch/PR operations.
- Automations: ChatGPT scheduled-task creation and inspection.
- EmpirioLabs AI: model catalog, text/image/video/audio generation tools.
- Canva: design and creative assets.
- Browser: read currently connected browser tabs.
- Supabase, Cloudflare, Vercel, AppDeploy: backend, infrastructure and deployment tools.
- Plugin Management: plugin discovery and permissions.

Important distinction: these are tools available to this ChatGPT session. Their presence does not prove that BRAINCORE's public plugin runtime has access to them. BRAINCORE's current public repo still needs its own MCP server, authentication, authorization, persistent job state, audit trail, and marketplace connectors before it can autonomously invoke them.

The Plugin Management search for Sigrix did not return a Sigrix connector. The Automations event-source listing endpoint returned 404 in this session; no third-party app event trigger was verified. The Automations task list currently includes an active AI MUSIC MAKER daily task at 08:00 Europe/Prague and other unrelated tasks.

## 5. Safe publishing policy

### Allowed after implementation and one-time marketplace onboarding
- Research public information within an approved daily research budget.
- Draft and test Skills in a sandbox.
- Commit source, tests, and reports to a dedicated non-production branch.
- Create marketplace drafts.
- Submit a listing to a marketplace's human moderation queue only if that marketplace and connector are on the approved allowlist and the listing passed all gates.
- Publish or update only within explicit price, product category, account, and content boundaries configured by the owner.

### Never allowed autonomously
- Spend money, buy credits, upgrade plans, start paid API calls, or change billing/payout/bank/tax settings.
- Access, rotate, expose, or write secrets into repositories.
- Claim moderation approval or a live listing before verifying it.
- Bypass marketplace review, platform rules, access controls, or seller identity checks.
- Publish products involving unlicensed IP, personal data, impersonation, deceptive claims, malware, credential theft, or unsafe instructions.
- Modify the private BRAINCORE repository or merge/deploy production changes without separate explicit approval.
- Automatically raise prices, create subscriptions, change revenue share, or accept new marketplace legal terms.

### Per-marketplace allowlist record
Each marketplace must have:
- official domain and verified seller account;
- documented publishing method and API/MCP contract;
- least-privilege token stored in a secrets manager;
- allowed listing types and categories;
- maximum price and whether paid listings are permitted;
- moderation behavior and refund/chargeback terms;
- payout setup completed by the owner;
- test submission using a non-commercial or private draft;
- revocation and incident-response procedure.

## 6. Daily operating budget and rate limits

- Start with a zero-paid-spend policy.
- Use connected research tools only within their existing included quotas; stop if a tool reports a paid credit requirement or quota exhaustion.
- Do not use paid model generation or GPU compute unless the owner approves a separate monthly cap.
- Deduplicate sources and reuse recent evidence with timestamps; perform live refresh only where freshness matters.
- Maximum initial production cadence: at most 3 new Skills per week; research and maintenance can run daily.
- Keep a ledger of tool calls, costs where reported, time, and outputs.

## 7. Required system components before unattended operation

1. Market Intelligence specialist and evidence ledger.
2. Product opportunity scorer with anti-hype checks.
3. Skill Factory with versioned templates.
4. Isolated test runner and independent QA reviewer.
5. Rights, privacy, security, and marketplace policy gate.
6. Artifact registry with immutable releases and checksums.
7. Marketplace adapter interface, initially Sigrix MCP after owner-controlled setup; Agensi/MCP Market/PromptBase adapters only after their official interfaces are verified.
8. Durable job queue, retries, idempotency, audit log, alerts, and per-user authorization.
9. Timezone-aware scheduler that correctly handles Europe/Prague CET/CEST transitions and has a verified 09:00 trigger.
10. Monitoring for failed runs, marketplace rejection, expired credentials, tool quota, and unexpected spend.

## 8. Rollout gates

- **Stage A — Research only:** run market research and produce evidence-backed opportunity reports. No listing creation.
- **Stage B — Local draft and tests:** create Skills in a sandbox, run the full QA suite, create immutable release artifacts.
- **Stage C — Marketplace draft:** connect one seller account and create a private draft. Verify token scope and revocation.
- **Stage D — Submit for moderation:** allow automatic submission only after every release gate passes. Human marketplace moderation remains in force where supported.
- **Stage E — Controlled live listings:** enable automatic live publication only for a marketplace whose official API explicitly supports it, with a pre-approved price/category/account allowlist and owner-defined spend/volume caps.
- **Stage F — Revenue feedback:** import seller dashboard sales, refunds, conversion and customer feedback only through official authorized APIs or owner-provided exports. Use this evidence to prioritize future Skills.

## 9. Scheduling decision

The requested daily target is 09:00 Europe/Prague. The current ChatGPT recurring automation interface only supports flexible dayparts and documents an approximate morning target of 08:00; it does not support a guaranteed recurring 09:00. An active AI MUSIC MAKER automation already runs at 08:00. Therefore this plan does not create a second conflicting ChatGPT automation. Choose a timezone-aware external scheduler or explicitly accept the platform's flexible morning window before activation.

## 10. First implementation sequence

1. Add Market Intelligence, Skill Factory, Skill QA Auditor, and Marketplace Publisher contracts to the unified BRAINCORE architecture.
2. Implement the shared evidence schema, scoring rules, QA report format, and release manifest.
3. Build a no-spend research-only daily prototype using available connected tools.
4. Add Sigrix as the first marketplace adapter after the seller account and token are configured by the owner.
5. Keep Agensi, MCP Market, and PromptBase in research/manual-preparation mode until official automation interfaces are verified.
6. Test the complete lifecycle with a free/private test listing and verify every state transition before enabling paid listings.

**Non-goal:** this system must not promise a fixed monthly income. Its purpose is to maximize the chance of producing useful products and measure actual conversion, refunds, retention, and net revenue.
