# BRAINCORE AI public release readiness

**Current state: BLOCKED / PREPARATION ONLY**  
**Private source release to preserve:** 0.3.11  
**Public repository:** https://github.com/kaaabe95-max/braincore-ai-public

## Preservation
- [x] Confirm the original plugin identity and current release.
- [x] Confirm the original plugin is USER scope and PRIVATE.
- [x] Create a separate public repository.
- [ ] Export and archive the exact private 0.3.11 package for reproducible comparison.
- [x] Copy 49 text source files into this separate repository; binary icon asset remains pending.
- [x] Automated scan of copied text sources for common API-key patterns, email addresses, and private/preview URLs found no matches. Calendar dates in changelogs were false positives.
- [ ] Complete human review of intellectual-property ownership, third-party attributions, and all public-facing content.

## Package validation
- [x] Confirm both JSON manifests parse and agree on public package name braincore-ai, version 0.3.12, display name, and short description. Full platform schema validation remains pending.
- [ ] Validate all six Skills, their metadata, references, translations, and links.
- [ ] Check that no Skill promises capabilities, tools, persistent execution, or account access that the host does not provide.
- [ ] Review safety, privacy, and prompt-injection handling.
- [ ] Resolve the project license and third-party attribution questions.
- [ ] Decide whether public distribution includes all Skills or a reduced, reviewed set.
- [ ] Run the new GitHub Actions package workflow, download the ZIP artifact, and inspect its contents.

## Public listing and policy
- [x] Draft project overview page.
- [x] Draft preliminary privacy notice.
- [x] Draft preliminary terms of use.
- [x] Add support contact route through GitHub Issues.
- [ ] Review legal wording and identify the actual publisher/operator information.
- [ ] Confirm whether the selected platform submission path requires additional verified website, support, privacy, and terms URLs.
- [ ] Enable GitHub Pages in repository Settings using GitHub Actions and verify every page over HTTPS. Deployment workflow has been added.
- [ ] Complete publisher identity verification in the platform dashboard.

## Functional and quality review
- [x] Prepare five positive and three negative acceptance scenarios in TEST-PLAN.md (not yet executed; MCP-only review requirements do not automatically apply to this Skills-only package).
- [ ] Run all applicable tests in the intended host and record evidence. All proposed scenarios remain NOT RUN.
- [ ] Confirm that every advertised feature is implemented and reproducible.
- [ ] Prepare release notes and a concise walkthrough if required.
- [ ] Check accessibility, mobile layout, and broken links.

## Publication gate
- [ ] Submit the reviewed public package for platform review only after all required gates pass.
- [ ] Do not click the final publish action until the user explicitly approves publication after review.

## Known limitations to disclose
- The package itself is a Skills/instructions bundle, not an AI model or hosted backend.
- It does not grant API credits, an MCP server, persistent background execution, or unrestricted account/history/contact access.
- Recognition of friends or voice identity is not a verified capability of this package.
- Directory listing and approval are controlled by the platform and are not guaranteed.


## Current implementation note

- Public package name: `braincore-ai`; public preparation version: `0.3.12`.
- Private source remains `central-ai-hub-core` version `0.3.11`, USER scope, PRIVATE. It has not been edited.
- 49 text files from the private source package were copied into this repository, with legacy KABECORE/CENTRAL AI HUB branding normalized to BRAINCORE AI.
- The original binary icon was not copied because the source-file reader exposes text files only. The public manifests currently omit icon paths rather than pointing to a missing asset.
- No complete ZIP artifact has been built or validated yet. No platform submission or publication has occurred.
- GitHub Pages deployment workflow is prepared; Pages still needs to be enabled in repository settings and deployment verified.

- Initial GitHub Pages workflow run failed at `configure-pages` because Pages is not enabled/configured for Actions. No site deployment occurred. Enable Pages in repository Settings before retrying.

- A reproducible ZIP-build workflow has been added. It validates both manifests and the six primary Skill headers before producing an artifact; it has not yet been run.
