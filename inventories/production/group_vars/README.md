# inventories/production/group_vars

[English](#english) · [فارسی](#فارسی)

## English

Group variables for this inventory. The all group applies to all hosts; group-named files and directories apply to members of that group. Files in a directory load in name order. Inspect ansible-inventory output to verify scalar, list and dictionary overrides.

[Repository guide](../../../README.md) · [Parent directory](../README.md)

## Subdirectories

- [all](all/README.md)
- [docker_servers](docker_servers/README.md)
- [gitlab_servers](gitlab_servers/README.md)
- [managed_linux](managed_linux/README.md)
- [nginx_servers](nginx_servers/README.md)
- [observability_clients](observability_clients/README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [elastic_clients.yml](elastic_clients.yml) | Selects the agent method for this group. The current role does not implement elk mode. |
| [promtail_clients.yml](promtail_clients.yml) | Selects prom mode for members of this group. |

### [elastic_clients.yml](elastic_clients.yml)

Selects the agent method for this group. The current role does not implement elk mode.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `observability_agent_method` | string | Method | [main.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/main.yml), [argument_specs.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |

### [promtail_clients.yml](promtail_clients.yml)

Selects prom mode for members of this group.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `observability_agent_method` | string | Method | [main.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/main.yml), [argument_specs.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |


## فارسی

متغیرهای گروه‌های inventory همین محیط. all بر همهٔ میزبان‌ها اعمال می‌شود؛ پوشه یا فایل هم‌نام هر گروه فقط برای اعضای آن است. فایل‌های یک پوشه به ترتیب نام بارگذاری می‌شوند؛ بازنویسی scalar و list و dict را با خروجی ansible-inventory بررسی کنید.

[راهنمای اصلی](../../../README.md) · [پوشهٔ بالاتر](../README.md)

## زیرپوشه‌ها

- [all](all/README.md)
- [docker_servers](docker_servers/README.md)
- [gitlab_servers](gitlab_servers/README.md)
- [managed_linux](managed_linux/README.md)
- [nginx_servers](nginx_servers/README.md)
- [observability_clients](observability_clients/README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [elastic_clients.yml](elastic_clients.yml) | انتخاب روش agent برای این گروه؛ حالت elk در role فعلی پشتیبانی نمی‌شود. |
| [promtail_clients.yml](promtail_clients.yml) | انتخاب روش prom برای اعضای این گروه. |

### [elastic_clients.yml](elastic_clients.yml)

انتخاب روش agent برای این گروه؛ حالت elk در role فعلی پشتیبانی نمی‌شود.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `observability_agent_method` | رشته | روش agent؛ prom یا elk | [main.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/main.yml)، [argument_specs.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |

### [promtail_clients.yml](promtail_clients.yml)

انتخاب روش prom برای اعضای این گروه.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `observability_agent_method` | رشته | روش agent؛ prom یا elk | [main.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/main.yml)، [argument_specs.yml](../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |

