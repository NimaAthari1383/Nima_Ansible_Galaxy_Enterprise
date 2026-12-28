# مانیتورینگ GitLab و سرورهای مرتبط

## GitLab — `git.our-world.ir`

Playbook `playbooks/gitlab_server_monitoring.yml` برای `git-srv-1` موارد زیر را provision می‌کند:

- متریک‌های host با node-exporter: CPU، حافظه، filesystem، I/O و شبکه.
- متریک‌های کانتینر GitLab با cAdvisor: CPU و حافظهٔ کانتینر.
- probe برای صفحهٔ ورود GitLab روی HTTPS، registry V2 روی پورت 5050 و SSH روی پورت 2222؛ زمان پاسخ و تاریخ/روزهای باقی‌ماندهٔ گواهی TLS هم ثبت می‌شود.
- هشدار برای قطع scrape، در دسترس نبودن web/registry/SSH، کم‌شدن فضای `/`، نزدیک‌شدن انقضای TLS و restart کانتینر GitLab.
- داشبورد `git.our-world.ir — GitLab Server Monitoring` در Grafana.

پورت‌های 9100 و 8080 فقط برای IP پرومتئوس (`185.18.214.104/32`) در firewall باز می‌شوند. پورت‌های عمومی GitLab تغییری نمی‌کنند.

اجرا:

```bash
ansible-playbook -i inventories/production/hosts.yml playbooks/gitlab_server_monitoring.yml --limit git-srv-1,monlog-srv-1
```

## Proxy — `open.our-world.ir`

در زمان آماده‌سازی این تغییر، Ansible از `open.our-world.ir:8090` وصل نشد و خود `monlog-srv-1` نیز نتوانست به پورت‌های 8090، 443، 8443، 3128، 1080، 2398 و 1194 این host وصل شود. بنابراین متریک host و probeهای proxy را هنوز فعال نکرده‌ام تا وضعیت بسته از طرف Prometheus به اشتباه به‌عنوان خرابی سرویس ثبت نشود.

برای ادامه، باید روی `open-srv-1` مسیر ورودی از `185.18.214.104` فراهم باشد: SSH پورت 8090 برای اجرای Ansible و پورت‌های exporter یعنی 9100 و 8080 فقط برای scrape. برای probe سرویس‌های proxy نیز باید دسترسی Prometheus به پورت‌های مورد استفاده در `inventories/production/group_vars/proxy_servers/main.yml` مجاز شود. پس از برقراری این دسترسی‌ها، همین الگو را برای متریک‌های host/container و وضعیت TCP سرویس‌ها deploy می‌کنیم.
