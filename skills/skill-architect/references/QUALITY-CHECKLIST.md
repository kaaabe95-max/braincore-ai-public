# BRAINCORE AI — Skill Quality Checklist

Use this checklist before an initial release and after a significant update.

## A. Purpose and design
- [ ] The Skill solves a clear, specific problem.
- [ ] Activation and non-activation situations are documented.
- [ ] The available catalog was checked for duplicates.
- [ ] Differences from existing Skills are clear.
- [ ] Scope and boundaries are explicit.

## B. Structure and metadata
- [ ] `skills/<skill-id>/SKILL.md` exists.
- [ ] `README.md` exists.
- [ ] `CHANGELOG.md` exists.
- [ ] YAML frontmatter contains `name`, `description`, and `metadata.version` in the Agent Skills format.
- [ ] The lowercase kebab-case name matches the directory.
- [ ] The version follows Semantic Versioning.
- [ ] Relative links point to existing files.

## C. Content and portability
- [ ] Instructions are self-contained and understandable.
- [ ] The workflow has clear steps.
- [ ] Decision rules address ambiguity.
- [ ] Limitations and error states are documented.
- [ ] Result verification is concrete.
- [ ] No undocumented hidden assumptions are required.
- [ ] Platform-specific tools are marked as dependencies.
- [ ] Installation follows the target platform's current official documentation.
- [ ] No unsupported installation method or universal tool availability is assumed.

## D. Safety
- [ ] No passwords, tokens, keys, or personal data are included.
- [ ] Least privilege and privacy are respected.
- [ ] Paid and irreversible actions have approval rules.
- [ ] Access restrictions cannot be bypassed.
- [ ] Relevant legal and safety limitations are respected.
- [ ] The Skill prohibits pretending that work or tests were performed.

## E. Testing
- [ ] A normal scenario was tested.
- [ ] An ambiguous or incomplete input was tested.
- [ ] A risky scenario or missing permission was tested.
- [ ] Outputs match expected behavior.
- [ ] Unverified areas are clearly labelled.
- [ ] Target-platform testing is distinguished from file validation.
- [ ] Compatibility is documented per named platform and version.
- [ ] Normal, ambiguous, and safety scenarios include environment and date in actual test records.
- [ ] Available validator and installer tests were run; unavailable tests are marked NOT RUN.
- [ ] Automated structure and link checks passed, or their absence is documented.

## F. Release and catalog
- [ ] README matches the current package.
- [ ] CHANGELOG describes the release.
- [ ] Root catalog contains the correct name, version, and link.
- [ ] Files were re-read and verified after upload.
- [ ] Release report lists actual checks and known limitations.

## Review result

- **PASS:** all required items are satisfied.
- **PASS WITH LIMITATIONS:** core requirements are met, but some platform or functional tests could not be performed; limitations are stated.
- **BLOCKED:** required files, safety requirements, metadata, or essential verification are missing.

Never use PASS when declared checks were not performed.