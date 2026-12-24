# inventories/lab

[English](#english) · [فارسی](#فارسی)

## English

Environment lab. hosts.yml defines group membership and connection settings. Adjacent group_vars are loaded for this inventory. Other environments do not automatically inherit lab configuration.

[Repository guide](../../README.md) · [Parent directory](../README.md)

## Subdirectories

- [group_vars](group_vars/README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [hosts.yml](hosts.yml) | YAML source; see the details below or the linked file |

### [hosts.yml](hosts.yml)

### Inventory topology

Counts are direct host declarations, not unique or recursively inherited host totals. Repeated host names represent shared membership. Only children edges in the YAML inventory hierarchy are listed. Connection variables on individual hosts override group defaults.

| Group | Direct hosts | Child groups | Group variable names |
| --- | --- | --- | --- |
| `all` | 0 | managed_linux, tmp_servers, test_servers, tools_servers, gitlab_servers, web_servers, database_servers, database_proxy_servers, loadbalancer_servers, docker_servers, monitoring_servers, observability_clients, it_servers, lab | ansible_port, ansible_user |
| `managed_linux` | 37 | — | — |
| `tmp_servers` | 1 | — | — |
| `test_servers` | 2 | — | — |
| `tools_servers` | 12 | — | — |
| `gitlab_servers` | 2 | — | — |
| `web_servers` | 0 | all_web_servers, nginx_servers, wordpress_servers | — |
| `all_web_servers` | 8 | — | — |
| `nginx_servers` | 2 | — | — |
| `wordpress_servers` | 3 | — | — |
| `database_servers` | 0 | all_database_servers | — |
| `all_database_servers` | 3 | — | — |
| `database_proxy_servers` | 2 | — | — |
| `loadbalancer_servers` | 2 | — | — |
| `docker_servers` | 35 | — | — |
| `monitoring_servers` | 0 | elk_servers, monlog_servers | — |
| `elk_servers` | 2 | — | — |
| `monlog_servers` | 2 | — | — |
| `observability_clients` | 0 | promtail_clients, elastic_clients | — |
| `promtail_clients` | 7 | — | — |
| `elastic_clients` | 0 | — | — |
| `it_servers` | 0 | — | — |
| `lab` | 0 | managed_linux | — |

```bash
ansible-inventory -i inventories/lab/hosts.yml --graph
```

## فارسی

محیط lab. hosts.yml مرجع عضویت گروه‌ها و پارامترهای اتصال است. متغیرهای group_vars کنار همین inventory بارگذاری می‌شوند. این محیط تنظیمات lab را خودکار به ارث نمی‌برد.

[راهنمای اصلی](../../README.md) · [پوشهٔ بالاتر](../README.md)

## زیرپوشه‌ها

- [group_vars](group_vars/README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [hosts.yml](hosts.yml) | فایل YAML؛ جزئیات ساختار در ادامه یا داخل فایل |

### [hosts.yml](hosts.yml)

### ساختار inventory

تعدادها اعلان مستقیم میزبان هستند و مجموع یکتای بازگشتی نیستند. تکرار نام میزبان عضویت مشترک است. فقط یال‌های children در ساختار YAML فهرست شده‌اند. متغیر اتصال اختصاصی میزبان بر مقدار گروه اولویت دارد.

| گروه | میزبان مستقیم | زیرگروه‌ها | نام متغیرهای گروه |
| --- | --- | --- | --- |
| `all` | 0 | managed_linux, tmp_servers, test_servers, tools_servers, gitlab_servers, web_servers, database_servers, database_proxy_servers, loadbalancer_servers, docker_servers, monitoring_servers, observability_clients, it_servers, lab | ansible_port, ansible_user |
| `managed_linux` | 37 | — | — |
| `tmp_servers` | 1 | — | — |
| `test_servers` | 2 | — | — |
| `tools_servers` | 12 | — | — |
| `gitlab_servers` | 2 | — | — |
| `web_servers` | 0 | all_web_servers, nginx_servers, wordpress_servers | — |
| `all_web_servers` | 8 | — | — |
| `nginx_servers` | 2 | — | — |
| `wordpress_servers` | 3 | — | — |
| `database_servers` | 0 | all_database_servers | — |
| `all_database_servers` | 3 | — | — |
| `database_proxy_servers` | 2 | — | — |
| `loadbalancer_servers` | 2 | — | — |
| `docker_servers` | 35 | — | — |
| `monitoring_servers` | 0 | elk_servers, monlog_servers | — |
| `elk_servers` | 2 | — | — |
| `monlog_servers` | 2 | — | — |
| `observability_clients` | 0 | promtail_clients, elastic_clients | — |
| `promtail_clients` | 7 | — | — |
| `elastic_clients` | 0 | — | — |
| `it_servers` | 0 | — | — |
| `lab` | 0 | managed_linux | — |

```bash
ansible-inventory -i inventories/lab/hosts.yml --graph
```
