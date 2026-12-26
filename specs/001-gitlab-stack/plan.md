# Implementation Plan: GitLab Stack Deployment

**Feature**: `001-gitlab-stack` | **Spec**: [spec.md](spec.md)

## Summary

Add a collection role and targeted production playbook that render an Omnibus GitLab Docker Compose project, then document sizing and first deployment in Persian.

## Technical Context

- Platform: Linux Docker host with Compose plugin; direct Omnibus TLS termination.
- Ansible: project-pinned Ansible Core and local `nima.platform` collection.
- Secrets: Ansible Vault variables passed as runtime extra-vars.
- Persistence: named Docker volumes for configuration, logs, GitLab data and backups.
- Ports: web 80/443, SSH 2222, Registry 5050; OS/Ansible SSH remains on 8090.
- Scope: one host deployment; no runner, DNS/firewall provisioning or HA.

## Constitution Check

- Collection, playbook and inventory boundaries preserved.
- No production host address invented; existing local changes retained.
- Credential-bearing Compose file is root-only and generated from Vault inputs.
- Deployment behavior and operating requirements documented.

## Dependency-Ordered Work

1. Define role defaults, validation, Compose template, and deployment playbook.
2. Add environment settings without host membership or plaintext secrets.
3. Document prerequisites, sizing, Vault workflow, execution and backup.
4. Review changed artifacts together; automated validation remains to be run.
