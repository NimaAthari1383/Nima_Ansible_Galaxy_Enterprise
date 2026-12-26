# Implementation Plan: Repository Server Observability

## Technical approach

1. Extend the existing observability agent role with an isolated metrics-only mode using node-exporter and cAdvisor in host networking mode.
2. Add repo-specific inventory values and narrowly scoped inbound firewall rules for the monitoring server.
3. Add a focused Ansible playbook to reconcile the repo exporters, Prometheus jobs, blackbox probes, alerts and Grafana dashboard.
4. Validate rendered Compose, Prometheus configuration/rules, Ansible syntax, inventory resolution and remote probe reachability before production rollout.

## Security and operations

- Exporter ports are filtered by the repository host INPUT firewall; only `185.18.214.104/32` is allowed.
- HTTPS probes verify certificates normally.
- Do not collect logs into the currently unauthenticated public Loki endpoint.
- Rollback removes the repo-specific scrape block, file-SD targets, dashboard/rules and the exporter Compose project; restore the prior firewall rules from the managed inventory.

## Dependencies

- Prometheus and Grafana already run on `monlog-srv-1`.
- Repo host can reach the configured image registries.
- DNS and HTTPS endpoints for Nexus, Docker registry and MinIO resolve and present valid certificates.

## Validation plan

- YAML parse and Ansible syntax check for production inventory/playbooks.
- Check rendered Compose syntax and metric listener arguments.
- Check Prometheus configuration and rules with `promtool` on the monitoring host.
- Confirm exporter scrape targets become `UP` and Blackbox reports expected status codes.
- Confirm exporter ports reject non-monitoring sources.
