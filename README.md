# Nima Ansible Platform Automation

A local-first Ansible repository for managing Linux infrastructure. The repository keeps reusable automation in the `nima.platform` collection, environment-specific configuration in separate inventories, and orchestration in top-level Playbooks.

This repository does not depend on AWX, Ansible Automation Platform, Ansible Builder, or Ansible Navigator. Ansible runs directly on the selected local execution host. An interactive local pipeline/runner is included in `runner/runner.py`. It watches project files, runs validation after a change, and then asks for the Playbook, inventory, host/group and task tag. It performs a check-mode run first and requires a separate explicit confirmation before applying changes. Check mode is a preview, not a hard security boundary; review tasks and modules that do not fully support it.

## Repository layout

```text
.
├── collections/
│   ├── requirements.yml
│   └── ansible_collections/nima/platform/
├── inventories/
│   ├── lab/hosts.yml
│   ├── staging/hosts.yml
│   └── production/hosts.yml
├── playbooks/
├── scripts/validate_structure.py
├── docs/
├── Vagrantfile
├── ansible.cfg
├── Makefile
├── requirements-dev.txt
└── requirements-runtime.txt
```

## Requirements

- Python 3.12 or newer (use a version supported by the pinned `ansible-core`).
- Ansible Core `2.20.8`.
- Git.
- Vagrant and a supported provider (VirtualBox or libvirt) only when using the local lab VMs.

## Initial setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make dev-deps
make runtime-deps
make deps
```

## Validate before running

```bash
make validate
```

The validation target checks repository structure, inventory parsing, YAML style, Ansible lint, and Playbook syntax. These checks do not modify managed hosts.

## Interactive change-triggered runner

Install development dependencies (including `watchdog`) and start the watcher:

```bash
make runner
```

After a file changes, the runner debounces events, runs `make validate`, and only on success prompts for Playbook, Inventory, exact host/group target and an Ansible tag. It rejects `all` and `*`, runs `--check --diff` first, and requires `APPLY` (or `APPLY-PRODUCTION` for Production) before the real run. Stop it with `Ctrl+C`. For one manual cycle use `make runner-once`.

Task selection is tag-based: a selected tag runs every task carrying that tag. Individual tasks without a unique tag cannot be selected separately yet; add explicit tags to those tasks before relying on fine-grained task selection.

## Run a Playbook

Always select the intended inventory and target explicitly, especially for production:

```bash
make list-playbooks
make run PLAYBOOK=playbooks/baseline.yml INVENTORY=inventories/lab/hosts.yml ARGS='--check --diff --limit nginx-server-1'
```

After reviewing the check-mode output, run without `--check` only when you intend to apply the change.

Convenience targets include `make bootstrap`, `make baseline`, `make docker`, `make nginx`, `make observability`, and `make zsh`.

`playbooks/network.yml` requires an explicit `target_hosts` value and refuses `all` because network changes can interrupt management access.

## Vagrant lab

`Vagrantfile` is retained for local test machines. Existing `.vagrant/` machine state is local-only and must not be committed. The Vagrantfile no longer sets a fixed `nima:nima` password. If you explicitly need the optional `nima` account, provide `NIMA_VAGRANT_PASSWORD` through a secure local environment mechanism. Passwordless sudo is disabled unless `NIMA_VAGRANT_ALLOW_NOPASSWD_SUDO=1` is deliberately set for a disposable lab VM.

The Vagrantfile edit does not alter an already-running VM. Its previously provisioned users and sudo rules remain unchanged until you explicitly reprovision it; do not run `vagrant provision` until those existing credentials and access requirements have been reviewed. Do not destroy or recreate an existing VM as part of repository cleanup.

## Secrets

Never commit plaintext passwords, tokens, private keys, or local secret files. Use Ansible Vault or a secret manager and keep password files outside Git. Existing local secret files are intentionally preserved during this cleanup, but the previously committed file-service credential and Vagrant private key must be treated as exposed and rotated. Removing a file from the current working tree does not erase it from Git history.

See [Secrets](docs/03-secrets.md) and [Inventory design](docs/02-inventory.md).

## GitLab deployment

For a new GitLab CE Omnibus deployment on Docker, see the Persian [GitLab setup guide](docs/gitlab-setup-fa.md). The deployment playbook is `playbooks/gitlab_server.yml`; it targets the `gitlab_servers` inventory group and reads credentials from Ansible Vault. Add the real host and DNS settings before running it.

## Repository server monitoring

The focused production monitoring workflow for Nexus, MinIO, Traefik and the `repo-srv-1` host is documented in [Repository server observability](docs/repo-server-observability-fa.md). Metrics and dashboard provisioning use `playbooks/repo_server_monitoring.yml`; protected Loki log shipping uses `playbooks/repo_server_logs.yml`.

## Collection

The maintained collection is `nima.platform`. Third-party runtime dependencies are declared in `collections/requirements.yml` and installed with `make deps`. Build the local collection artifact with `make build-collection`.
