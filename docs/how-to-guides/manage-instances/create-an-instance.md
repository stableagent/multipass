---
myst:
  html_meta:
    description: نحوه ایجاد یک ماشین مجازی (VM) در مالتی‌پاس، سفارشی‌سازی منابع آن و اعمال پیکربندی cloud-init.
---

(how-to-guides-manage-instances-create-an-instance)=
# ایجاد یک نمونه

> همچنین ببینید: [`launch`](reference-command-line-interface-launch)، [نمونه](explanation-instance)

این سند روش‌های مختلفی را برای ایجاد یک نمونه با مالتی‌پاس نشان می‌دهد. در حالی که هر روش شامل یک دستور تک‌خطی با استفاده از فرمان `multipass launch` است، هرکدام گزینه متفاوتی را نمایش می‌دهند که می‌توانید برای دریافت دقیقاً همان نمونه‌ای که می‌خواهید از آن استفاده کنید.

## ایجاد یک نمونه

> همچنین ببینید: [`launch`](reference-command-line-interface-launch)، [`info`](reference-command-line-interface-info)

برای ایجاد یک نمونه با مالتی‌پاس، دستور `multipass launch` را اجرا کنید. این کار یک نمونه جدید با نامی تصادفی را راه‌اندازی می‌کند؛ برای مثال:

```{code-block} text
...
Launched: keen-yak
```

به‌طور خاص، وقتی دستور `multipass info keen-yak` را اجرا می‌کنیم، متوجه می‌شویم که این یک نسخه LTS اوبونتو با ۱ گیگابایت رم، ۱ پردازنده و ۵ گیگابایت دیسک است:

```{code-block} text
Name:           keen-yak
State:          Running
Zone:           zone1
Snapshots:      0
IPv4:           10.97.0.76
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         1
Load:           0.16 0.09 0.08
Disk usage:     2.2GiB out of 4.8GiB
Memory usage:   169.8MiB out of 950.4MiB
Mounts:         --
```

## ایجاد یک نمونه با یک تصویر خاص

> همچنین ببینید: [`images`](reference-command-line-interface-images)، [`launch <image>`](reference-command-line-interface-launch)، [`info`](reference-command-line-interface-info)

برای فهمیدن اینکه چه تصاویری در دسترس هستند، دستور `multipass images` را اجرا کنید. در اینجا نمونه‌ای از خروجی آورده شده است:

```{code-block} text
Image             Aliases                     Version          Description
22.04             jammy                       20261004         Ubuntu 22.04 LTS
24.04             noble                       20260926         Ubuntu 24.04 LTS
26.04             resolute,lts,ubuntu         20260927         Ubuntu 24.04 LTS
debian            trixie                      20261001         Debian 13
fedora                                        20260422         Fedora 44
```

برای راه‌اندازی یک نمونه با یک تصویر خاص، نام یا نام مستعار تصویر را در دستور وارد کنید؛ برای مثال `multipass launch noble` برای دریافت یک نمونه اوبونتو 24.04:

```{code-block} text
...
Launched: tenacious-mink
```

دستور `multipass info tenacious-mink` تأیید می‌کند که ما نمونه‌ای از تصویر انتخاب‌شده را راه‌اندازی کرده‌ایم.

```{code-block} text
Name:           tenacious-mink
State:          Running
Zone:           zone1
Snapshots:      0
IPv4:           10.97.0.239
Release:        Ubuntu 24.04.4 LTS
Image hash:     5fa5b05e5ec2 (Ubuntu 24.04 LTS)
CPU(s):         1
Load:           0.35 0.12 0.04
Disk usage:     1.9GiB out of 4.8GiB
Memory usage:   327.7MiB out of 955.5MiB
Mounts:         --
```

## ایجاد یک نمونه با نام دلخواه

> همچنین ببینید: [`launch --name`](reference-command-line-interface-launch)

برای راه‌اندازی یک نمونه با نامی مشخص، گزینه `--name` را به خط فرمان اضافه کنید؛ برای مثال `multipass launch kinetic --name helpful-duck`:

```{code-block} text
...
Launched: helpful-duck
```

## ایجاد یک نمونه با تعداد پردازنده، دیسک و رم دلخواه

> همچنین ببینید: [`launch --cpus --disk --memory`](reference-command-line-interface-launch)

شما می‌توانید تعداد پردازنده‌ها، دیسک و حجم رم دلخواه خود را به ترتیب با استفاده از آرگومان‌های `--cpus`، `--disk` و `--memory` مشخص کنید. برای مثال:

```{code-block} text
multipass launch --cpus 4 --disk 20G --memory 8G
```

## ایجاد یک نمونه با وضعیت اصلی (primary)

> همچنین ببینید: [`launch --name primary`](reference-command-line-interface-launch)

اگر نام یک نمونه هنگام ایجاد `primary` باشد، می‌تواند وضعیت اصلی را به دست آورد:

```{code-block} text
multipass launch kinetic --name primary
```

برای اطلاعات بیشتر، به [نحوه استفاده از نمونه اصلی](how-to-guides-manage-instances-use-the-primary-instance) مراجعه کنید.
