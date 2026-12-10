(reference-command-line-interface-index)=
# رابط خط فرمان (CLI)

> همچنین ببینید: [نمونه](/explanation/instance)، [سرویس](/explanation/service)

کلاینت رابط خط فرمان (CLI) **`multipass`** برای ارتباط با سرویس Multipass به منظور ایجاد، مدیریت و تعامل با نمونه‌های Multipass با استفاده از زیردستورات مختلف به کار می‌رود.

دستورات زیر چرخه عمر یک نمونه را دنبال می‌کنند؛ از راه‌اندازی آن گرفته تا کار کردن در داخل آن و حذف‌اش، و در ادامه دستوراتی که خودِ Multipass را پیکربندی می‌کنند. می‌توانید از `multipass help <command>` برای نمایش اطلاعات بیشتر درباره هدف و گزینه‌های موجود هر دستور استفاده کنید.

## ایجاد و حذف نمونه

هر نمونه‌ای که با آن کار می‌کنید با یک راه‌اندازی (launch) یا شبیه‌سازی (clone) شروع می‌شود. حذف یک نمونه آن را به‌طور دائم پاک می‌کند، بنابراین قابل بازیابی نیست.

- [`launch`](reference-command-line-interface-launch)
- [`clone`](reference-command-line-interface-clone)
- [`delete`](reference-command-line-interface-delete)
- [`recover`](reference-command-line-interface-recover)
- [`purge`](reference-command-line-interface-purge)

## دسترسی از طریق خط فرمان

شما می‌توانید به‌صورت تعاملی در داخل یک نمونه کار کنید یا هر بار یک دستور را از یک اسکریپت اجرا کنید. برای اطلاع از اینکه پوسته (shell) میزبان شما چگونه بر دستوراتی که ارسال می‌کنید تأثیر می‌گذارد، به [exec و پوسته‌های Multipass](explanation-multipass-exec-and-shells) مراجعه کنید.

- [`shell`](reference-command-line-interface-shell)
- [`exec`](reference-command-line-interface-exec)

## کشف و بازرسی

این دستورات بدون تغییر دادن هیچ‌چیز، اطلاعاتی را گزارش می‌دهند. از آن‌ها برای انتخاب یک ایمیج پیش از راه‌اندازی، یا برای بررسی آدرس IP، میزان مصرف دیسک و مصرف حافظه یک نمونه استفاده کنید.

- [`images`](reference-command-line-interface-images)
- [`list`](reference-command-line-interface-list)
- [`info`](reference-command-line-interface-info)
- [`networks`](reference-command-line-interface-networks)
- [`snapshots`](reference-command-line-interface-snapshots)

## وضعیت نمونه

یک نمونه متوقف‌شده منابعی مصرف نمی‌کند، در حالی که یک نمونه معلق‌شده (suspended) وضعیت و حافظه خود را حفظ می‌کند تا بتواند از همان جایی که متوقف شده است از سر گرفته شود. برای مشاهده فهرست کامل وضعیت‌ها، به [وضعیت‌های نمونه](reference-instance-states) مراجعه کنید.

- [`start`](reference-command-line-interface-start)
- [`stop`](reference-command-line-interface-stop)
- [`suspend`](reference-command-line-interface-suspend)
- [`restart`](reference-command-line-interface-restart)

## نماهای لحظه‌ای (Snapshots)

یک نمای لحظه‌ای، وضعیت یک نمونه را در یک نقطه زمانی ثبت می‌کند تا بتوانید آزمایش کنید و در صورت بروز مشکل به عقب بازگردید. برای گرفتن یا بازیابی یک نمای لحظه‌ای، نمونه باید متوقف شده باشد. برای اطلاع از آنچه که یک نمای لحظه‌ای ثبت می‌کند، به [نمای لحظه‌ای](explanation-snapshot) مراجعه کنید.

- [`snapshot`](reference-command-line-interface-snapshot)
- [`restore`](reference-command-line-interface-restore)

## اشتراک‌گذاری فایل

یک اتصال (mount)، یک پوشه میزبان را با یک نمونه به اشتراک می‌گذارد، در حالی که یک انتقال (transfer)، فایل‌ها را بین میزبان و یک نمونه بدون اتصال هیچ پوشه‌ای کپی می‌کند. برای آشنایی با انواع مختلف اتصال، به [اتصال](explanation-mount) مراجعه کنید.

- [`mount`](reference-command-line-interface-mount)
- [`unmount`](reference-command-line-interface-unmount)
- [`transfer`](reference-command-line-interface-transfer)

## نام‌های مستعار (Aliases)

یک نام مستعار به شما امکان می‌دهد دستوری را در داخل یک نمونه اجرا کنید، گویی که آن دستور روی میزبان شما قرار دارد. نام‌های مستعار در قالب کانتکست‌ها (contexts) گروه‌بندی می‌شوند، بنابراین می‌توانید مجموعه‌های جداگانه‌ای نگه دارید و بین آن‌ها جابه‌جا شوید. برای اطلاعات بیشتر به [نام مستعار](explanation-alias) مراجعه کنید.

- [`alias`](reference-command-line-interface-alias)
- [`aliases`](reference-command-line-interface-aliases)
- [`unalias`](reference-command-line-interface-unalias)
- [`prefer`](reference-command-line-interface-prefer)

## مناطق دسترسی (Availability zones)

مناطق دسترسی، نمونه‌های شما را دقیقاً مانند یک ابر عمومی (public cloud) گروه‌بندی می‌کنند، به‌طوری که می‌توانید قطعی بخشی از زیرساخت خود را بدون تأثیرگذاری روی نمونه‌های موجود در مناطق دیگر شبیه‌سازی کنید. برای اطلاع از نحوه تخصیص نمونه‌ها به مناطق، به [منطقه دسترسی](explanation-availability-zone) مراجعه کنید.

- [`zones`](reference-command-line-interface-zones)
- [`enable-zones`](reference-command-line-interface-enable-zones)
- [`disable-zones`](reference-command-line-interface-disable-zones)

## پیکربندی

تنظیمات، نحوه عملکرد Multipass را کنترل می‌کنند؛ از درایوری که استفاده می‌کند گرفته تا منابع اختصاص‌یافته به هر نمونه. برای مشاهده فهرست کامل کلیدها، به [تنظیمات](reference-settings-index) مراجعه کنید.

- [`get`](reference-command-line-interface-get)
- [`set`](reference-command-line-interface-set)

## سرویس و کلاینت

این دستورات به جای کار با یک نمونه خاص، با سرویس و کلاینت Multipass به صورت یکجا کار می‌کنند. از آن‌ها برای اعطای دسترسی یک کاربر به سرویس، انتظار برای آماده شدن سرویس در یک اسکریپت، یا دریافت راهنما و جزئیات نسخه استفاده کنید.

- [`authenticate`](reference-command-line-interface-authenticate)
- [`wait-ready`](reference-command-line-interface-wait-ready)
- [`help`](reference-command-line-interface-help)
- [`version`](reference-command-line-interface-version)

```{toctree}
:hidden:
:titlesonly:
:maxdepth: 2
:glob:

*
```
