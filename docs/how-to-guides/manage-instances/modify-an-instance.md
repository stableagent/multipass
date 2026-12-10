(how-to-guides-manage-instances-modify-an-instance)=
# ویرایش یک نمونه

> همچنین ببینید: [نمونه](explanation-instance)، [`launch`](reference-command-line-interface-launch)، [`set`](reference-command-line-interface-set)، [تنظیمات](reference-settings-index)

این سند راه‌های دیگری را برای شخصی‌سازی یک نمونه خارج از دستور [`launch`](reference-command-line-interface-launch) با استفاده از [تنظیمات](reference-settings-index) چندگذری (Multipass) نشان می‌دهد.

(set-the-cpu-ram-or-disk-of-an-instance)=
## تنظیم پردازنده‌ها، رم یا فضای دیسک یک نمونه

> همچنین ببینید: [`local.<instance-name>.cpus`](reference-settings-local-instance-name-cpus)، [`local.<instance-name>.disk`](reference-settings-local-instance-name-disk)، [`local.<instance-name>.memory`](reference-settings-local-instance-name-memory)

شما می‌توانید ویژگی‌های نمونه را در زمان اجرای `launch` تنظیم کنید، اما همچنین می‌توانید برخی از آن‌ها را پس از ایجاد نمونه به‌روزرسانی کنید. به‌طور خاص، حافظه (رم)، فضای دیسک و تعداد پردازنده‌های مرکزی (CPU) یک نمونه از طریق تنظیمات دیمن قابل دسترسی هستند: `local.<instance-name>.(cpus|disk|memory)`.

برای تغییر یکی از این ویژگی‌ها، ابتدا نمونه را متوقف کرده و سپس دستور [`set`](reference-command-line-interface-set) را اجرا کنید. برای مثال:

```{code-block} text
multipass stop handsome-ling
multipass set local.handsome-ling.cpus=4
multipass set local.handsome-ling.disk=60G
multipass set local.handsome-ling.memory=7G
```

```{note}
اندازه دیسک فقط قابل افزایش است.
```

```{caution}
هنگام افزایش اندازه دیسک یک نمونه، ممکن است پارتیشن به‌طور خودکار برای استفاده از فضای جدید موجود گسترش نیابد. این اتفاق معمولاً زمانی رخ می‌دهد که پارتیشن هنگام تلاش برای افزایش اندازه دیسک از قبل پر بوده باشد.

در چنین مواردی، باید پارتیشن را به‌صورت دستی گسترش دهید. برای این کار، با استفاده از `shell` وارد نمونه شوید و دستور زیر را اجرا کنید:

```{code-block} text
sudo parted /dev/sda resizepart 1 100%
```

سیستم شما را در مراحل پیکربندی راهنمایی می‌کند:

<pre>
Warning: Not all of the space available to /dev/sda appears to be used,
you can fix the GPT to use all of the space (an extra 4194304 blocks)
or continue with the current setting.
Fix/Ignore? <b>fix</b>
Partition number? <b>1</b>
Warning: Partition /dev/sda1 is being used.
Are you sure you want to continue? Yes/No? <b>yes</b>
</pre>

پس از اتمام، دستور `sudo resize2fs /dev/sda1` را اجرا کنید.
```

شما می‌توانید این ویژگی‌ها را با استفاده از دستور `get` و بدون نیاز به متوقف کردن نمونه‌ها مشاهده کنید. برای مثال، دستور `multipass get local.handsome-ling.cpus` تعداد پردازنده‌های پیکربندی‌شده را برمی‌گرداند که در مثال ما «4» است.

```{note}
شما فقط می‌توانید ویژگی‌های نمونه‌های متوقف‌شده (`Stopped`) و حذف‌نشده را به‌روزرسانی کنید. اگر سعی کنید نمونه‌ای را که در وضعیت در حال اجرا (`Running`)، معلق (`Suspended`) یا حذف‌شده (`Deleted`) است به‌روزرسانی کنید، با خطا مواجه خواهید شد.

از طرف دیگر، دریافت ویژگی‌ها برای تمام نمونه‌ها همیشه امکان‌پذیر است. برای به دست آوردن کلیدهای تنظیمات آن‌ها از `multipass get --keys` استفاده کنید.
```

```{note}
هنگام استفاده از درایور Hyperkit (که به نفع QEMU منسوخ شده است)، تغییر تنظیمات نمونه پشتیبانی نمی‌شود.
```

## تنظیم وضعیت یک نمونه به اصلی (primary)

> همچنین ببینید: [client.primary-name](reference-settings-client-primary-name)

این بخش نحوه تنظیم وضعیت یک نمونه به عنوان نمونه اصلی را نشان می‌دهد. این کار بسیار راحت است زیرا این نمونه را به آرگومان پیش‌فرض برای چندین دستور مانند `shell`، `start`، `stop`، `restart` و `suspend` تبدیل می‌کند و همچنین دایرکتوری `$HOME` شما را به‌طور خودکار درون نمونه مانت (Mount) می‌کند.

برای اعطای وضعیت اصلی به یک نمونه معمولی، نام آن را به `client.primary-name` اختصاص دهید:

```{code-block} text
multipass set client.primary-name=<instance name>
```

این تنظیم امکان انتقال وضعیت اصلی را بین نمونه‌ها فراهم می‌کند. نام نمونه اصلی را می‌توان مستقل از وجود داشتن یا نداشتن نمونه‌هایی با نام‌های قدیم و جدید پیکربندی کرد. اگر چنین نمونه‌هایی وجود داشته باشند، به همان نسبت وضعیت اصلی را از دست داده یا به دست می‌آورند.

این کار ابزاری برای (لغو) انتخاب یک نمونه موجود به عنوان نمونه اصلی فراهم می‌کند.

### مثال

اختصاص وضعیت اصلی به نمونه‌ای به نام «first»:

```{code-block} text
multipass set client.primary-name=first
```

این نمونه به‌طور خودکار توسط `multipass start` انتخاب می‌شود. هنگامی که این دستور را اجرا می‌کنید، نمونه اصلی همچنین دایرکتوری خانگی کاربر را به‌طور خودکار درون دایرکتوری به نام `Home` مانت می‌کند:

```{code-block} text
...
Launched: first
Mounted '/home/ubuntu' into 'first:Home'
```

دستور `multipass stop` را برای متوقف کردن نمونه اصلی اجرا کنید و سپس نمونه دیگری به نام «second» را راه‌اندازی کنید:

```{code-block} text
multipass launch --name second
```

اکنون، نمونه اصلی را به نمونه موجود «second» تغییر دهید:

```{code-block} text
multipass set client.primary-name=second
```

از این به بعد، نمونه «second» به عنوان نمونه *اصلی* استفاده خواهد شد، بنابراین برای مثال هنگام اجرای دستور `multipass suspend` به‌طور پیش‌فرض از آن استفاده خواهد شد.

هنگام فهرست کردن نمونه‌ها، نمونه اصلی در ابتدا نمایش داده می‌شود. برای مثال، اگر اکنون `multipass list` را اجرا کنید، خواهید دید:

```{code-block} text
Name      State        IPv4             Image              Mounts  Zone
second    Suspended    --               Ubuntu 26.04 LTS   0       zone1
first     Stopped      --               Ubuntu 26.04 LTS   1       zone1
```
