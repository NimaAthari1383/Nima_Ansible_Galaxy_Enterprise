# inventories/production/group_vars/managed_linux

[English](#english) · [فارسی](#فارسی)

## English

Settings for members of group `managed_linux`. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [network.yml](network.yml) | Required interfaces, interface configuration and reboot-on-change policy. |

### [network.yml](network.yml)

Required interfaces, interface configuration and reboot-on-change policy.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `linux_network_required_interfaces` | list | Required interface names | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |
| `linux_network_interfaces` | list | Interface configuration structures | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/tasks/main.yml), [interfaces.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_network/templates/interfaces.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |
| `linux_network_reboot_on_change` | boolean | Reboot on change | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/handlers/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |


## فارسی

تنظیمات اعضای گروه `managed_linux`. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [network.yml](network.yml) | interfaceهای مورد انتظار، ساختار interfaceها و گزینهٔ reboot پس از تغییر شبکه. |

### [network.yml](network.yml)

interfaceهای مورد انتظار، ساختار interfaceها و گزینهٔ reboot پس از تغییر شبکه.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `linux_network_required_interfaces` | فهرست | نام interfaceهای الزامی | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |
| `linux_network_interfaces` | فهرست | ساختار تنظیمات interfaceها | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/tasks/main.yml)، [interfaces.j2](../../../../collections/ansible_collections/nima/platform/roles/linux_network/templates/interfaces.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |
| `linux_network_reboot_on_change` | بولی | راه‌اندازی مجدد پس از تغییر | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/handlers/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/linux_network/meta/argument_specs.yml) |

