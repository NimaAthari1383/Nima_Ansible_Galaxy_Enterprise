# inventories/production

[English](#english) · [فارسی](#فارسی)

## English

Environment production. hosts.yml defines group membership and connection settings. Adjacent group_vars are loaded for this inventory. Other environments do not automatically inherit lab configuration.

[Repository guide](../../README.md) · [Parent directory](../README.md)

## Subdirectories

- [group_vars](group_vars/README.md)
- [host_vars](host_vars/README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [hosts.yml](hosts.yml) | YAML source; see the details below or the linked file |

### [hosts.yml](hosts.yml)

### Inventory topology

Counts are direct host declarations, not unique or recursively inherited host totals. Repeated host names represent shared membership. Only children edges in the YAML inventory hierarchy are listed. Connection variables on individual hosts override group defaults.

| Group | Direct hosts | Child groups | Group variable names |
| --- | --- | --- | --- |
| `all` | 0 | managed_linux, tools_servers, docker_servers, observability_clients, monitoring_servers | ansible_port, ansible_user |
| `managed_linux` | 1 | — | — |
| `tools_servers` | 1 | — | — |
| `docker_servers` | 1 | — | — |
| `observability_clients` | 0 | promtail_clients, elastic_clients | — |
| `monitoring_servers` | 1 | — | monitoring_stack_dir, loki_stack_dir |
| `promtail_clients` | 1 | — | — |
| `elastic_clients` | 0 | — | — |

```bash
ansible-inventory -i inventories/production/hosts.yml --graph
```

## فارسی

محیط production. hosts.yml مرجع عضویت گروه‌ها و پارامترهای اتصال است. متغیرهای group_vars کنار همین inventory بارگذاری می‌شوند. این محیط تنظیمات lab را خودکار به ارث نمی‌برد.

[راهنمای اصلی](../../README.md) · [پوشهٔ بالاتر](../README.md)

## زیرپوشه‌ها

- [group_vars](group_vars/README.md)
- [host_vars](host_vars/README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [hosts.yml](hosts.yml) | فایل YAML؛ جزئیات ساختار در ادامه یا داخل فایل |

### [hosts.yml](hosts.yml)

### ساختار inventory

تعدادها اعلان مستقیم میزبان هستند و مجموع یکتای بازگشتی نیستند. تکرار نام میزبان عضویت مشترک است. فقط یال‌های children در ساختار YAML فهرست شده‌اند. متغیر اتصال اختصاصی میزبان بر مقدار گروه اولویت دارد.

| گروه | میزبان مستقیم | زیرگروه‌ها | نام متغیرهای گروه |
| --- | --- | --- | --- |
| `all` | 0 | managed_linux, tools_servers, docker_servers, observability_clients, monitoring_servers | ansible_port, ansible_user |
| `managed_linux` | 1 | — | — |
| `tools_servers` | 1 | — | — |
| `docker_servers` | 1 | — | — |
| `observability_clients` | 0 | promtail_clients, elastic_clients | — |
| `monitoring_servers` | 1 | — | monitoring_stack_dir, loki_stack_dir |
| `promtail_clients` | 1 | — | — |
| `elastic_clients` | 0 | — | — |

```bash
ansible-inventory -i inventories/production/hosts.yml --graph
```
