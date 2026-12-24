# inventories/production/group_vars/observability_clients

[English](#english) · [فارسی](#فارسی)

## English

Settings for members of group `observability_clients`. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [main.yml](main.yml) | YAML source; see the details below or the linked file |

### [main.yml](main.yml)

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `observability_agent_base_dir` | string | Base dir | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_domain` | string | Domain | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_scheme` | string | Scheme; component `loki` | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_url` | string | Url; component `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml), [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_user` | string | User; component `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml), [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_password` | string | Password; component `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml), [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_host` | string | Host; component `loki` | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_ip` | string | Ip; component `loki` | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_registry` | string | Setting `registry`; inspect the source references for exact behavior | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_hub_registry` | string | Setting `hub_registry`; inspect the source references for exact behavior | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |


## فارسی

تنظیمات اعضای گروه `observability_clients`. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [main.yml](main.yml) | فایل YAML؛ جزئیات ساختار در ادامه یا داخل فایل |

### [main.yml](main.yml)

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `observability_agent_base_dir` | رشته | مسیر پایه | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_domain` | رشته | دامنه | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_scheme` | رشته | پروتکل؛ بخش `loki` | [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_url` | رشته | نشانی سرویس؛ بخش `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml)، [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_user` | رشته | کاربر؛ بخش `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml)، [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_password` | رشته | گذرواژه؛ بخش `loki` | [monlog-client.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/tasks/monlog-client.yml)، [monlog.env.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog.env.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_host` | رشته | میزبان؛ بخش `loki` | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_loki_ip` | رشته | آدرس IP؛ بخش `loki` | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_registry` | رشته | پارامتر `registry`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |
| `observability_agent_hub_registry` | رشته | پارامتر `hub_registry`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [monlog-compose.yml.j2](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/templates/monlog-compose.yml.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/observability_agent/meta/argument_specs.yml) |

