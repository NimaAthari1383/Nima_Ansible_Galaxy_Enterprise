# Tasks: Repository Server Observability

- [x] Record scope, acceptance criteria, security boundaries and validation plan.
- [x] Add metrics-only exporter mode to `nima.platform.observability_agent`.
- [x] Add repo inventory membership, exporter versions and source-restricted firewall rules.
- [x] Add Prometheus node/cAdvisor jobs and HTTPS blackbox probes.
- [x] Add repo host alert rules and Grafana dashboard.
- [x] Run local Ansible/YAML checks and production inventory syntax validation.
- [ ] Obtain explicit production rollout approval, then deploy and verify live targets.
- [ ] Add authenticated Nexus/MinIO metrics and secure Loki log collection when least-privilege credentials and Loki access control are available.
