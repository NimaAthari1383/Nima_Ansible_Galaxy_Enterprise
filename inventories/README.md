# inventories

[English](#english) · [فارسی](#فارسی)

## English

Independent Lab, Staging and Production environments. `ansible.cfg` defaults to Lab; select a different inventory explicitly for other environments. Selecting an inventory does not copy Lab settings into it.

## Subdirectories

- [lab](lab/README.md)
- [production](production/README.md)
- [staging](staging/README.md)

### Variable loading and selection

Inventory group membership determines which `group_vars` files apply. Host variables override group variables; child group settings generally override parent group settings, while same-level group merges also depend on ordering and priority. Extra-vars have higher precedence. Lists are normally replaced rather than appended.

Use `-i inventories/production/hosts.yml` or `INVENTORY=inventories/production/hosts.yml` explicitly for Production. `ansible_host`, `ansible_port` and `ansible_user` describe the connection; `inventory_hostname` remains the logical inventory name.

Variables retained for Nexus, Traefik, backup or GitLab preparation do not imply corresponding installation or backup Playbooks exist. Follow source references to distinguish active inputs from retained configuration.

## فارسی

محیط‌های Lab، Staging و Production مستقل‌اند. موجودی پیش‌فرض در `ansible.cfg` محیط Lab است؛ برای اجرای هر محیط دیگر، مسیر Inventory را صریح تعیین کنید. انتخاب Inventory به معنی کپی تنظیمات Lab به محیط دیگر نیست.

### بارگذاری و انتخاب متغیرها

عضویت گروه مشخص می‌کند کدام فایل‌های `group_vars` اعمال شوند. متغیر میزبان بر گروه اولویت دارد؛ معمولاً گروه فرزند بر والد اولویت دارد و ادغام گروه‌های هم‌سطح به ترتیب و اولویت گروه وابسته است. متغیرهای Extra-vars اولویت بالاتری دارند. فهرست‌ها معمولاً جایگزین می‌شوند و خودکار به هم اضافه نمی‌شوند.

برای Production مسیر `-i inventories/production/hosts.yml` یا `INVENTORY=inventories/production/hosts.yml` را صریح تعیین کنید. متغیرهای `ansible_host`، `ansible_port` و `ansible_user` اتصال را تعریف می‌کنند؛ `inventory_hostname` نام منطقی Inventory است.
