# GitLab Stack role

Deploys one GitLab CE Omnibus container using Docker Compose. The target must already have Docker. GitLab terminates TLS directly on ports 80/443, publishes SSH on 2222 and the Registry on 5050, and does not depend on Traefik or shared Docker networks. DNS and firewall rules must point to/allow the GitLab host. The role writes a root-only Compose file because it contains initial and optional service credentials.

Required secret: `gitlab_root_password` (16 characters or longer), supplied by Ansible Vault. SMTP and MinIO settings are optional and validated when enabled. The role does not create a host, DNS record, firewall rule, Docker Engine, Traefik, or backup schedule.

Run through `playbooks/gitlab_server.yml`; see [the deployment guide](../../../../../../docs/gitlab-setup-fa.md) for sizing and operator steps.
