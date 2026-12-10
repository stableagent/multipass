(reference-settings-local-instance-name-cpus)=
# local.\<instance-name\>.cpus

> هم‌چنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`launch`](/reference/command-line-interface/launch).

## کلید

`local.<instance-name>.cpus`

که در آن `<instance-name>` نام یک نمونه (instance) از Multipass است.

## توضیحات

تعداد پردازنده‌های مرکزی (CPU) که باید روی ماشین مجازی شبیه‌سازی شوند. این گزینه محدودیتی را تعیین می‌کند که نمونه می‌تواند حداکثر از چه تعداد رشته (thread) میزبان به‌طور هم‌زمان استفاده کند.

## مقادیر ممکن

یک عدد صحیح مثبت. Multipass هیچ محدودیت بالایی برای مقادیر ممکن تعیین نمی‌کند، اما ممکن است زیرسیستم (backend) زیرین چنین محدودیتی را اعمال کند.

## مثال‌ها

`multipass set local.handsome-ling.cpus=4`

## مقدار پیش‌فرض

تعداد پردازنده‌های مرکزی که نمونه با آن‌ها راه‌اندازی (launch) شده است.
