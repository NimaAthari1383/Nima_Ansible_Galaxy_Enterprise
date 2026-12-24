# Validation

The repository provides these validation layers through `make validate`:

1. `scripts/validate_structure.py` checks YAML/Jinja syntax, local role references, static task imports, file sources, collection metadata and secret-safety rules.
2. `ansible-inventory --graph` verifies inventory parsing.
3. `yamllint` checks YAML style and structural errors.
4. `ansible-lint` checks Playbooks and the local collection.
5. `ansible-playbook --syntax-check` checks every top-level Playbook against the selected inventory.

Run validation before any execution. For operational changes, also run the selected Playbook in check mode with a narrow `--limit`, inspect the diff, and obtain explicit operator approval before applying it.

Molecule or disposable-VM integration tests can be added later. Vagrant remains available for local test infrastructure.

## Interactive pipeline

`make runner` watches non-ignored project files and runs the same `make validate` gate after a debounced change. A validation failure prevents execution prompts. A successful validation opens explicit Playbook, Inventory, target and tag selection, followed by check mode and a separate apply confirmation. The runner is local; it does not depend on GitLab, GitHub Actions, AWX or a container execution environment.
