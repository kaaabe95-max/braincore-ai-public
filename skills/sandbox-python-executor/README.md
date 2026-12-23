# Sandbox Python Executor

**Role:** baseline utility for deterministic, evidence-producing Python execution when the current host exposes Python.

**Upstream source:** ChatGPT Plugin Autopilot, `sandbox-python-executor`. The English `SKILL.md` is retained verbatim. This package adds BRAINCORE-specific integration notes and a Czech translation.

**Versioning:** the upstream Skill does not declare a semantic version. BRAINCORE does not invent one; integration history is recorded in this file and `CHANGELOG.md`.

**Scope:** deterministic parsing, transformations, hashing, archive inspection, repository checks, and verification. It is not a remote code runner, does not create an MCP dependency, and must not be used to expose secrets or perform arbitrary network activity.

This is a support utility, not one of BRAINCORE AI's five specialist workers.
