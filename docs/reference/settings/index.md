(reference-settings-index)=
# تنظیمات

> همچنین ببینید: [کلیدها و مقادیر تنظیمات](/explanation/settings-keys-values)، [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [کلاینت گرافیکی](/reference/gui-client)

چندپاس (Multipass) را می‌توان با تعدادی **تنظیمات** پیکربندی کرد که توسط دستورات رابط خط فرمان (CLI) به نام‌های [`get`](/reference/command-line-interface/get) و [`set`](/reference/command-line-interface/set) به ترتیب خوانده و نوشته می‌شوند. برخی از تنظیمات در [کلاینت گرافیکی](/reference/gui-client) نیز در دسترس هستند.

<!-- Moved explanation of settings keys and values to a separate page, and added link to "See also" above -->

## تنظیمات موجود

در هر زمان مشخص، تنظیمات موجود به وضعیت سیستم بستگی دارند. برخی تنظیمات فقط روی پلتفرم‌های خاصی در دسترس هستند، در حالی که تنظیمات دِیمون (daemon) فقط زمانی قابل دسترسی هستند که خودِ دیمون چندپاس (Multipass daemon) در دسترس باشد.

برخی از ویژگی‌های نمونه (instance) نیز به عنوان تنظیمات ارائه شده‌اند.
> همچنین ببینید: {ref}`set-the-cpu-ram-or-disk-of-an-instance`

دستور `multipass get --keys` نشان می‌دهد که چه تنظیماتی در هر زمان مشخص در دسترس هستند.

در حال حاضر، این مجموعه کامل تنظیمات موجود است:

- [client.apps.windows-terminal.profiles](client-apps-windows-terminal-profiles)
- [client.primary-name](client-primary-name)
- [local.bridged-network](local-bridged-network)
- [local.driver](local-driver)
- [local.\<instance-name>.bridged](local-instance-name-bridged)
- [local.\<instance-name>.cpus](local-instance-name-cpus)
- [local.\<instance-name>.disk](local-instance-name-disk)
- [local.\<instance-name>.memory](local-instance-name-memory)
- [local.\<instance-name>.\<snapshot-name>.comment](local-instance-name-snapshot-name-comment)
- [local.\<instance-name>.\<snapshot-name>.name](local-instance-name-snapshot-name-name)
- [local.passphrase](local-passphrase)
- [local.privileged-mounts](local-privileged-mounts)

```{caution}
از نسخه ۱.۱۴ چندپاس به بعد، تنظیمات زیر از رابط خط فرمان (CLI) حذف شده‌اند و فقط در [کلاینت گرافیکی](/reference/gui-client) در دسترس هستند:
- [`client.gui.autostart`](client-gui-autostart)
- [`client.gui.hotkey`](client-gui-hotkey)
```

<!-- keeping the documentation pages for now, since not everyone will update their Multipass package immediately -->

```{toctree}
:hidden:
:titlesonly:
:maxdepth: 2
:glob:

*
```
