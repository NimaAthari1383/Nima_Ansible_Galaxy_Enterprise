# Secrets

No real secret belongs in Git, role defaults, plaintext inventory files, command-line arguments, logs, or generated artifacts.

The automation may consume runtime variables such as:

```yaml
secret_platform_http_proxy: ""
secret_file_service_username: ""
secret_file_service_password: ""
secret_loki_password: ""
secret_nginx_auth_password: ""
```

Start from [`runtime-secrets.example.yml`](examples/runtime-secrets.example.yml), copy it to a protected path outside the repository, populate it securely, encrypt it with Ansible Vault, or use a secret manager lookup. Example:

```bash
ansible-vault create /secure/path/lab-secrets.yml
ansible-playbook -i inventories/lab/hosts.yml playbooks/baseline.yml \
  --ask-vault-pass --extra-vars @/secure/path/lab-secrets.yml
```

Prefer a protected password file or an approved secret manager over typing passwords into shell commands. Never place secrets directly in `-e key=value`, because shell history and process listings may expose them.

## Existing local secret files

The cleanup preserves the existing Lab and Production `secret.yml` files locally as requested. They are excluded from Git going forward, but they are still plaintext and must not be used as a long-term secret-management solution. The file-service credential previously appeared in Git history and must be rotated. The Vagrant private key in Git history must also be considered exposed and replaced. No rotation or remote history rewrite is performed by this cleanup.

AWX bootstrap secret material is moved into `.local-secrets/` and retained locally; that directory is ignored by Git. It is obsolete for the new architecture and should be securely retired after any required credentials have been rotated.
