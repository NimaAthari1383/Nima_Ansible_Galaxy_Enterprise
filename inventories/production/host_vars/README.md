# inventories/production/host_vars

[English](#english) · [فارسی](#فارسی)

## English

Host-specific overrides for the production inventory. Keep secrets in Vault and avoid duplicating connection or group settings unless the host requires an explicit exception.

| File | Purpose |
| --- | --- |
| [git-srv-1.yml](git-srv-1.yml) | Uses Ubuntu's mirrored `docker.io` and `docker-compose-v2` packages on the GitLab host instead of the blocked external Docker APT repository. |

## فارسی

بازنویسی‌های مخصوص میزبان در inventory تولیدی. secretها را در Vault نگه دارید و تنظیم گروه/اتصال را فقط در صورت نیاز میزبان تکرار کنید.

| فایل | کاربرد |
| --- | --- |
| [git-srv-1.yml](git-srv-1.yml) | برای میزبان GitLab از بسته‌های `docker.io` و `docker-compose-v2` در mirror اوبونتو استفاده می‌کند، چون دسترسی به مخزن عمومی Docker مسدود است. |
