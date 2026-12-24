# inventories/lab/group_vars/all

[English](#english) · [فارسی](#فارسی)

## English

General settings for all hosts in this environment. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [auditd.yml](auditd.yml) | Auditd policy: log size and retention count, low-space and disk-error actions, GRUB parameters, and audit rule activation. |
| [backup.yaml](backup.yaml) | Traefik and Nexus volume names and backup destinations. Defining these variables does not create a backup job. |
| [dns.yml](dns.yml) | Domain, primary and fallback DNS, DNSSEC, DNS-over-TLS, nameservers and optional hosts entries. |
| [hardening.yml](hardening.yml) | Sudo users, timezone, rollout batch size, shell timeout, fail2ban, limits, sysctl and Lynis settings. |
| [iptables.yml](iptables.yml) | Firewall management switches, rule file, additional rules and SSH-related configuration. |
| [observability.yaml](observability.yaml) | General monlog path and Loki endpoint settings. The tables identify source references for each variable. |
| [packages.yaml](packages.yaml) | Baseline package list. A group-specific list can replace the general group list. |
| [platform.yml](platform.yml) | Environment switches for root bashrc, APT mirror and distribution release, insecure APT, package upgrades and GRUB installation device. |
| [proxy.yaml](proxy.yaml) | Proxy environment and APT proxy address/port. Runner proxy, Docker service proxy and local runner proxy bypass are separate settings. |
| [repo-server.yaml](repo-server.yaml) | Nexus/Traefik names, images, versions, domains and blobstore configuration. Defined data does not imply an installation role exists. |
| Secret inputs | Local-only runtime values for the proxy, key service, Loki and Nginx. See the [Secrets guide](../../../../docs/03-secrets.md). |

### [auditd.yml](auditd.yml)

Auditd policy: log size and retention count, low-space and disk-error actions, GRUB parameters, and audit rule activation.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_auditd_apply_audit_rules` | string | Auditd option `apply_audit_rules`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_auditd_action_mail_acct` | string | Auditd option `action_mail_acct`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_admin_space_left_action` | string | Auditd option `admin_space_left_action`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_disk_error_action` | string | Auditd option `disk_error_action`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_disk_full_action` | string | Auditd option `disk_full_action`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_max_log_file` | number | Auditd option `max_log_file`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_max_log_file_action` | string | Auditd option `max_log_file_action`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_mode` | number | Auditd option `mode`; applied by auditd tasks | [hardening.rules.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hardening.rules.j2) |
| `linux_baseline_auditd_num_logs` | number | Auditd option `num_logs`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_space_left` | number | Auditd option `space_left`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_space_left_action` | string | Auditd option `space_left_action`; applied by auditd tasks | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_grub_audit_backlog_cmdline` | string | Bootloader/kernel setting: `audit_backlog_cmdline` | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_grub_audit_cmdline` | string | Bootloader/kernel setting: `audit_cmdline` | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |

### [backup.yaml](backup.yaml)

Traefik and Nexus volume names and backup destinations. Defining these variables does not create a backup job.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `docker_root_directory` | string | Dir; component `docker_root` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `traefik_backup_volume_name` | string | Name; component `traefik_backup_volume` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `traefik_destination_backup_dir` | string | Dir; component `traefik_destination_backup` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `nexus_backup_volume_name` | string | Name; component `nexus_backup_volume` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `nexus_destination_backup_dir` | string | Dir; component `nexus_destination_backup` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |

### [dns.yml](dns.yml)

Domain, primary and fallback DNS, DNSSEC, DNS-over-TLS, nameservers and optional hosts entries.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_domain_name` | string | Domain name | [hosts.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolv.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolv.conf.j2) |
| `linux_baseline_dns` | string | Setting `dns`; inspect the source references for exact behavior | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_fallback_dns` | string | Setting `fallback_dns`; inspect the source references for exact behavior | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_dnssec` | string | Setting `dnssec`; inspect the source references for exact behavior | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_dns_over_tls` | string | Setting `dns_over_tls`; inspect the source references for exact behavior | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_nameservers` | list | Nameservers | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml), [resolv.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolv.conf.j2) |
| `linux_baseline_hosts_entries` | list | Hosts entries | [hosts.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [hardening.yml](hardening.yml)

Sudo users, timezone, rollout batch size, shell timeout, fail2ban, limits, sysctl and Lynis settings.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `main_dir` | string | Dir; component `main` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_timezone` | string | Timezone | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `rollout_batch_size` | string | Rollout batch size | [nginx.yml](../../../../playbooks/nginx.yml), [baseline.yml](../../../../playbooks/baseline.yml), [observability.yml](../../../../playbooks/observability.yml), [zsh.yml](../../../../playbooks/zsh.yml), [docker.yml](../../../../playbooks/docker.yml) |
| `linux_baseline_hosts_allow_entries` | list | Setting `hosts_allow_entries`; inspect the source references for exact behavior | [hosts.allow.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.allow.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `ssh_listen_interface` | string | Setting `ssh_listen_interface`; inspect the source references for exact behavior | [ssh.yml](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/tasks/ssh.yml) |
| `privileged_access_sudo_users` | list | Sudo users | [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/meta/argument_specs.yml) |
| `linux_baseline_timeout_seconds` | number | Shell session timeout in seconds | [timeout.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/timeout.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban` | mapping | Setting `fail2ban`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban.bantime` | string | Setting `bantime`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.findtime` | string | Setting `findtime`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.maxretry` | number | Setting `maxretry`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban_ignoreip` | list | Setting `fail2ban_ignoreip`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_limit_nofile_hard` | number | System resource limit: `limit_nofile_hard` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_limit_nofile_soft` | number | System resource limit: `limit_nofile_soft` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_limit_nproc_hard` | number | System resource limit: `limit_nproc_hard` | [limits.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/limits.conf.j2) |
| `linux_baseline_limit_nproc_soft` | number | System resource limit: `limit_nproc_soft` | [limits.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/limits.conf.j2) |
| `linux_baseline_sysctl` | mapping | Sysctl | [tuning.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/tuning.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sysctl.net.ipv4.ip_forward` | number | Setting `net.ipv4.ip_forward`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.ipv4.conf.all.forwarding` | number | Setting `net.ipv4.conf.all.forwarding`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.ipv6.conf.all.forwarding` | number | Setting `net.ipv6.conf.all.forwarding`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.vm.max_map_count` | number | Setting `vm.max_map_count`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.fs.file-max` | number | Setting `fs.file-max`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.ipv4.tcp_tw_reuse` | number | Setting `net.ipv4.tcp_tw_reuse`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_established` | number | Setting `net.netfilter.nf_conntrack_tcp_timeout_established`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_close_wait` | number | Setting `net.netfilter.nf_conntrack_tcp_timeout_close_wait`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_syn_recv` | number | Setting `net.netfilter.nf_conntrack_tcp_timeout_syn_recv`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_manage_lynis` | boolean | Enable management of `lynis` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_lynis_git_version` | string | Setting `lynis_git_version`; inspect the source references for exact behavior | [lynis.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/lynis.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `lynis_version` | string | Setting `lynis_version`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `lynis_name` | string | Name; component `lynis` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `lynis_tarball_url` | string | Url; component `lynis_tarball` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `lynis_tarball_unpackdest` | string | Setting `lynis_tarball_unpackdest`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `lynis_tarball_unpackdest_dir` | string | Dir; component `lynis_tarball_unpackdest` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `lynis_tarball_dest` | string | Setting `lynis_tarball_dest`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |

### [iptables.yml](iptables.yml)

Firewall management switches, rule file, additional rules and SSH-related configuration.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_iptables` | mapping | Setting `iptables`; inspect the source references for exact behavior | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_iptables.network_adapter_access` | list | Setting `network_adapter_access`; inspect the source references for exact behavior | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.udp_port_access` | list | Setting `udp_port_access`; inspect the source references for exact behavior | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.trusted_ip` | list | Ip; component `trusted` | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.icmp_access` | list | Setting `icmp_access`; inspect the source references for exact behavior | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_manage_iptables` | boolean | Enable management of `iptables` | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config` | mapping | Sshd config | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config.Port` | number | Setting `Port`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml), [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_iptables_rules_file` | string | Setting `iptables_rules_file`; inspect the source references for exact behavior | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_iptables_extra_rules` | list | Setting `iptables_extra_rules`; inspect the source references for exact behavior | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [observability.yaml](observability.yaml)

General monlog path and Loki endpoint settings. The tables identify source references for each variable.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `monlog_client_dir` | string | Dir; component `monlog_client` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `LOKI_SCHEME` | string | Setting `LOKI_SCHEME`; inspect the source references for exact behavior | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |
| `LOKI_URL` | string | Setting `LOKI_URL`; inspect the source references for exact behavior | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |
| `LOKI_USER` | string | Setting `LOKI_USER`; inspect the source references for exact behavior | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |

### [packages.yaml](packages.yaml)

Baseline package list. A group-specific list can replace the general group list.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_packages` | list | Packages | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [platform.yml](platform.yml)

Environment switches for root bashrc, APT mirror and distribution release, insecure APT, package upgrades and GRUB installation device.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_manage_root_bashrc` | boolean | Enable management of `root_bashrc` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy` | boolean | Apt proxy | [apt-proxy.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/apt-proxy.yml) |
| `linux_baseline_manage_apt_mirror` | boolean | Enable management of `apt_mirror` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_mirror_domain_name` | string | Domain name; component `mirror` | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2), [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2), [99insecure-nexus.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/99insecure-nexus.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_debian_release` | string | Setting `debian_release`; inspect the source references for exact behavior | [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2) |
| `linux_baseline_ubuntu_release` | string | Setting `ubuntu_release`; inspect the source references for exact behavior | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2) |
| `ansible_distribution_ubuntu_release` | string | Setting `ansible_distribution_ubuntu_release`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_allow_insecure_apt_mirror` | boolean | Setting `allow_insecure_apt_mirror`; inspect the source references for exact behavior | [mirror.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/mirror.yml), [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2), [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_upgrade_packages` | boolean | Packages; component `upgrade` | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_grub_install_device` | string | Bootloader/kernel setting: `install_device` | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml) |

### [proxy.yaml](proxy.yaml)

Proxy environment and APT proxy address/port. Runner proxy, Docker service proxy and local runner proxy bypass are separate settings.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `proxy_env` | mapping | Setting `proxy_env`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `proxy_env.http_proxy` | string | Http proxy | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nima_local_ca/tasks/main.yml) |
| `proxy_env.https_proxy` | string | Https proxy | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nima_local_ca/tasks/main.yml) |
| `linux_baseline_manage_apt_proxy` | boolean | Apt proxy; component `manage` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_apt_proxy_address` | string | Setting `apt_proxy_address`; inspect the source references for exact behavior | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy_port1` | number | Setting `apt_proxy_port1`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `apt_proxy_port2` | number | Setting `apt_proxy_port2`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_apt_proxy_port` | string | Port; component `apt_proxy` | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [repo-server.yaml](repo-server.yaml)

Nexus/Traefik names, images, versions, domains and blobstore configuration. Defined data does not imply an installation role exists.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `REPO_DIRE_NAME` | string | Setting `REPO_DIRE_NAME`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `NEXUS_IMAGE` | string | Setting `NEXUS_IMAGE`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `NEXUS_VERSION` | string | Setting `NEXUS_VERSION`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `TRAEFIK_IMAGE` | string | Setting `TRAEFIK_IMAGE`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `TRAEFIK_VERSION` | string | Setting `TRAEFIK_VERSION`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `DOMAIN_NAME` | string | Setting `DOMAIN_NAME`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `TRAEFIK_SUB_DOMAIN` | string | Setting `TRAEFIK_SUB_DOMAIN`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `NEXUS_SUB_DOMAIN` | string | Setting `NEXUS_SUB_DOMAIN`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `HUB_SUB_DOMAIN` | string | Setting `HUB_SUB_DOMAIN`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `NEXUS_SERVICE_URL` | string | Setting `NEXUS_SERVICE_URL`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `DOCKER_REPO_BLOBSTORE` | string | Setting `DOCKER_REPO_BLOBSTORE`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |

### Secret inputs (local-only)

Secret inputs for the proxy, key service, Loki and Nginx. Documentation lists input names without reproducing secret values.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `secret_platform_http_proxy` | string | Http proxy; component `platform` | [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_file_service_username` | string | Username; component `file_service` | [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_file_service_password` | string | Password; component `file_service` | [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_loki_password` | string | Password; component `loki` | [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_nginx_auth_password` | string | Auth password; component `nginx` | [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md), [Secrets guide](../../../../docs/03-secrets.md) |


## فارسی

تنظیمات عمومی همهٔ میزبان‌های این محیط. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [auditd.yml](auditd.yml) | سیاست auditd شامل اندازه و تعداد log، واکنش کمبود فضا و خطای دیسک، پارامترهای GRUB و فعال‌سازی قواعد audit. |
| [backup.yaml](backup.yaml) | نام volumeها و مقصد backup سرویس‌های Traefik و Nexus؛ تعریف این متغیرها به‌تنهایی job پشتیبان‌گیری ایجاد نمی‌کند. |
| [dns.yml](dns.yml) | دامنه، DNS اصلی و fallback، DNSSEC و DNS-over-TLS، nameserverها و در صورت وجود ورودی‌های hosts. |
| [hardening.yml](hardening.yml) | کاربران sudo، timezone، اندازهٔ rollout، timeout شل، fail2ban، limits، sysctl و گزینه‌های Lynis. |
| [iptables.yml](iptables.yml) | فعال‌سازی مدیریت firewall، فایل قواعد، قواعد افزوده و پارامترهای مرتبط با SSH. |
| [observability.yaml](observability.yaml) | پارامترهای عمومی مسیر monlog و endpoint مربوط به Loki؛ مصرف واقعی هر کلید در جدول بررسی می‌شود. |
| [packages.yaml](packages.yaml) | فهرست بسته‌های baseline؛ تعریف در یک گروه اختصاصی ممکن است فهرست گروه عمومی را جایگزین کند. |
| [platform.yml](platform.yml) | گزینه‌های محیط برای bashrc، mirror و release توزیع، APT ناامن، ارتقای بسته‌ها و دستگاه نصب GRUB. |
| [proxy.yaml](proxy.yaml) | محیط proxy و آدرس/پورت proxy برای APT؛ proxy اجرا با proxy سرویس Docker و bypass پراکسی Runner محلی یکسان نیست. |
| [repo-server.yaml](repo-server.yaml) | نام‌ها، imageها، نسخه‌ها، دامنه‌ها و blobstore مربوط به Nexus/Traefik؛ وجود داده لزوماً به معنی role نصب این سرویس‌ها نیست. |
| ورودی‌های محرمانه | مقادیر محلی و خارج از Git برای proxy، سرویس کلید، Loki و Nginx؛ [راهنمای Secrets](../../../../docs/03-secrets.md) را ببینید. |

### Secret inputs (local-only)

مقادیر محرمانه از فایل‌های محلی خارج از Git یا Ansible Vault تأمین می‌شوند؛ جزئیات در [راهنمای Secrets](../../../../docs/03-secrets.md) آمده است.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `platform_http_proxy` | رشته | proxy برای HTTP | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |

### [auditd.yml](auditd.yml)

سیاست auditd شامل اندازه و تعداد log، واکنش کمبود فضا و خطای دیسک، پارامترهای GRUB و فعال‌سازی قواعد audit.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_auditd_apply_audit_rules` | رشته | گزینهٔ auditd با نام `apply_audit_rules`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_auditd_action_mail_acct` | رشته | گزینهٔ auditd با نام `action_mail_acct`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_admin_space_left_action` | رشته | گزینهٔ auditd با نام `admin_space_left_action`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_disk_error_action` | رشته | گزینهٔ auditd با نام `disk_error_action`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_disk_full_action` | رشته | گزینهٔ auditd با نام `disk_full_action`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_max_log_file` | عدد | گزینهٔ auditd با نام `max_log_file`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_max_log_file_action` | رشته | گزینهٔ auditd با نام `max_log_file_action`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_mode` | عدد | گزینهٔ auditd با نام `mode`؛ اعمال در taskهای auditd | [hardening.rules.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hardening.rules.j2) |
| `linux_baseline_auditd_num_logs` | عدد | گزینهٔ auditd با نام `num_logs`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_space_left` | عدد | گزینهٔ auditd با نام `space_left`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_auditd_space_left_action` | رشته | گزینهٔ auditd با نام `space_left_action`؛ اعمال در taskهای auditd | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_grub_audit_backlog_cmdline` | رشته | پارامتر bootloader و kernel: `audit_backlog_cmdline` | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |
| `linux_baseline_grub_audit_cmdline` | رشته | پارامتر bootloader و kernel: `audit_cmdline` | [auditd.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/auditd.yml) |

### [backup.yaml](backup.yaml)

نام volumeها و مقصد backup سرویس‌های Traefik و Nexus؛ تعریف این متغیرها به‌تنهایی job پشتیبان‌گیری ایجاد نمی‌کند.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `docker_root_directory` | رشته | دایرکتوری؛ بخش `docker_root` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `traefik_backup_volume_name` | رشته | نام؛ بخش `traefik_backup_volume` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `traefik_destination_backup_dir` | رشته | دایرکتوری؛ بخش `traefik_destination_backup` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `nexus_backup_volume_name` | رشته | نام؛ بخش `nexus_backup_volume` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `nexus_destination_backup_dir` | رشته | دایرکتوری؛ بخش `nexus_destination_backup` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |

### [dns.yml](dns.yml)

دامنه، DNS اصلی و fallback، DNSSEC و DNS-over-TLS، nameserverها و در صورت وجود ورودی‌های hosts.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_domain_name` | رشته | نام دامنه | [hosts.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolv.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolv.conf.j2) |
| `linux_baseline_dns` | رشته | پارامتر `dns`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_fallback_dns` | رشته | پارامتر `fallback_dns`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_dnssec` | رشته | پارامتر `dnssec`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_dns_over_tls` | رشته | پارامتر `dns_over_tls`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolved.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolved.conf.j2) |
| `linux_baseline_nameservers` | فهرست | فهرست nameserverها | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml)، [resolv.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/resolv.conf.j2) |
| `linux_baseline_hosts_entries` | فهرست | ورودی‌های فایل hosts | [hosts.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [hardening.yml](hardening.yml)

کاربران sudo، timezone، اندازهٔ rollout، timeout شل، fail2ban، limits، sysctl و گزینه‌های Lynis.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `main_dir` | رشته | دایرکتوری؛ بخش `main` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_timezone` | رشته | منطقهٔ زمانی | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `rollout_batch_size` | رشته | تعداد یا درصد میزبان‌های هر مرحلهٔ rollout | [nginx.yml](../../../../playbooks/nginx.yml)، [baseline.yml](../../../../playbooks/baseline.yml)، [observability.yml](../../../../playbooks/observability.yml)، [zsh.yml](../../../../playbooks/zsh.yml)، [docker.yml](../../../../playbooks/docker.yml) |
| `linux_baseline_hosts_allow_entries` | فهرست | پارامتر `hosts_allow_entries`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [hosts.allow.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/hosts.allow.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `ssh_listen_interface` | رشته | پارامتر `ssh_listen_interface`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [ssh.yml](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/tasks/ssh.yml) |
| `privileged_access_sudo_users` | فهرست | کاربران دارای دسترسی sudo | [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/meta/argument_specs.yml) |
| `linux_baseline_timeout_seconds` | عدد | مهلت نشست شل بر حسب ثانیه | [timeout.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/timeout.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban` | نگاشت | پارامتر `fail2ban`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban.bantime` | رشته | پارامتر `bantime`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.findtime` | رشته | پارامتر `findtime`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.maxretry` | عدد | پارامتر `maxretry`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban_ignoreip` | فهرست | پارامتر `fail2ban_ignoreip`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_limit_nofile_hard` | عدد | محدودیت منابع سیستم: `limit_nofile_hard` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_limit_nofile_soft` | عدد | محدودیت منابع سیستم: `limit_nofile_soft` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_limit_nproc_hard` | عدد | محدودیت منابع سیستم: `limit_nproc_hard` | [limits.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/limits.conf.j2) |
| `linux_baseline_limit_nproc_soft` | عدد | محدودیت منابع سیستم: `limit_nproc_soft` | [limits.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/limits.conf.j2) |
| `linux_baseline_sysctl` | نگاشت | نگاشت پارامترهای kernel | [tuning.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/tuning.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sysctl.net.ipv4.ip_forward` | عدد | پارامتر `net.ipv4.ip_forward`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.ipv4.conf.all.forwarding` | عدد | پارامتر `net.ipv4.conf.all.forwarding`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.ipv6.conf.all.forwarding` | عدد | پارامتر `net.ipv6.conf.all.forwarding`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.vm.max_map_count` | عدد | پارامتر `vm.max_map_count`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.fs.file-max` | عدد | پارامتر `fs.file-max`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.ipv4.tcp_tw_reuse` | عدد | پارامتر `net.ipv4.tcp_tw_reuse`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_established` | عدد | پارامتر `net.netfilter.nf_conntrack_tcp_timeout_established`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_close_wait` | عدد | پارامتر `net.netfilter.nf_conntrack_tcp_timeout_close_wait`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_sysctl.net.netfilter.nf_conntrack_tcp_timeout_syn_recv` | عدد | پارامتر `net.netfilter.nf_conntrack_tcp_timeout_syn_recv`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_manage_lynis` | بولی | کلید کنترل اجرای بخش `lynis` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_lynis_git_version` | رشته | پارامتر `lynis_git_version`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [lynis.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/lynis.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `lynis_version` | رشته | پارامتر `lynis_version`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `lynis_name` | رشته | نام؛ بخش `lynis` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `lynis_tarball_url` | رشته | نشانی سرویس؛ بخش `lynis_tarball` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `lynis_tarball_unpackdest` | رشته | پارامتر `lynis_tarball_unpackdest`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `lynis_tarball_unpackdest_dir` | رشته | دایرکتوری؛ بخش `lynis_tarball_unpackdest` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `lynis_tarball_dest` | رشته | پارامتر `lynis_tarball_dest`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |

### [iptables.yml](iptables.yml)

فعال‌سازی مدیریت firewall، فایل قواعد، قواعد افزوده و پارامترهای مرتبط با SSH.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_iptables` | نگاشت | پارامتر `iptables`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_iptables.network_adapter_access` | فهرست | پارامتر `network_adapter_access`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.udp_port_access` | فهرست | پارامتر `udp_port_access`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.trusted_ip` | فهرست | آدرس IP؛ بخش `trusted` | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_iptables.icmp_access` | فهرست | پارامتر `icmp_access`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2) |
| `linux_baseline_manage_iptables` | بولی | کلید کنترل اجرای بخش `iptables` | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config` | نگاشت | نگاشت گزینه‌های sshd | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config.Port` | عدد | پارامتر `Port`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml)، [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_iptables_rules_file` | رشته | پارامتر `iptables_rules_file`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [hardening.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/hardening.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_iptables_extra_rules` | فهرست | پارامتر `iptables_extra_rules`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [observability.yaml](observability.yaml)

پارامترهای عمومی مسیر monlog و endpoint مربوط به Loki؛ مصرف واقعی هر کلید در جدول بررسی می‌شود.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `monlog_client_dir` | رشته | دایرکتوری؛ بخش `monlog_client` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `LOKI_SCHEME` | رشته | پارامتر `LOKI_SCHEME`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |
| `LOKI_URL` | رشته | پارامتر `LOKI_URL`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |
| `LOKI_USER` | رشته | پارامتر `LOKI_USER`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [promtail.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/files/promtail/promtail.yml) |

### [packages.yaml](packages.yaml)

فهرست بسته‌های baseline؛ تعریف در یک گروه اختصاصی ممکن است فهرست گروه عمومی را جایگزین کند.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_packages` | فهرست | بسته‌های نصب | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [platform.yml](platform.yml)

گزینه‌های محیط برای bashrc، mirror و release توزیع، APT ناامن، ارتقای بسته‌ها و دستگاه نصب GRUB.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_manage_root_bashrc` | بولی | کلید کنترل اجرای بخش `root_bashrc` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy` | بولی | شرط اجرای پیکربندی proxy برای APT | [apt-proxy.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/apt-proxy.yml) |
| `linux_baseline_manage_apt_mirror` | بولی | کلید کنترل اجرای بخش `apt_mirror` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_mirror_domain_name` | رشته | نام دامنه؛ بخش `mirror` | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2)، [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2)، [99insecure-nexus.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/99insecure-nexus.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_debian_release` | رشته | پارامتر `debian_release`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2) |
| `linux_baseline_ubuntu_release` | رشته | پارامتر `ubuntu_release`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2) |
| `ansible_distribution_ubuntu_release` | رشته | پارامتر `ansible_distribution_ubuntu_release`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_allow_insecure_apt_mirror` | بولی | پارامتر `allow_insecure_apt_mirror`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [mirror.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/mirror.yml)، [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2)، [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_upgrade_packages` | بولی | بسته‌های نصب؛ بخش `upgrade` | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_grub_install_device` | رشته | پارامتر bootloader و kernel: `install_device` | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml) |

### [proxy.yaml](proxy.yaml)

محیط proxy و آدرس/پورت proxy برای APT؛ proxy اجرا با proxy سرویس Docker و bypass پراکسی Runner محلی یکسان نیست.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `proxy_env` | نگاشت | پارامتر `proxy_env`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `proxy_env.http_proxy` | رشته | proxy برای HTTP | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nima_local_ca/tasks/main.yml) |
| `proxy_env.https_proxy` | رشته | proxy برای HTTPS | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nima_local_ca/tasks/main.yml) |
| `linux_baseline_manage_apt_proxy` | بولی | شرط اجرای پیکربندی proxy برای APT؛ بخش `manage` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_apt_proxy_address` | رشته | پارامتر `apt_proxy_address`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy_port1` | عدد | پارامتر `apt_proxy_port1`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `apt_proxy_port2` | عدد | پارامتر `apt_proxy_port2`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_apt_proxy_port` | رشته | پورت؛ بخش `apt_proxy` | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |

### [repo-server.yaml](repo-server.yaml)

نام‌ها، imageها، نسخه‌ها، دامنه‌ها و blobstore مربوط به Nexus/Traefik؛ وجود داده لزوماً به معنی role نصب این سرویس‌ها نیست.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `REPO_DIRE_NAME` | رشته | پارامتر `REPO_DIRE_NAME`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `NEXUS_IMAGE` | رشته | پارامتر `NEXUS_IMAGE`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `NEXUS_VERSION` | رشته | پارامتر `NEXUS_VERSION`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `TRAEFIK_IMAGE` | رشته | پارامتر `TRAEFIK_IMAGE`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `TRAEFIK_VERSION` | رشته | پارامتر `TRAEFIK_VERSION`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `DOMAIN_NAME` | رشته | پارامتر `DOMAIN_NAME`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `TRAEFIK_SUB_DOMAIN` | رشته | پارامتر `TRAEFIK_SUB_DOMAIN`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `NEXUS_SUB_DOMAIN` | رشته | پارامتر `NEXUS_SUB_DOMAIN`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `HUB_SUB_DOMAIN` | رشته | پارامتر `HUB_SUB_DOMAIN`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `NEXUS_SERVICE_URL` | رشته | پارامتر `NEXUS_SERVICE_URL`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `DOCKER_REPO_BLOBSTORE` | رشته | پارامتر `DOCKER_REPO_BLOBSTORE`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |

### Secret inputs (local-only)

ورودی‌های secret برای proxy، سرویس کلید، Loki و Nginx؛ فقط نام ورودی‌ها مستند می‌شود.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `secret_platform_http_proxy` | رشته | proxy برای HTTP؛ بخش `platform` | [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_file_service_username` | رشته | نام کاربری؛ بخش `file_service` | [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_file_service_password` | رشته | گذرواژه؛ بخش `file_service` | [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_loki_password` | رشته | گذرواژه؛ بخش `loki` | [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md) |
| `secret_nginx_auth_password` | رشته | گذرواژهٔ احراز هویت؛ بخش `nginx` | [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md)، [Secrets guide](../../../../docs/03-secrets.md) |

