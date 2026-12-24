# Local development

## Prepare the execution host

```bash
python3 -m venv .venv
source .venv/bin/activate
make dev-deps
make runtime-deps
make deps
```

## Validate

```bash
make validate
```

Validation is local and non-mutating with respect to managed hosts. It does not replace a change review or a check-mode run.

## Run selected automation

```bash
make list-playbooks
make run PLAYBOOK=playbooks/baseline.yml INVENTORY=inventories/lab/hosts.yml ARGS='--check --diff --limit nginx-server-1'
```

For production, always provide `INVENTORY=inventories/production/hosts.yml` explicitly and use a narrow `--limit`. Review `--check --diff` output before applying changes.

Useful targets:

```bash
make bootstrap ARGS='--check --diff --limit nima-test-1'
make baseline ARGS='--check --diff --limit nima-test-1'
make docker ARGS='--check --diff --limit tools-server-1'
make nginx ARGS='--check --diff --limit nginx-server-1'
make observability ARGS='--check --diff --limit monlog-server-1'
```

`playbooks/network.yml` requires an explicit `target_hosts` value and refuses `all` because network changes can remove the execution host's path to a managed system.

## Vagrant

Vagrant is retained for local disposable test machines. Do not remove `.vagrant/` while a VM is in use, and do not commit its state or SSH keys. The Vagrantfile no longer embeds a fixed password. Optional creation of the `nima` account requires an explicit local password variable; passwordless sudo is an explicit opt-in and should only be used for disposable lab VMs. These source changes do not modify an existing VM; review its current account and sudo state before running `vagrant provision`.

## Change-triggered interactive runner

Start the watcher with `make runner`. It ignores Git/Vagrant/runtime state and installed third-party collections. For each file change it runs `make validate`; only a successful validation opens the execution prompts. The operator selects a Playbook, Inventory, exact host/group and tag. `all` and wildcard targets are rejected. The runner performs `--check --diff` first and asks for an explicit apply confirmation; Production requires typing `APPLY-PRODUCTION`. Check mode is a preview, not a hard security boundary; review tasks and modules that do not fully support it.

Use `make runner-once` for one interactive cycle and `make test-runner` for the runner safety tests. Task selection is tag-based and therefore selects all tasks with the chosen tag, not one arbitrary untagged task.
