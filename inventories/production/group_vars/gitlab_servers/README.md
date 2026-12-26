# inventories/production/group_vars/gitlab_servers

[English](#english) · [فارسی](#فارسی)

## English

Settings for members of group `gitlab_servers`. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [main.yml](main.yml) | Non-secret GitLab domain, network, SSH and optional service settings. |
| [preparing.yaml](preparing.yaml) | Overrides packages, mirrors, proxies, security and audit policy for gitlab_servers. Review these host changes before applying them. |

### [preparing.yaml](preparing.yaml)

Overrides packages, mirrors, proxies, security and audit policy for gitlab_servers. Review these host changes before applying them.

GitLab stack settings are defined in `main.yml`. The root password, SMTP password, and object-storage credentials belong in an encrypted Ansible Vault file and are supplied at playbook runtime. See [GitLab setup](../../../../docs/gitlab-setup-fa.md) for host membership, prerequisites, commands and backup guidance.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_baseline_packages` | list | Packages | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_manage_apt_mirror` | boolean | Enable management of `apt_mirror` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_mirror_domain_name` | string | Domain name; component `mirror` | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2), [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2), [99insecure-nexus.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/99insecure-nexus.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_manage_apt_proxy` | boolean | Apt proxy; component `manage` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_apt_proxy_address` | string | Setting `apt_proxy_address`; inspect the source references for exact behavior | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy_port1` | number | Setting `apt_proxy_port1`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `apt_proxy_port2` | number | Setting `apt_proxy_port2`; inspect the source references for exact behavior | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `linux_baseline_apt_proxy_port` | string | Port; component `apt_proxy` | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config` | mapping | Sshd config | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config.Port` | string | Setting `Port`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2), [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml), [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.ListenAddress` | string | Setting `ListenAddress`; inspect the source references for exact behavior | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.PermitRootLogin` | string | Setting `PermitRootLogin`; inspect the source references for exact behavior | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.PasswordAuthentication` | string | Setting `PasswordAuthentication`; inspect the source references for exact behavior | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.AllowUsers` | string | Setting `AllowUsers`; inspect the source references for exact behavior | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.AllowGroups` | string | Setting `AllowGroups`; inspect the source references for exact behavior | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_fail2ban` | mapping | Setting `fail2ban`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban.bantime` | string | Setting `bantime`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.findtime` | string | Setting `findtime`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.maxretry` | number | Setting `maxretry`; inspect the source references for exact behavior | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_timeout_seconds` | number | Shell session timeout in seconds | [timeout.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/timeout.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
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


## فارسی

تنظیمات اعضای گروه `gitlab_servers`. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [main.yml](main.yml) | دامنه، شبکه، SSH و گزینه‌های غیرمحرمانهٔ GitLab. |
| [preparing.yaml](preparing.yaml) | بازنویسی بسته‌ها، mirror، proxy و سیاست‌های امنیتی و audit؛ پیش از اجرا تغییرات میزبان را بازبینی کنید. |

### [preparing.yaml](preparing.yaml)

بازنویسی بسته‌ها، mirror، proxy و سیاست‌های امنیتی و audit برای اعضای gitlab_servers؛ پیش از اجرا تغییرات میزبان را بازبینی کنید.

تنظیمات stack در `main.yml` است. رمز root و credentialهای SMTP/Object Storage را در فایل رمزگذاری‌شدهٔ Ansible Vault نگه دارید و هنگام اجرای playbook ارائه کنید. راهنمای [راه‌اندازی GitLab](../../../../docs/gitlab-setup-fa.md) پیش‌نیازها و فرمان‌های کامل را توضیح می‌دهد.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_baseline_packages` | فهرست | بسته‌های نصب | [packages.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/packages.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_manage_apt_mirror` | بولی | کلید کنترل اجرای بخش `apt_mirror` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_mirror_domain_name` | رشته | نام دامنه؛ بخش `mirror` | [apt-repo-ubuntu.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo-ubuntu.list.j2)، [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [apt-repo.list.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-repo.list.j2)، [99insecure-nexus.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/99insecure-nexus.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_manage_apt_proxy` | بولی | شرط اجرای پیکربندی proxy برای APT؛ بخش `manage` | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_apt_proxy_address` | رشته | پارامتر `apt_proxy_address`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `apt_proxy_port1` | عدد | پارامتر `apt_proxy_port1`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `apt_proxy_port2` | عدد | پارامتر `apt_proxy_port2`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `linux_baseline_apt_proxy_port` | رشته | پورت؛ بخش `apt_proxy` | [apt-proxy.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/apt-proxy.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config` | نگاشت | نگاشت گزینه‌های sshd | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_sshd_config.Port` | رشته | پارامتر `Port`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [iptables.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/iptables.j2)، [main.yaml](../../../../collections/ansible_collections/nima/platform/roles/privileged_access/tasks/main.yaml)، [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.ListenAddress` | رشته | پارامتر `ListenAddress`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.PermitRootLogin` | رشته | پارامتر `PermitRootLogin`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.PasswordAuthentication` | رشته | پارامتر `PasswordAuthentication`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.AllowUsers` | رشته | پارامتر `AllowUsers`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_sshd_config.AllowGroups` | رشته | پارامتر `AllowGroups`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [sshd_config.j2](../../../../collections/ansible_collections/nima/platform/roles/ssh_bootstrap/templates/sshd_config.j2) |
| `linux_baseline_fail2ban` | نگاشت | پارامتر `fail2ban`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
| `linux_baseline_fail2ban.bantime` | رشته | پارامتر `bantime`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.findtime` | رشته | پارامتر `findtime`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_fail2ban.maxretry` | عدد | پارامتر `maxretry`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [fail2ban.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/fail2ban.j2) |
| `linux_baseline_timeout_seconds` | عدد | مهلت نشست شل بر حسب ثانیه | [timeout.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/templates/timeout.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_baseline/meta/argument_specs.yml) |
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

