# Feature Specification: Repository Server Observability

**Feature Branch**: `002-repo-server-observability`
**Status**: Draft implementation; production rollout pending explicit approval
**Input**: Monitor `repo.our-world.ir` comprehensively using the existing Prometheus, Grafana and Ansible setup.

## User Scenarios

### P1 - See repository host and container health

An operator can review CPU, memory, filesystem, network and disk I/O for `repo-srv-1`, plus resource usage for Nexus, Traefik and MinIO containers.

**Acceptance**: Prometheus scrapes node-exporter and cAdvisor; Grafana has a repo-specific dashboard; both scrape targets have alerts when unavailable.

### P2 - Detect service and certificate failures

An operator is alerted when Nexus health, Docker registry authentication challenge, or MinIO readiness fails, and can see certificate expiry and response time for each HTTPS endpoint.

**Acceptance**: Blackbox probes exist for all three endpoints, use verified TLS, and have availability and certificate expiry alerts.

### P3 - Restrict metrics access

Only the monitoring server can access node-exporter and cAdvisor on the repository host.

**Acceptance**: Exporters bind to the repository host address and the managed firewall allows only the monitoring host's source IP to ports 9100 and 8080.

## Requirements

- Reusable agent behavior MUST live in `nima.platform.observability_agent`; inventory and playbooks MUST remain environment-specific.
- The monitoring dashboard and alert rules MUST be provisioned from Ansible-managed files.
- No Nexus administrator or MinIO root credentials may be added to Prometheus configuration.
- Loki log shipping is outside the first rollout because the public Loki API currently has no authentication; logs must not be sent until that access boundary is secured.
- Existing uncommitted repository changes MUST remain untouched.

## Scope and Constraints

Nexus and MinIO application metrics endpoints require authentication. This feature monitors their public health endpoints and container resources; authenticated business metrics require dedicated least-privilege service credentials and are a later extension. Traefik has no metrics listener enabled currently, so its availability is checked through service endpoints and its container resource metrics through cAdvisor.

Production deployment is gated by the repository constitution's explicit approval requirement. Local implementation and validation can proceed without deploying it.
