# inventories/production/group_vars/nginx_servers

[English](#english) · [فارسی](#فارسی)

## English

Settings for members of group `nginx_servers`. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [main.yml](main.yml) | YAML source; see the details below or the linked file |

### [main.yml](main.yml)

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `nginx_setup_server_name` | string | Virtual host name | [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_root` | string | Web document root | [create_files.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/create_files.yml), [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/configure.yml), [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_listen_port` | number | Listen port | [firewall.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/firewall.yml), [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_enable_basic_auth` | boolean | Enable basic auth | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml), [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_htpasswd_path` | string | Htpasswd path | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml), [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_auth_user` | string | Auth user | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_auth_password` | string | Auth password | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_sample_files` | list | Sample files | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml), [create_files.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/create_files.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_manage_firewall` | boolean | Manage firewall | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_firewall_source_cidr` | string | Firewall source cidr | [firewall.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/firewall.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |


## فارسی

تنظیمات اعضای گروه `nginx_servers`. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [main.yml](main.yml) | فایل YAML؛ جزئیات ساختار در ادامه یا داخل فایل |

### [main.yml](main.yml)

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `nginx_setup_server_name` | رشته | نام virtual host | [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_root` | رشته | ریشهٔ محتوای وب | [create_files.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/create_files.yml)، [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/configure.yml)، [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_listen_port` | عدد | پورت شنود وب | [firewall.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/firewall.yml)، [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_enable_basic_auth` | بولی | فعال‌سازی احراز هویت HTTP Basic | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml)، [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_htpasswd_path` | رشته | مسیر فایل htpasswd | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml)، [nginx.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/templates/nginx.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_auth_user` | رشته | کاربر احراز هویت | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_auth_password` | رشته | گذرواژهٔ احراز هویت | [auth.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/auth.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_sample_files` | فهرست | فایل‌های نمونهٔ وب | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml)، [create_files.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/create_files.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_manage_firewall` | بولی | کنترل تغییر firewall | [main.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/main.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |
| `nginx_setup_firewall_source_cidr` | رشته | محدودهٔ IP مجاز در firewall | [firewall.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/tasks/firewall.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/nginx_setup/meta/argument_specs.yml) |

