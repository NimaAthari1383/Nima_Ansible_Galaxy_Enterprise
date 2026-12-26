# Proxy stack Ansible deployment

The production entry point is `playbooks/proxy_server.yml` and targets the
`proxy_servers` group. Add `open-srv-1` to that group in the production
inventory. The role validates existing Xray, MTProxy and Docker services and
the expected listening ports.

## Secrets without plaintext in Git

Create an encrypted Vault file outside the repository:

```bash
ansible-vault create /secure/path/production-proxy-vault.yml
```

Content:

```yaml
secret_proxy_user: your_proxy_user
secret_proxy_password: your_new_password
```

The target server still needs a runtime-readable credential for Xray because
Xray does not support an Ansible Vault file directly. Ansible decrypts the
Vault value only during the run; use mode `0600` for rendered files and never
commit the rendered server config.

## Verify without firewall changes

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/proxy_server.yml \
  --limit open-srv-1 --check --diff --ask-vault-pass \
  --extra-vars @/secure/path/production-proxy-vault.yml
```

## Enable firewall only after filling CIDRs

Set `proxy_stack_admin_cidrs` and
`proxy_stack_http_proxy_client_cidrs` in the production group variables first.
Then run:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/proxy_server.yml \
  --limit open-srv-1 --ask-vault-pass \
  -e proxy_stack_manage_firewall=true \
  --extra-vars @/secure/path/production-proxy-vault.yml
```

The role intentionally refuses to enable the firewall with empty allowlists.
