# Migration notes

This cleanup removes the former AWX control-plane integration and Ansible Builder Execution Environment workflow. The repository is now local-first and uses Ansible Core directly on the selected execution host, with a file watcher and interactive approval runner.

## Removed

- AWX controller definitions, credential schemas, bootstrap/reconcile playbooks and AWX API scripts.
- AWX-specific Galaxy dependency and offline vendor workflow.
- Ansible Builder, Navigator and Execution Environment configuration.
- GitLab CI configuration; the selected direction is a custom local runner, which will be implemented separately.

## Retained

- The `nima.platform` collection and its roles.
- Lab, staging and production inventories.
- Operational playbooks and tags.
- Vagrantfile and existing local Vagrant machine state.
- Local secret files and local runtime data, outside Git.

## Compatibility notes

- `collections/requirements-ee.yml` is now `collections/requirements.yml`.
- `requirements-ee.txt` is now `requirements-runtime.txt`.
- The Makefile exposes a generic `make run PLAYBOOK=...` target and only references Playbooks that exist.
- The old `site` target was removed because `playbooks/site.yml` does not exist.
- The existing local changes and untracked inventory documentation from the baseline are retained.

No remote Git history is rewritten and no credentials are rotated by this cleanup. Previously committed credentials and private keys must be treated as exposed.
