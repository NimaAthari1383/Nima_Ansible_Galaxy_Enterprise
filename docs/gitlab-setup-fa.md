# راه‌اندازی GitLab از صفر با Ansible

این راهنما GitLab CE را به‌شکل Omnibus داخل Docker روی میزبان مستقل `git-srv-1` اجرا می‌کند. GitLab خودش TLS را با Let’s Encrypt خاتمه می‌دهد؛ Traefik فعلی روی `repo-srv-1` است و چون Docker network بین دو میزبان مشترک نیست، در مسیر GitLab دخالت نمی‌کند. داده‌های GitLab در named volumeهای Docker نگهداری می‌شوند؛ حذف container نباید volumeها را حذف کند.

## اندازهٔ سرور

برای production، baseline رسمی تک‌نودی GitLab برابر ۸ vCPU و ۱۶ GB RAM است. برای نصب کوچک و کم‌مصرف، GitLab گفته حداقل ۸ GB RAM قابل استفاده است، اما ممکن است کند شود. tutorial رسمی برای سناریوی تا حدود ۱۰۰۰ کاربر/۲۰ درخواست بر ثانیه ۸ vCPU و ۷٫۲ GB RAM را ذکر می‌کند؛ این را تضمین عملکرد عمومی فرض نکنید.

پیشنهاد عملی برای این Compose:

| سناریو | CPU | RAM | دیسک |
| --- | ---: | ---: | --- |
| آزمایش و تیم خیلی کوچک، بدون runner روی همین سرور | 4 vCPU | 8 GB | SSD از 100 GB به بالا |
| شروع production سبک | 8 vCPU | 16 GB | SSD/NVMe از 200 GB، با رشد بر اساس repo/artifact/registry |
| CI فعال یا registry پرمصرف | از 8 vCPU و 16 GB به بالا | 16–32 GB یا بیشتر | دیسک جداگانه و قابل افزایش برای Git data، artifacts و registry |

فضای واقعی را از مجموع repositoryها، LFS، artifacts، package/container registry، backup و مدت نگهداری محاسبه کنید. حداقل ۳۰٪ فضای خالی و رشد آینده را در نظر بگیرید. اگر GitLab Runner هم روی همین ماشین اجرا شود، CPU/RAM آن را جداگانه اضافه کنید؛ jobهای build می‌توانند تمام منابع را مصرف کنند. برای دیسک از SSD با IOPS خوب استفاده کنید و backup را روی همان volume اصلی تنها نسخه نگذارید.

## پیش‌نیازها

1. یک Debian/Ubuntu پشتیبانی‌شده و میزبان Docker با حداقل ۴ vCPU و ۸ GB RAM برای آزمایش یا منابع production بالا آماده کنید. Docker Engine و Compose plugin باید نصب باشند.
2. `git.our-world.ir` باید در DNS عمومی به IP میزبان GitLab (`git-srv-1`) برسد. این رکورد را read-only بررسی کردم و فعلاً به همان host می‌رسد. برای Let’s Encrypt، پورت‌های عمومی ۸۰ و ۴۴۳ باید به GitLab برسند.
3. Container Registry با همان hostname و پورت TLS جداگانهٔ ۵۰۵۰ در دسترس خواهد بود: `https://git.our-world.ir:5050`. لازم نیست `registry-git.our-world.ir` برای این روش تنظیم شود.
4. SSH سیستم‌عامل و Ansible روی پورت ۸۰۹۰ می‌ماند. GitLab SSH روی ۲۲۲۲ منتشر می‌شود؛ پورت ۲۲۲۲ و Registry روی ۵۰۵۰ را در firewall ارائه‌دهنده/شبکه مجاز کن. پورت‌های ۸۰ و ۴۴۳ هم برای GitLab و اعتبارسنجی Let’s Encrypt باید باز باشند. UFW روی میزبان نصب نیست؛ firewall بیرونی را جداگانه بررسی کن.
5. میزبان باید در inventory تولیدی باشد، SSH با کلید کار کند، کاربر اتصال sudo داشته باشد، و Docker برای همان سرور از قبل نصب باشد.
6. مقدار root و credentialهای SMTP/MinIO را در Ansible Vault قرار دهید. مقدار فعلی `.env` قدیمی GitLab را به کد انتقال ندهید. چون فایل موجود حاوی credential است، آن credentialها را افشاشده فرض کنید و rotate کنید؛ اگر قبلاً commit شده، از history هم پاک‌سازی امن/مناسب انجام دهید.

## آماده‌سازی Inventory

میزبان `git-srv-1` از قبل در گروه‌های `gitlab_servers`، `docker_servers` و `managed_linux` است. اتصال Ansible روی پورت ۸۰۹۰ قرار دارد. نقش GitLab از پورت ۲۲۲۲ برای clone با SSH استفاده می‌کند؛ این دو پورت را یکی نکنید.

دامنه و پورت‌ها در `inventories/production/group_vars/gitlab_servers/main.yml` تنظیم شده‌اند. `git.our-world.ir` در DNS عمومی به IP میزبان GitLab می‌رسد؛ Container Registry روی همان نام و پورت ۵۰۵۰ کار می‌کند.

## Secretها با Vault

از ریشهٔ همین checkout، یک فایل رمزگذاری‌شده بسازید:

```bash
.venv/bin/ansible-vault create .vault/production-gitlab.yml
```

محتوای فایل Vault را با credentialهای تازه پر کنید. برای SMTP یا MinIO فقط اگر فعالشان می‌کنید مقدار بدهید:

```yaml
gitlab_root_password: "<unique-long-random-password>"
# gitlab_smtp_enabled: true
# gitlab_smtp_address: smtp.example.net
# gitlab_smtp_domain: example.net
# gitlab_smtp_user: gitlab@example.net
# gitlab_smtp_password: "<smtp-password>"
# gitlab_backup_remote_enabled: true
# gitlab_minio_endpoint: https://object.example.net
# gitlab_minio_access_key: "<access-key>"
# gitlab_minio_secret_key: "<secret-key>"
# gitlab_minio_backup_bucket: gitlab-backups
```

فایل را commit نکنید مگر اینکه واقعاً با Vault رمز شده باشد. رمز Vault را در password file داخل repo نگذارید. برای هر اجرای playbook از `--ask-vault-pass` استفاده کنید.

اگر proxy سازمانی برای APT احراز هویت می‌خواهد، URL کامل proxy را هم در همین Vault بگذارید؛ رمز را در inventory معمولی یا command line ننویسید. کاراکترهای رزروشدهٔ URL در username/password باید percent-encode شوند:

```yaml
secret_platform_http_proxy: "http://<proxy-user>:<url-encoded-password>@open.our-world.ir:3128"
```

در group vars تولیدی، `platform_http_proxy` از همین secret خوانده می‌شود و برای APT، دریافت کلید مخزن Docker و Docker daemon مصرف می‌شود. فایل APT و systemd proxy روی مقصد با permission محدود ساخته می‌شود.

## اجرای دقیق

اول تغییرات محلی را بررسی و dependencyها/validation را اجرا کنید:

```bash
git status --short
make deps
make validate
.venv/bin/ansible-inventory -i inventories/production/hosts.yml --graph
.venv/bin/ansible-inventory -i inventories/production/hosts.yml --host git-srv-1
```

دسترسی SSH و sudo را بررسی کنید، سپس Docker را با playbook موجود نصب کنید:

```bash
.venv/bin/ansible -i inventories/production/hosts.yml git-srv-1 -m ansible.builtin.ping
.venv/bin/ansible-playbook -i inventories/production/hosts.yml playbooks/docker.yml \
  --limit git-srv-1 --check --diff
.venv/bin/ansible-playbook -i inventories/production/hosts.yml playbooks/docker.yml \
  --limit git-srv-1
```

پس از نصب، Compose را بررسی کنید:

```bash
.venv/bin/ansible -i inventories/production/hosts.yml git-srv-1 -b \
  -m ansible.builtin.command -a 'docker compose version'
```

### رفع خطای APT با پاسخ 407

پیام `407 Proxy Authentication Required` یعنی proxy اتصال را دیده اما credential معتبر دریافت نکرده است. `403 Forbidden` یعنی درخواست رسیده ولی proxy یا مقصد آن را رد کرده. اگر Ubuntu mirror بسته‌های `docker.io` و `docker-compose-v2` را دارد، می‌توانی به‌جای مخزن عمومی Docker از همان‌ها استفاده کنی. نقش Docker برای میزبان `git-srv-1` همین مسیر را تنظیم کرده و source/key قدیمی خودش را پیش از نصب حذف می‌کند. بررسی روی این میزبان نشان داد هر دو بسته candidate دارند. اگر فایل منبع Docker روی مقصد `resolute` دارد ولی `apt` sourceهای Ubuntu را `noble` نشان می‌دهد، codename نادرست است؛ نقش Docker برای بقیهٔ میزبان‌ها codename را از facts می‌گیرد.

روی `git-srv-1` اکنون host vars مسیر Ubuntu package را فعال می‌کند. playbook کامل را اجرا کن؛ پیش از به‌روزرسانی package index، source قدیمی Docker را حذف می‌کند:

```bash
.venv/bin/ansible-playbook -i inventories/production/hosts.yml playbooks/docker.yml \
  --limit git-srv-1 --ask-vault-pass \
  -e @.vault/production-gitlab.yml
```

بعد از موفق شدنش `docker version` و `docker compose version` را بررسی کن. اگر نصب از Ubuntu mirror خطا داد، candidate بسته‌ها با `apt-cache policy docker.io docker-compose-v2` مشخص می‌شود؛ در بررسی انجام‌شده هر دو بسته candidate داشتند. برای برگشت به مخزن رسمی Docker، ابتدا proxy باید دسترسی را مجاز کند یا endpoint داخلی سالمی فراهم شود.

ابتدا dry run بگیرید، بعد همان target را واقعاً اجرا کنید:

```bash
.venv/bin/ansible-playbook -i inventories/production/hosts.yml playbooks/gitlab_server.yml \
  --limit git-srv-1 --ask-vault-pass --extra-vars @.vault/production-gitlab.yml \
  --check --diff

.venv/bin/ansible-playbook -i inventories/production/hosts.yml playbooks/gitlab_server.yml \
  --limit git-srv-1 --ask-vault-pass --extra-vars @.vault/production-gitlab.yml
```

Role وجود password قوی و عدم تداخل پورت SSH را بررسی می‌کند، Compose را در `/opt/services/gitlab/compose.yml` می‌سازد، `docker compose config --quiet` را اجرا و سپس GitLab را بالا می‌آورد. اولین boot و صدور certificate ممکن است چند دقیقه طول بکشد. check mode فقط preview است؛ فرمان Docker ممکن است در check mode واقعاً stack را ایجاد نکند. برای اولین deploy، خروجی را بازبینی کنید و فرمان دوم را فقط وقتی اجرا کنید که قصد ساخت سرویس را دارید.

اگر چند host در گروه دارید، برای نصب اولیه حتماً `--limit git-srv-1` را نگه دارید. بدون limit تمام اعضای `gitlab_servers` هدف می‌شوند.

## بعد از بالا آمدن

```bash
ssh git-srv-1 'cd /opt/services/gitlab && sudo docker compose ps'
ssh git-srv-1 'cd /opt/services/gitlab && sudo docker compose logs --tail=100 gitlab'
```

در مرورگر `https://git.our-world.ir` را باز کن و با `root` و رمز Vault وارد شو. اگر certificate خطا دارد، DNS عمومی و دسترسی اینترنتی به پورت‌های ۸۰/۴۴۳ را بررسی کن. clone با SSH از `git.our-world.ir:2222` عبور می‌کند و Registry از `https://git.our-world.ir:5050`. سپس SMTP را از UI تست کن و backup را بساز و خارج از همان میزبان restore-test کن.

برای backup محلی، GitLab task رسمی را اجرا کنید:

```bash
ssh git-srv-1 'sudo docker exec -t gitlab gitlab-backup create'
```

خروجی در volume `gitlab_backups` است. این به‌تنهایی backup کامل نیست: تنظیمات `/etc/gitlab`, secrets و داده‌ها را هم طبق روش GitLab backup کنید و نسخه را به مقصد مستقل بفرستید. در صورت فعال بودن MinIO، role فقط مقصد remote backup را configure می‌کند؛ پس از deploy، upload و restore را جداگانه آزمایش کنید.

## نگهداری و ارتقا

- پیش از هر upgrade از backup قابل‌restore بگیرید و release notes و مسیر ارتقای نسخه را بررسی کنید. tag تصویر را در role default یا inventory به نسخهٔ دقیق و تست‌شده تغییر دهید؛ از `latest` استفاده نکنید.
- فضای volumeها، مصرف RAM/CPU، سلامت container، ایمیل، SSH clone، HTTPS و push/pull registry را پایش کنید.
- backup دوره‌ای و خارج از میزبان تنظیم کنید؛ سیاست نگهداری backup به رشد داده وابسته است.
- GitLab Runner را جداگانه طراحی کنید تا jobهای CI سرویس GitLab را از منابع محروم نکنند.

## ساختار کد

- `playbooks/gitlab_server.yml`: orchestration محدود به گروه `gitlab_servers`.
- `collections/ansible_collections/nima/platform/roles/gitlab_stack/`: Compose، اعتبارسنجی پیش‌نیاز و اجرای stack.
- `inventories/production/group_vars/gitlab_servers/main.yml`: تنظیمات غیرمحرمانهٔ محیط.
- Vault: رمز root و credentialهای اختیاری SMTP/MinIO.

## منابع رسمی

- [GitLab hardware requirements](https://docs.gitlab.com/install/requirements/)
- [GitLab sizing guide](https://docs.gitlab.com/install/sizing/)
- [GitLab Docker installation](https://docs.gitlab.com/install/docker/installation/)
- [GitLab backup and restore](https://docs.gitlab.com/administration/backup_restore/)
