# مانیتورینگ سرور Monlog

Playbook `playbooks/monitoring_server.yml` مانیتورینگ داخلی خود `monlog-srv-1` را هم provision می‌کند:

- node-exporter برای متریک‌های host و cAdvisor با collectors کامل CPU، حافظه، filesystem، disk، UDP، شبکه و کانتینرها.
- وضعیت سرویس‌های systemd از طریق textfile collector و timer یک‌دقیقه‌ای.
- endpointهای metrics داخلی Prometheus، Loki، Grafana، Alertmanager، Blackbox Exporter، Pushgateway، Traefik و Promtail.
- داشبورد `monlog-srv-1 — Monitoring Server Health` برای host، containerها، Prometheus/TSDB، Loki/Promtail، Traefik، Alertmanager، probeها و وضعیت unitهای systemd.
- هشدار برای targetهای داخلی down، کمبود دیسک/حافظه، CPU بالا، serviceهای systemd failed، خطای reload/ruleهای Prometheus، افت لاگ Promtail، notification failure و نرخ 5xx در Traefik.

متریک Traefik فقط روی شبکهٔ داخلی Docker در دسترس است و پورت جدیدی روی اینترنت publish نمی‌شود. exporterهای موجود host-local هستند. جمع‌آوری cAdvisor کامل‌تر تعداد سری‌های زمانی را افزایش می‌دهد؛ cAdvisor و node-exporter همهٔ متریک‌های قابل‌ارائه توسط exporterهای نصب‌شده را scrape می‌کنند؛ در آخرین بررسی به‌ترتیب ۳٬۱۴۴ و ۱٬۳۷۴ سری زمانی فعال بود و Prometheus حدود ۴۷٬۲۶۸ سری در head داشت. scrapeهای داخلی Prometheus، Loki، Grafana، Alertmanager، Blackbox Exporter، Pushgateway، Traefik و Promtail همگی `up=1` هستند.

اجرا و بررسی:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/monitoring_server.yml --limit monlog-srv-1
```

روی سرور در زمان بررسی، پنج unit در وضعیت failed دیده شدند (چهار service و `syslog.socket`). metric همهٔ انواع unitهای systemd صادر می‌شود و هشدار `MonlogSystemdUnitsFailed` فعال می‌شود تا علت دقیق بررسی شود.


وضعیت فعلی اعلان‌ها: متریک‌های Alertmanager خطای ارسال Telegram را نشان می‌دهند. لاگ سرویس علت را `proxyconnect tcp ... connect: connection refused` روی پراکسی خروجی ثبت کرده؛ بنابراین اعلان‌ها در حال حاضر به Telegram نمی‌رسند و باید listener/سرویس پراکسی خروجی بررسی شود. این مشکل از scrape متریک‌ها جداست.

جزئیات بررسی خطاهای systemd در ۲۷ دسامبر ۲۰۲۶:

- `ifup@eth0.service` و `networking.service` هنگام بالا آمدن شبکه به‌دلیل تکراری بودن آدرس/interface fail شده‌اند (`RTNETLINK answers: File exists` و `Address already assigned`). اتصال فعلی سرور برقرار است؛ این وضعیت قدیمی است و بدون بررسی تنظیمات شبکه نباید reset یا دوباره اجرا شود.
- `logrotate.service` در اجرای نیمه‌شب به‌دلیل نبودن socket سرویس Fail2ban در postrotate شکست خورده است.
- `rsyslog.service` با `SIGSEGV` crash کرده و `syslog.socket` پس از تکرار شکست‌ها به start-limit رسیده است.

بررسی اعلان Telegram از داخل شبکهٔ Docker انجام شد. مقصد فعلی `main.our-world.ir:80` اتصال را رد می‌کند؛ `open.our-world.ir:80` و endpointهای جایگزین ثبت‌شده در محیط کانتینر هم پاسخ قابل‌استفاده ندادند. در نتیجه `MonlogAlertmanagerNotificationFailures` هشدار واقعی است. تا وقتی endpoint پراکسی سالم و قابل‌دسترسی مشخص نشود، تغییر مقصد یا حذف proxy از Alertmanager امن نیست.
