# docker_engine

Installs Docker Engine from a configurable Debian-compatible repository and manages daemon/proxy settings.

Use the role with the FQCN `nima.platform.docker_engine`. All public role variables are prefixed with `docker_engine_` so the role can coexist safely with other roles in large inventories.

By default the role manages Docker's official APT repository. Inventory can instead set `docker_engine_manage_repository: false` and provide distribution package names when an internal Ubuntu/Debian mirror is available but the public Docker repository is blocked. In that mode the role removes its stale Docker source and key before package installation. Repository mode can use the host's `ansible_facts['distribution_release']`; it does not assume one Ubuntu codename for every host. The registry mirror and insecure registries are explicit inventory settings; no local test domains are embedded in the daemon template.
