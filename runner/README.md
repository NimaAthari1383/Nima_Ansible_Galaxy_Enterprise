# Local Ansible Runner

`runner.py` watches the repository for file creation, modification, deletion and rename events. It ignores Git/Vagrant state, local secrets, generated files, logs and installed third-party Galaxy collections.

## Start

```bash
make runner
```

For one interactive cycle without starting the watcher:

```bash
make runner-once
```

## Pipeline behavior

1. Wait for a debounced repository file change.
2. Run `make validate`.
3. Stop if validation fails.
4. Ask for Playbook and Inventory.
5. Load the selected Inventory and accept only exact host/group names. `all`, `*` and `ungrouped` are rejected.
6. Display the Playbook task list and ask for an Ansible tag. A selected tag runs every task carrying that tag. An untagged task cannot be selected individually.
7. Run `ansible-playbook --check --diff` against the selected target.
8. Ask for a second explicit confirmation before applying. Production requires the exact text `APPLY-PRODUCTION`.

The runner never chooses a Playbook, tag, Inventory or target automatically. It does not execute a real run after a validation failure or a failed check-mode run.

## Security notes

- Run the watcher as the least-privileged local account that has the required SSH access.
- Keep SSH keys and Vault password files outside Git. If needed, export `ANSIBLE_VAULT_PASSWORD_FILE` in the runner's environment before starting it.
- `--check` is not a security boundary; modules and shell/command tasks may not fully support check mode. Review the Playbook and its tasks before applying.
- Do not use the runner for Production until credentials have been rotated and the exposed Git history has been addressed.

## Tests

```bash
make test-runner
```
