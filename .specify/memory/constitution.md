# Nima Ansible Platform Constitution

## Core Principles

### I. Preserve the Repository Architecture

Changes MUST respect the separation between the `nima.platform` Galaxy collection, thin orchestration Playbooks, environment-specific inventories, and local execution tooling. Reusable behavior belongs in the collection; Playbooks should remain orchestration-focused. Fully qualified collection names and existing role boundaries MUST be preserved.

### II. Specification Before Substantial Change

Every substantial feature or cross-cutting change MUST have a specification describing what and why, followed by clarification of material ambiguities, a technical plan describing how, dependency-ordered tasks, cross-artifact analysis, implementation, validation, and convergence. Plans and tasks are not evidence of implementation. Minor maintenance changes MAY use focused edits and the repository's normal validation workflow.

### III. Secure and Environment-Aware Automation

Secrets, tokens, private keys, and credentials MUST never be committed, hardcoded, logged, or copied between Lab, Staging, and Production inventories. Security-sensitive changes involving SSH, proxies, inventories, local execution, or privilege escalation MUST document assumptions and preserve existing trust boundaries. Safe examples and schemas MAY be tracked; local secret inputs MUST remain excluded.

### IV. Idempotent, Maintainable Ansible

Roles, tasks, templates, and Playbooks MUST be idempotent, modular, readable, and compatible with the repository's supported Ansible versions. Prefer existing roles, variables, modules, and validation facilities over new dependencies or abstractions. Breaking changes or removal of behavior require explicit justification, migration notes, and compatibility review.

### V. Validation Is Part of the Change

Each implementation MUST run applicable structural checks, YAML/Jinja validation, ansible-lint, syntax checks, unit or integration tests, and build checks. Validation MUST cover affected inventories and workflows when practical. A result may be reported as passing only when the command actually ran successfully; unavailable checks and their exact causes MUST be recorded.

## Operational and Quality Requirements

- Documentation MUST remain synchronized with architecture, dependencies, configuration, environment variables, setup, testing, and operational constraints.
- Changes MUST avoid unnecessary dependencies and abstractions and SHOULD follow existing Make targets and local-development procedures.
- Performance and reliability changes MUST consider idempotence, repeatability, failure handling, safe rollout, and rollback or recovery.
- Production infrastructure changes, destructive migrations, deletion of important data, force-pushes, deployments, publishing, and overwriting uncommitted work require explicit approval.

## Definition of Done

A change is done only when its specification and implementation agree, affected code and documentation are updated, dependency-ordered tasks are complete, relevant automated checks have passed (or blockers are documented), security and backward compatibility have been reviewed, and convergence finds no remaining required work.

## Governance

This constitution governs Spec Kit artifacts and repository changes together with `AGENTS.md`. Amendments MUST be documented here, include rationale and impact, and remain compatible with repository security and operational constraints.

**Version**: 1.1.0 | **Ratified**: 2026-11-08 | **Last Amended**: 2026-12-23
