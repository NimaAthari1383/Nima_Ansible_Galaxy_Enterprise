# Feature Specification: GitLab Stack Deployment

**Feature Branch**: `001-gitlab-stack`
**Status**: Implemented locally; validation pending
**Input**: Add a from-zero GitLab setup guide and Ansible deployment code to the existing platform repository.

## User Scenarios

### P1 - Deploy GitLab on a prepared host

An operator prepares a host, DNS and Traefik, adds it to the production inventory, supplies secrets through Vault, previews the deployment and starts GitLab with one playbook.

**Acceptance**: A focused playbook targets only `gitlab_servers`, validates required settings and networks, renders a protected Compose project, starts it, and reports running state.

### P2 - Size and operate the service

An operator can choose a reasonable server size and follow setup, verification and backup guidance.

**Acceptance**: Persian documentation describes resource sizing, prerequisites, exact commands, initial login, backup and maintenance.

## Requirements

- Reusable deployment logic MUST live in `nima.platform`; the playbook MUST remain orchestration-focused.
- Credentials MUST be supplied at runtime through Vault and not committed in plaintext.
- Domains, network names and optional SMTP/object-storage behavior MUST be configurable.
- Existing uncommitted repository changes MUST remain untouched.
- Docs MUST identify missing host/DNS preparation and never invent a production target.

## Scope and Constraints

The role deploys a single Omnibus container on the dedicated GitLab host. Omnibus terminates TLS directly, while DNS and inbound firewall access are prepared separately. Traefik runs on another Docker host and is not part of this data path. GitLab Runner and high availability are outside scope.
