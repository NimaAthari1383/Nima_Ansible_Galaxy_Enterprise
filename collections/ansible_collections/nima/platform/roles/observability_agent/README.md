# observability_agent

Use as `nima.platform.observability_agent`.

`metrics` mode deploys node-exporter and cAdvisor without log collection. The listener address is configurable; firewall access must be limited to the Prometheus server. `prom` mode renders the Promtail/cAdvisor/node-exporter compose bundle. Loki credentials must come from a secret backend when Loki requires authentication. `elk` is deliberately rejected until the implementation exists, instead of silently doing nothing.
