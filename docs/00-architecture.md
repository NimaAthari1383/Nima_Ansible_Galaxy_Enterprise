# Architecture

## Design goal

The repository is a local-first Ansible automation project. It separates reusable implementation, environment-specific inventory, and orchestration while keeping one Git repository.

```text
Local operator / future interactive runner
                 |
                 v
       playbooks/*.yml + inventories/<env>/
                 |
                 v
 collections/ansible_collections/nima/platform/
                 |
                 +--> roles/linux_baseline
                 +--> roles/docker_engine
                 +--> roles/nginx_setup
                 +--> roles/observability_agent
                 +--> roles/gitlab_stack
                 +--> playbooks/monitoring_server.yml
                 +--> roles/ssh_bootstrap
                 +--> roles/privileged_access
                 +--> roles/linux_network
```

The playbooks define targeting, rollout and role composition. Roles contain reusable implementation. Inventory owns host/group membership and environment policy. Secrets are supplied at runtime through Ansible Vault or an approved secret manager.

## Monitoring servers

Production monitoring nodes belong to the `monitoring_servers` inventory group and are reconciled with `playbooks/monitoring_server.yml`. The playbook validates the Prometheus and Loki Compose projects, normalizes mounted configuration permissions, removes stale Compose orphans, and starts the declared stacks. Stack locations are shared through `inventories/production/group_vars/monitoring_servers/main.yml` and can be overridden per future host.

The monitoring routers use the `letsencrypt` Traefik certificate resolver. Loki is published as `logs-observability.our-world.ir`; its DNS record must point to the Traefik host before ACME issuance can succeed.

## GitLab

GitLab CE runs as an Omnibus Docker container through `playbooks/gitlab_server.yml` and the `nima.platform.gitlab_stack` role. Production host membership belongs in the `gitlab_servers` inventory group; deployment settings live in its group vars, and credentials are passed with Ansible Vault. GitLab terminates TLS directly on its dedicated host because Traefik is on a different Docker host and bridge networks are local to each host. The web service uses ports 80/443, SSH uses 2222, and the registry uses 5050. See [GitLab setup](gitlab-setup-fa.md) for sizing, prerequisites and operations.

## Boundaries

- **Collection:** reusable logic, namespaced role variables, safe defaults.
- **Inventory:** host/group membership and environment-specific configuration.
- **Playbooks:** orchestration and rollout.
- **Local execution host:** Ansible Core, Python dependencies and Galaxy collections.
- **Vagrant:** disposable local test infrastructure only; it is not the production execution controller.
- **Secrets:** encrypted or retrieved at runtime; never committed in plaintext.

## Execution model

Ansible currently runs through the local CLI and Makefile. The interactive local runner in `runner/runner.py` watches repository changes, validates the project, asks the operator to choose a Playbook, tag, inventory and target hosts, runs check mode, and invokes Ansible only after explicit approval.

## Collection lifecycle

The local collection lives at `collections/ansible_collections/nima/platform`. Third-party collection dependencies are pinned in `collections/requirements.yml`. The collection can later be published independently without changing the fully qualified role names used by Playbooks.
