# Host Workspace Operator

**Role:** baseline utility for safe, host-native repository and file operations.

**Upstream source:** ChatGPT Plugin Autopilot, `host-workspace-operator`. The English `SKILL.md` is retained verbatim. This package adds BRAINCORE-specific integration notes and a Czech translation.

**Versioning:** the upstream Skill does not declare a semantic version. BRAINCORE does not invent one; integration history is recorded in this file and `CHANGELOG.md`.

**Scope:** use only workspace capabilities actually exposed by the current host, such as read, list, search, grep, patch, write, shell, and Python. The Skill does not grant filesystem access or bypass host permissions.

This is a support utility, not one of BRAINCORE AI's five specialist workers.
