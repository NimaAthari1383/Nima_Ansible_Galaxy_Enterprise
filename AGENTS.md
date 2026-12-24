# Repository Engineering and SDD Policy

This repository is a local-first Ansible automation project. Preserve the `nima.platform` collection boundary, Playbook/inventory separation, Make-based workflows, Vagrant lab support, and documented operational constraints.

## Engineering principles

- Prefer maintainable, modular, testable changes that follow existing conventions.
- Apply clean-code and SOLID principles where appropriate; avoid unnecessary dependencies and abstractions.
- Do not introduce breaking changes or silently remove functionality without justification.
- Never expose, hardcode, or commit credentials, tokens, private keys, or other sensitive configuration.
- Inspect relevant source, dependencies, interactions, compatibility requirements, and tests before editing.
- Prefer focused changes and reuse existing roles, Playbooks, scripts, and validation facilities.

## Spec-driven development

For every substantial feature, use the repository's Spec Kit workflow:

1. Constitution and specification (what and why).
2. Clarification of material ambiguities.
3. Technical plan (how), checklist, and dependency-ordered tasks.
4. Cross-artifact analysis and correction.
5. Implementation in dependency order.
6. Tests and quality checks.
7. Review against the specification and convergence until complete or a documented blocker remains.

Tasks must state an objective, affected components, acceptance criteria, dependencies, and validation. Do not treat planning artifacts as evidence of implementation. Parallelize only genuinely independent work.

## Ansible and security

- Use fully qualified collection names and preserve the `nima.platform` collection boundary.
- Keep Lab, Staging, and Production inventories distinct; do not copy secrets between them.
- Treat inventory, SSH, proxy, local runner, Vagrant and privilege-escalation changes as security-sensitive.
- Preserve backward compatibility for roles and variables unless a change is explicitly justified.

## Validation and documentation

After implementation, run applicable structural checks, YAML/Jinja validation, ansible-lint, syntax checks, unit/integration tests, and collection build checks. Report only commands that actually passed. If a check cannot run, state the exact reason.

Keep architecture, dependencies, configuration, environment variables, setup, testing, and operational constraints synchronized. Do not commit or push changes without explicit user direction.

## Approval boundaries

Ask before deleting important data, overwriting uncommitted work, making destructive migrations, modifying production infrastructure, force-pushing, publishing, or deploying. Ordinary local edits and safe validation are permitted.
