# Inventory design

Each environment has one explicit inventory entry point:

```text
inventories/
├── lab/
│   ├── hosts.yml
│   └── group_vars/
├── staging/hosts.yml
└── production/hosts.yml
```

`hosts.yml` owns topology. `group_vars` owns environment policy. Do not put implementation tasks into inventory and do not put environment-specific IP addresses into collection defaults.

Role variables are namespaced by role, for example `docker_engine_*`, `nginx_setup_*`, `observability_agent_*` and `linux_baseline_*`. This prevents collisions as the inventory grows.

Select the inventory explicitly for each run. The default in `ansible.cfg` is Lab only; it must never be assumed to be the correct target for a production operation.

```bash
ansible-inventory -i inventories/lab/hosts.yml --graph
ansible-inventory -i inventories/production/hosts.yml --graph
```

`ansible_host`, `ansible_port` and `ansible_user` describe the connection. `inventory_hostname` remains the logical inventory name. Bootstrap or migration overrides must be reviewed before use.
