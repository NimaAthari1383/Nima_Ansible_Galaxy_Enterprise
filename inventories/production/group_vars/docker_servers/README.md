# inventories/production/group_vars/docker_servers

[English](#english) · [فارسی](#فارسی)

## English

Settings for members of group `docker_servers`. These files are not playbooks. Role defaults have lower precedence than inventory; extra-vars have higher precedence. Secret values are omitted from documentation.

[Repository guide](../../../../README.md) · [Parent directory](../README.md)

## Files

| File | Purpose or format |
| --- | --- |
| [dependencies.yml](dependencies.yml) | Prerequisite and Docker package lists consumed by installation tasks. |
| [docker.yml](docker.yml) | Docker user, HTTP/HTTPS proxies and bypass list, log rotation, registry mirror, repository distribution/component/architecture, public/private repositories and validation policy. |

### [dependencies.yml](dependencies.yml)

Prerequisite and Docker package lists consumed by installation tasks.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `docker_engine_dependencies` | list | Dependencies | [dependencies.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/dependencies.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_packages` | list | Packages | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |

### [docker.yml](docker.yml)

Docker user, HTTP/HTTPS proxies and bypass list, log rotation, registry mirror, repository distribution/component/architecture, public/private repositories and validation policy.

| Variable | Type | Description | Source references |
| --- | --- | --- | --- |
| `docker_engine_user` | string | User | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_http_proxy` | string | Http proxy | [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/configure.yml), [proxy.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/proxy.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_https_proxy` | string | Https proxy | [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/configure.yml), [proxy.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/proxy.conf.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_no_proxy` | string | No proxy | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_log_max_file` | string | Setting `log_max_file`; inspect the source references for exact behavior | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_log_max_size` | string | Setting `log_max_size`; inspect the source references for exact behavior | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_registry_mirror` | string | Registry mirror | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_distribution` | string | Package repository setting: `repo_distribution` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_component` | string | Package repository setting: `repo_component` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_architecture` | string | Package repository setting: `repo_architecture` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_private_repo_base_url` | boolean | Url; component `private_repo_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml) |
| `docker_engine_repo_private_base_url` | string | Url; component `repo_private_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2) |
| `docker_engine_public_repo_base_url` | boolean | Url; component `public_repo_base` | No direct source reference found in the current tasks/templates; defining a variable alone performs no operation |
| `docker_engine_repo_public_base_url` | string | Url; component `repo_public_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml) |
| `docker_engine_repo_allow_insecure` | boolean | Repo allow insecure | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_validate_certs` | boolean | Validate certs | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_package_state` | string | Package state | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml), [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |


## فارسی

تنظیمات اعضای گروه `docker_servers`. این فایل‌ها playbook نیستند. role defaults اولویت پایین‌تری از inventory و extra-vars اولویت بالاتری دارند. مقدار محرمانه در README تکرار نشده است.

[راهنمای اصلی](../../../../README.md) · [پوشهٔ بالاتر](../README.md)

## فایل‌ها

| فایل | کاربرد یا قالب |
| --- | --- |
| [dependencies.yml](dependencies.yml) | فهرست بسته‌های پیش‌نیاز و بسته‌های Docker که taskهای نصب استفاده می‌کنند. |
| [docker.yml](docker.yml) | کاربر Docker، proxy و no_proxy، log rotation، registry mirror، معماری/توزیع/جزء مخزن، مخزن عمومی/خصوصی و سیاست اعتبارسنجی. |

### [dependencies.yml](dependencies.yml)

فهرست بسته‌های پیش‌نیاز و بسته‌های Docker که taskهای نصب استفاده می‌کنند.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `docker_engine_dependencies` | فهرست | پیش‌نیازهای نصب | [dependencies.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/dependencies.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_packages` | فهرست | بسته‌های نصب | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |

### [docker.yml](docker.yml)

کاربر Docker، proxy و no_proxy، log rotation، registry mirror، معماری/توزیع/جزء مخزن، مخزن عمومی/خصوصی و سیاست اعتبارسنجی.

| متغیر | نوع | توضیح | محل مصرف در سورس |
| --- | --- | --- | --- |
| `docker_engine_user` | رشته | کاربر | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_http_proxy` | رشته | proxy برای HTTP | [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/configure.yml)، [proxy.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/proxy.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_https_proxy` | رشته | proxy برای HTTPS | [configure.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/configure.yml)، [proxy.conf.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/proxy.conf.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_no_proxy` | رشته | مقاصد مستثنا از proxy | [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_log_max_file` | رشته | پارامتر `log_max_file`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_log_max_size` | رشته | پارامتر `log_max_size`؛ کاربرد دقیق در مصرف‌کنندگان زیر مشخص است | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_registry_mirror` | رشته | mirror رجیستری | [daemon.json.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/daemon.json.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_distribution` | رشته | پارامتر مخزن بسته‌ها: `repo_distribution` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_component` | رشته | پارامتر مخزن بسته‌ها: `repo_component` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_repo_architecture` | رشته | پارامتر مخزن بسته‌ها: `repo_architecture` | [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_private_repo_base_url` | بولی | نشانی سرویس؛ بخش `private_repo_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml) |
| `docker_engine_repo_private_base_url` | رشته | نشانی سرویس؛ بخش `repo_private_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2) |
| `docker_engine_public_repo_base_url` | بولی | نشانی سرویس؛ بخش `public_repo_base` | ارجاع مستقیم در task/templateهای فعلی پیدا نشد؛ تعریف به‌تنهایی عملیاتی اجرا نمی‌کند |
| `docker_engine_repo_public_base_url` | رشته | نشانی سرویس؛ بخش `repo_public_base` | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml) |
| `docker_engine_repo_allow_insecure` | بولی | اجازهٔ مخزن بدون احراز اصالت | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [docker-repo.j2](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/templates/docker-repo.j2)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_validate_certs` | بولی | اعتبارسنجی گواهی TLS | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |
| `docker_engine_package_state` | رشته | وضعیت مطلوب بسته‌ها | [install.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/tasks/install.yml)، [argument_specs.yml](../../../../collections/ansible_collections/nima/platform/roles/docker_engine/meta/argument_specs.yml) |

