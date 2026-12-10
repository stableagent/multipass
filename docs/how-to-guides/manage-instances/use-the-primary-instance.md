(how-to-guides-manage-instances-use-the-primary-instance)=
# استفاده از نمونه اصلی

> همچنین ببینید: [نمونه](explanation-instance)، [client.primary-name](reference-settings-client-primary-name)، [`shell`](reference-command-line-interface-shell)، [`mount`](reference-command-line-interface-mount)

چندگذر (Multipass) روشی سریع برای دسترسی به یک نمونه اوبونتو از طریق یک دستور ساده‌ی `multipass shell` ارائه می‌دهد. این کار از طریق {ref}`نمونه اصلی (primary instance)` انجام می‌شود که همچنین در صورت عدم وجود، به‌طور خودکار هنگام اجرای دستورات [`multipass start`](reference-command-line-interface-start) یا [`multipass shell`](reference-command-line-interface-shell) بدون هیچ آرگومانی ایجاد می‌شود.

هنگامی که نمونه اصلی به‌طور خودکار ایجاد می‌شود، همان ویژگی‌هایی را به خود می‌گیرد که گویی [`launch`](reference-command-line-interface-launch) بدون هیچ آرگومانی استفاده شده است، به جز نام آن (که به‌طور پیش‌فرض `primary` است). به طور خاص، این بدان معناست که نمونه از جدیدترین تصویر LTS اوبونتو استفاده خواهد کرد و دارای پیکربندی پیش‌فرض CPU، دیسک و حافظه خواهد بود.

همچنین می‌توانید نمونه اصلی را با پارامترهای اضافی، درست مانند هر نمونه دیگری راه‌اندازی کنید. این کار روشی برای تنظیم دقیق ویژگی‌های آن فراهم می‌کند (به عنوان مثال `multipass launch --name primary --cpus 4 lts`). به عنوان یک روش جایگزین، همان‌طور که در بخش {ref}`تغییر نمونه اصلی` در ادامه توضیح داده شده است، می‌توانید نمونه دیگری را به عنوان نمونه اصلی تنظیم کنید.

در هر لحظه فقط می‌تواند یک نمونه اصلی وجود داشته باشد. اگر نمونه اصلی وجود داشته باشد، همیشه در خروجی دستورات `list` و `info` در ابتدا فهرست می‌شود.

## هدایت نمونه اصلی

نمونه اصلی همچنین از طریق {ref}`gui-client-tray-icon` قابل کنترل است.

در خط فرمان، هنگامی که نامی برای نمونه در دستورات `shell`، `start`، `stop`، `restart` و `suspend` مشخص نشده باشد، به عنوان مقدار پیش‌فرض استفاده می‌شود. هنگام اجرای یکی از این دستورات بدون آرگومان‌های موقعیتی، نمونه اصلی هدف قرار می‌گیرد. با این حال، هر جا که نام نمونه انتظار می‌رود، همچنان می‌توان نام آن را به صراحت مشخص کرد (به عنوان مثال `multipass start primary`).

## اتصال خودکار پوشه خانگی (Home Mount)

هنگام راه‌اندازی نمونه اصلی، چه به صورت ضمنی و چه به صورت صراحت، چندگذر به طور خودکار پوشه خانگی کاربر را در داخل آن و در پوشه `Home` متصل (Mount) می‌کند. درست مانند هر اتصال دیگری، می‌توانید با استفاده از `multipass unmount` آن را قطع کنید. برای مثال، `multipass unmount primary` تمام اتصالاتی را که چندگذر در داخل `primary` ایجاد کرده است، از جمله پوشه `Home` متصل‌شده‌ی خودکار، قطع خواهد کرد.

```{note}
در سیستم‌عامل ویندوز، اتصال‌ها به دلایل امنیتی به‌طور پیش‌فرض غیرفعال هستند. برای کسب اطلاعات در مورد نحوه فعال‌سازی آن‌ها در صورت نیاز، به [`set`](reference-command-line-interface-set) و [local.privileged-mounts](reference-settings-local-privileged-mounts) مراجعه کنید.
```

(changing-the-primary-instance)=
## تغییر نمونه اصلی

نمونه اصلی با نام خود شناخته می‌شود. نامی که یک نمونه را به عنوان نمونه اصلی تعیین می‌کند، توسط یک تنظیمات پیکربندی با کلید `client.primary-name` مشخص می‌شود. به عبارت دیگر، در حالی که `primary` نام پیش‌فرض نمونه اصلی است، می‌توانید آن را با دستور `multipass set client.primary-name=<custom_name>` تغییر دهید.

این تنظیمات اجازه می‌دهد تا وضعیت اصلی (primary) بین نمونه‌ها منتقل شود. شما می‌توانید نام اصلی را صرف نظر از اینکه نمونه‌هایی با نام‌های قدیمی و جدید وجود دارند یا خیر، پیکربندی کنید. اگر این نمونه‌ها وجود داشته باشند، وضعیت اصلی را بر اساس آن از دست می‌دهند یا به دست می‌آورند.

این موضوع ابزاری برای (لغو) انتخاب یک نمونه موجود به عنوان نمونه اصلی فراهم می‌کند. برای مثال، پس از دستور `multipass set client.primary-name=first`، نمونه اصلی `first` نامیده خواهد شد. اجرای بعدی `multipass start` در صورت وجود داشتن `first` آن را شروع می‌کند و در غیر این صورت آن را راه‌اندازی خواهد کرد.

## مثال

در اینجا یک مثال طولانی از نحوه مدیریت نمونه اصلی توسط چندگذر آورده شده است.

نام نمونه اصلی را تنظیم کرده و آن را راه‌اندازی کنید:

```{code-block} text
multipass set client.primary-name=first
multipass start
```

نمونه خروجی:

```{code-block} text
Launched: first
Mounted '/home/ubuntu' into 'first:Home'
```

اکنون، نمونه اصلی را متوقف کرده و نمونه دیگری را راه‌اندازی کنید:

```{code-block} text
multipass stop
multipass launch --zone 2
```

نمونه خروجی:

```{code-block} text
Launched: calm-chimaera
```

تنظیم `client.primary-name` را به نمونه تازه راه‌اندازی شده تغییر دهید و فهرست نمونه‌های موجود را بررسی کنید:

```{code-block} text
multipass set client.primary-name=calm-chimaera
multipass list
```

نمونه خروجی:

```{code-block} text
Name             State        IPv4             Image              Mounts  Zone
calm-chimaera    Running      10.122.139.63    Ubuntu 26.04 LTS   0       zone2
first            Stopped      --               Ubuntu 26.04 LTS   1       zone1
```
