# مانیتورینگ سرور مخزن

Playbook `playbooks/repo_server_monitoring.yml` برای `repo-srv-1` طراحی شده است. این کار CPU، حافظه، فضای فایل‌سیستم، دیسک و شبکهٔ میزبان را با node-exporter و مصرف منابع کانتینرهای Nexus، Traefik و MinIO را با cAdvisor جمع می‌کند.

داشبورد `repo-srv-1 — Repository Server` وضعیت API سلامت Nexus، چالش احراز هویت رجیستری Docker، آمادگی MinIO، زمان پاسخ و انقضای TLS را همراه با CPU، حافظه، فایل‌سیستم، دیسک، شبکه و مصرف منابع کانتینرها نمایش می‌دهد. متریک‌های Traefik شامل نرخ درخواست به تفکیک کد HTTP، تأخیر p95، پهنای باند و نرخ پاسخ‌های 401/403 است. متریک‌های MinIO شامل ظرفیت قابل‌استفاده، تعداد objectها، نرخ درخواست‌ها و خطاهای S3، ترافیک object و مصرف bucketها است. بخش Nexus علاوه بر p95 درخواست‌ها، درخواست‌های فعال، پاسخ‌های HTTP، خطاها، timeoutها، heap/non-heap، GC، file descriptorها، صف‌های پس‌زمینه و latency عملیات repository/blobstore/datastore، utilization صف Jetty، عملیات S3 از دید Nexus، latency بررسی سلامت/taskها و exceptionهای API مدیریتی را هم نمایش می‌دهد.

## دسترسی شبکه

Exporterها روی IP میزبان و پورت‌های 9100، 8080 و 12345 گوش می‌دهند. قوانین INPUT فقط IP سرور مانیتورینگ، `185.18.214.104/32`، را مجاز می‌کنند و با `netfilter-persistent` ذخیره می‌شوند. پورت‌های exporter نباید برای اینترنت باز شوند.

node-exporter از `hub.our-world.ir` دریافت می‌شود. چون image قدیمی cAdvisor روی Hub محلی موجود نبود و GCR برای سرور 403 می‌داد، image نسخهٔ 0.55.1 از `ghcr.io/google/cadvisor` استفاده می‌شود.

## اجرا

در اجرای موفق مورخ ۲۷ دسامبر ۲۰۲۶ با محدودیت `repo-srv-1,monlog-srv-1`، هر دو host بدون خطا پایان یافتند (`failed=0`, `unreachable=0`). روی repo host تغییر جدیدی لازم نبود؛ روی monlog چهار تغییر مربوط به service discovery، secretهای metrics و reload Prometheus انجام شد. هدف‌های `repo-node`، `repo-cadvisor` و `repo-traefik` قابل scrape بودند و probeهای Nexus، Docker Registry و MinIO پاسخ گرفتند.

اجرا و بررسی زندهٔ Prometheus با این playbook انجام می‌شود:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_monitoring.yml --limit repo-srv-1,monlog-srv-1 --check --diff
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_monitoring.yml --limit repo-srv-1,monlog-srv-1
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_logs.yml --limit repo-srv-1,monlog-srv-1
```

در بررسی زندهٔ فعلی، هدف‌های `repo-node`، `repo-cadvisor`، `repo-traefik` و هر چهار scrape مربوط به MinIO مقدار `up=1` دارند. probeهای HTTPS برای Nexus، Docker Registry و MinIO نیز `probe_success=1` برگرداندند. در Prometheus، 8043 سری cAdvisor، 208 سری Traefik و 847 سری MinIO دیده شد. فضای آزاد قابل‌استفادهٔ MinIO در آن بررسی حدود 25.7٪ بود. قواعد repo با وضعیت `inactive` دیده شدند؛ یعنی شرط هشداری فعال نبود. Alertmanager به Prometheus متصل است و فایل داشبورد از مسیر provisioning بارگذاری می‌شود.

## پوشش سرویس‌ها

| بخش | داده‌های جمع‌آوری‌شده | وضعیت |
| --- | --- | --- |
| میزبان | CPU، حافظه، فضای فایل‌سیستم، I/O دیسک و شبکه با node-exporter | فعال |
| کانتینرها | CPU، حافظه و وضعیت زمانی کانتینرهای Docker با cAdvisor | فعال |
| Traefik | درخواست‌ها و کد پاسخ، تأخیر، بایت‌های درخواست/پاسخ و 401/403 | فعال؛ متریک‌های دارای label سرویس/router عمداً خاموش‌اند تا cardinality کنترل شود |
| MinIO | cluster، node، bucket و resource؛ ظرفیت، objectها، درخواست‌ها، خطاها و ترافیک | فعال با کلید محدود `admin:Prometheus` |
| Nexus | health endpoint و بررسی HTTPS/TLS | فعال |
| Docker Registry | بررسی endpoint نسخهٔ V2 و دریافت challenge احراز هویت | فعال؛ pull/push هر image به‌صورت جداگانه اندازه‌گیری نمی‌شود |
| Nexus داخلی | endpoint `/service/rest/metrics/prometheus` و حدود ۲۱۷۳ سری در scrape فعلی | فعال با حساب اختصاصی `nx-metrics-all` |
| لاگ برنامه و امنیت | لاگ کانتینرهای Nexus و MinIO، دسترسی‌های Traefik، لاگ Nexus و احراز هویت میزبان به Loki محافظت‌شده | با Alloy فعال؛ لاگ‌های قدیمی از ابتدا خوانده نمی‌شوند |

متریک‌های aggregate مثل شمار 401/403 یا ردشدن احراز هویت MinIO می‌توانند افزایش خطا را هشدار دهند، اما به‌تنهایی IP یا هویت عامل را مشخص نمی‌کنند. برای تشخیص فعالیت مشکوک بر اساس منبع درخواست، باید لاگ‌های access و audit با برچسب‌های مناسب به یک Loki محافظت‌شده ارسال شوند.

## متریک‌های Traefik

Playbook، endpoint متریک Traefik را روی پورت 8082 فعال می‌کند. پورت فقط روی IP سرور repo منتشر شده و زنجیرهٔ `DOCKER-USER` فقط به IP سرور Prometheus اجازهٔ دسترسی می‌دهد. درخواست‌ها، status codeها، histogram تأخیر و بایت‌های ورودی/خروجی جمع‌آوری می‌شوند. هشدارها برای endpoint قطع‌شده، نسبت 5xx بالا و افزایش پایدار 401/403 فعال‌اند. متریک‌های برچسب‌دار router/service روشن نشده‌اند تا cardinality بی‌دلیل زیاد نشود.

## متریک‌های داخلی MinIO

MinIO متریک‌های cluster، node، bucket و resource را با احراز هویت ارائه می‌کند. Playbook یک access key محدود با policy زیر ساخته و scrape آن را فعال کرده است:

```json
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["admin:Prometheus"]}]}
```

کلید محدود در فایل زیر با مالک `root:root` و مجوز `0600` نگهداری می‌شود؛ bearer token جداگانه با مجوز محدود در پوشهٔ پیکربندی Prometheus قرار دارد:

`/opt/services/host-monitoring/secrets/minio-prometheus-accesskey.json`

Playbook از credential مدیریتی فقط برای ساخت کلید metrics استفاده می‌کند و مقدار آن را چاپ نمی‌کند. Prometheus با کلید محدود، token scrape را می‌سازد؛ credential root در Prometheus قرار نمی‌گیرد. همچنین مجوز فایل `/opt/services/minio/.env` که شامل credentialهای MinIO است از `0644` به `0600` محدود شده است.

## فعال‌سازی متریک‌های داخلی Nexus

Nexus برای endpoint `/service/rest/metrics/prometheus` به کاربری با privilege `nx-metrics-all` نیاز دارد. نام کاربری در `inventories/production/group_vars/repo_servers/main.yml` تنظیم شده است. رمز از `inventories/production/group_vars/all/secret.yml` با کلید `secret_nexus_prometheus_password` گرفته می‌شود. این فایل در `.gitignore` است و با مجوز محلی `0600` نگهداری می‌شود؛ مقدار رمز را در فایل‌های tracked یا command line قرار ندهید.

Playbook پیش از هر تغییر بررسی می‌کند که اگر username تنظیم شده، password هم موجود باشد. سپس رمز را با Ansible روی monlog-srv-1 در `/opt/services/prometheus-stack-work/secrets/nexus_prometheus_password` می‌نویسد، مالکیت `root:nogroup` و مجوز `0640` می‌دهد، و Prometheus آن را از `/run/secrets/nexus_prometheus_password` می‌خواند. اگر mount قدیمی فایل داخل کانتینر قابل‌خواندن نباشد، playbook Prometheus را recreate می‌کند. در انتها `up{job="repo-nexus"}` را الزاماً روی ۱ بررسی می‌کند. اجرا:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_monitoring.yml --limit repo-srv-1,monlog-srv-1
```

## لاگ‌ها و کنترل دسترسی

`playbooks/loki_public_access.yml` مسیر عمومی Loki را با Basic Auth محافظت می‌کند. رمز فقط در secret محلی محافظت‌شده و فایل env با مجوز `0600` قرار می‌گیرد؛ Alloy رمز را از env می‌خواند و در config یا آرگومان command ثبت نمی‌کند. endpoint متریک Alloy روی پورت `12345` فقط از IP مانیتورینگ پذیرفته می‌شود.

`playbooks/repo_server_logs.yml` Alloy نسخهٔ `v1.23.0` را نصب می‌کند و لاگ‌های JSON کانتینر Nexus و MinIO، access logهای Traefik، فایل‌های log Nexus و `/var/log/auth.log` را می‌فرستد. شروع خواندن با `tail_from_end` است تا backlog قدیمی به Loki ارسال نشود. access logهای Traefik سربرگ‌ها و query parameterها را پیش از ذخیره حذف می‌کنند؛ pipeline هم مقادیر حساس رایج را redacted می‌کند. برچسب‌های پرکاردینال مثل IP و URL کامل به‌عنوان label ساخته نمی‌شوند. logrotate فایل‌های Traefik را روزانه با سقف ۷ نسخه و اندازهٔ ۵۰ MiB نگه می‌دارد.

هشدارهای Alloy برای قطع‌شدن scrape و دورریخته‌شدن ورودی‌ها تعریف شده‌اند. داشبورد سه وضعیت log shipper، تعداد رکوردهای ارسال‌شده و تعداد رکوردهای dropped در ۱۵ دقیقه را نشان می‌دهد. برای بررسی لاگ‌ها در Grafana از Explore و datasource `loki` استفاده کنید؛ فیلترهای پایه `{host="repo-srv-1"}` یا `{service_name="nexus",host="repo-srv-1"}` هستند.

## پوشش و محدودیت‌ها

- متریک‌های داخلی MinIO و Nexus فعال‌اند؛ health endpoint، TLS، مصرف منابع کانتینر و لاگ Nexus هم جمع‌آوری می‌شود.
- audit log اختصاصی Nexus و MinIO فقط در صورت فعال بودن در خود برنامه/سرویس قابل‌جمع‌آوری است؛ دسترسی فعلی فقط فایل‌های واقعاً موجود در volumeهای کانتینر را می‌خواند.
- Playbook تغییر پایدار و محدود به متریک‌های Traefik را در Compose اعمال می‌کند و پورت metrics را با firewall محدود می‌سازد؛ برای Compose سرویس Nexus و MinIO تغییری اعمال نمی‌کند.

## هشدارهای تعریف‌شده

قواعد `playbooks/files/repo-server.rules` شامل قطع‌شدن node-exporter، cAdvisor، Traefik، MinIO یا endpointهای HTTPS؛ کندی پاسخ؛ نزدیک‌شدن انقضای TLS در بازه‌های ۳۰ و ۱۴ روز؛ کم‌شدن فضای root و ظرفیت MinIO؛ فشار CPU و حافظه؛ بالا رفتن نرخ 5xx و 401/403 در Traefik؛ ردشدن مداوم احراز هویت MinIO؛ restart کانتینرهای repository؛ قطع‌شدن Alloy و دورریخته‌شدن ورودی‌های Loki؛ پرشدن heap و file descriptorهای Nexus؛ افزایش پایدار 5xx خود Nexus؛ بالا بودن p95 درخواست‌های Nexus و نزدیک‌شدن صف Jetty به ظرفیت هستند.

## نتیجهٔ تست Alloy و لاگ‌ها

در تست زندهٔ این گسترش، هر ۱۳ عبارت PromQL در پنل‌های تازه با Prometheus بررسی شد؛ Nexus فعلاً حدود ۲۱۷۸ سری دارد و utilization worker pool Jetty حدود ۳۳٪ بود. این بررسی شامل پنل‌های S3 blobstore، status/task API، exceptionهای مدیریتی و صف Jetty است. پس از deploy، playbook خودش `promtool check rules` و `up{job="repo-nexus"}=1` را بررسی می‌کند. API داشبورد Grafana بدون نشست 401 می‌دهد؛ نمایش ظاهری را پس از ورود به Grafana بررسی کنید.

اجرای نهایی و بررسی وضعیت زنده:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_monitoring.yml --limit repo-srv-1,monlog-srv-1
ansible-playbook -i inventories/production/hosts.yml playbooks/repo_server_logs.yml --limit repo-srv-1,monlog-srv-1
```
