(how-to-guides-manage-instances-use-an-instance)=
# استفاده از یک نمونه

> هم چنین ببینید: [نمونه](explanation-instance)

این سند روش‌های مختلف استفاده از یک نمونه را نشان می‌دهد.

## باز کردن یک خط فرمان (شل) در داخل یک نمونه

> هم چنین ببینید: [`shell`](reference-command-line-interface-shell)

برای باز کردن یک خط فرمان روی یک نمونه موجود (مثلاً `loving-duck`)، دستور `multipass shell loving-duck` را اجرا کنید. خروجی چیزی شبیه به زیر خواهد بود:

```{code-block} text
Welcome to Ubuntu 26.04 LTS (GNU/Linux 7.0.0-15-generic x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Tue Jun  9 15:54:32 UTC 2026

  System load:  0.4               Processes:             123
  Usage of /:   67.7% of 3.70GB   Users logged in:       0
  Memory usage: 29%               IPv4 address for eth0: 10.97.0.49
  Swap usage:   0%


Expanded Security Maintenance for Applications is not enabled.

0 updates can be applied immediately.

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status

ubuntu@loving-duck:~$
```

اگر نمونه `loving-duck` در وضعیت `Stopped` (متوقف‌شده) یا `Suspended` (تعلیق‌شده) باشد، به‌طور خودکار راه‌اندازی خواهد شد.

اگر هیچ آرگومان به دستور `shell` داده نشود، مولتی‌پاس یک خط فرمان روی نمونه اصلی باز می‌کند (و در صورت وجود نداشتن، آن را ایجاد می‌کند).

همان‌طور که در مثال بالا نشان داده شده است، در نتیجه دستور `shell` یک خط فرمان اوبونتو نمایش داده می‌شود که در آن می‌توانید دستورات را در داخل نمونه اجرا کنید.

برای پایان دادن به نشست، از دستور `logout`، `exit` یا میانبر `Ctrl-D` استفاده کنید.

```{note}
این امکان در رابط کاربری گرافیکی (GUI) نیز فراهم است.
```

## اجرای یک دستور در داخل یک نمونه

> هم چنین ببینید: [`exec`](reference-command-line-interface-exec)

برای اجرای یک دستور منفرد در داخل یک نمونه، نیازی به باز کردن شل نیست. دستور را می‌توان مستقیماً از سیستم میزبان با استفاده از `multipass exec` فراخوانی کرد. برای مثال، دستور `multipass exec loving-duck -- pwd` نتیجه زیر را برمی‌گرداند:

```{code-block} text
/home/ubuntu
```

در این مثال، `/home/ubuntu` خروجی فراخوانی دستور `pwd` روی نمونه `loving-duck` است.

## راه‌اندازی (شروع) یک نمونه

> هم چنین ببینید: [`start`](reference-command-line-interface-start)

یک نمونه موجود که در وضعیت `Stopped` یا `Suspended` قرار دارد را می‌توان با دستور `multipass start` راه‌اندازی کرد؛ برای مثال:

```{code-block} text
multipass start loving-duck
```

شما می‌توانید چندین نمونه را به‌طور هم‌زمان با مشخص کردن نام نمونه‌ها در خط فرمان راه‌اندازی کنید:

```{code-block} text
multipass start loving-duck devoted-lionfish sensible-shark
```

برای راه‌اندازی هم‌زمان تمام نمونه‌های موجود، از گزینه `--all` استفاده کنید:

```{code-block} text
multipass start --all
```

اگر هیچ گزینه‌ای مشخص نشده باشد، دستور `multipass start` نمونه اصلی را راه‌اندازی می‌کند و در صورت نیاز آن را می‌سازد.

```{note}
این امکان در رابط کاربری گرافیکی (GUI) نیز فراهم است.
```

## معلق کردن (Suspend) یک نمونه

> هم چنین ببینید: [`suspend`](reference-command-line-interface-suspend)

یک نمونه را می‌توان با دستور زیر معلق کرد:

```{code-block} text
multipass suspend loving-duck
```

شما می‌توانید چندین نمونه را به‌طور هم‌زمان با مشخص کردن نام نمونه‌ها در خط فرمان معلق کنید:

```{code-block} text
multipass suspend loving-duck devoted-lionfish sensible-shark
```

برای معلق کردن هم‌زمان تمام نمونه‌های در حال اجرا، از گزینه `--all` استفاده کنید:

```{code-block} text
multipass suspend --all
```

اگر هیچ گزینه‌ای مشخص نشده باشد، دستور `multipass suspend` نمونه اصلی را (در صورت وجود و در حال اجرا بودن) معلق می‌کند.

## متوقف کردن (Stop) یک نمونه

> هم چنین ببینید: [`stop`](reference-command-line-interface-stop)

یک نمونه در حال اجرا و معلق‌نشده با دستور زیر متوقف می‌شود:

```{code-block} text
multipass stop loving-duck
```

شما می‌توانید چندین نمونه را به‌طور هم‌زمان با مشخص کردن نام نمونه‌ها در خط فرمان متوقف کنید:

```{code-block} text
multipass stop loving-duck devoted-lionfish sensible-shark
```

برای متوقف کردن هم‌زمان تمام نمونه‌های در حال اجرا، از گزینه `--all` استفاده کنید:

```{code-block} text
multipass stop --all
```

اگر هیچ گزینه‌ای مشخص نشده باشد، دستور `multipass stop` نمونه اصلی را (در صورت وجود و در حال اجرا بودن) متوقف می‌کند.

### متوقف کردن اجباری یک نمونه

اگر دستور `multipass stop` کار نکرد، می‌توانید از آرگومان `--force` برای مجبور کردن نمونه به خاموش شدن فوری استفاده کنید. این کار به‌ویژه زمانی مفید است که ماشین مجازی در وضعیت پاسخ‌گو، ناشناخته یا معلق باشد.

```{code-block} text
multipass stop --force
```

```{caution}
دستور `stop --force` شبیه به کشیدن کابل برق از یک ماشین فیزیکی است — تمام فعالیت‌های محاسباتی را بلافاصله متوقف می‌کند. این کار ممکن است در شرایط خاصی ضروری باشد، اما به‌طور بالقوه می‌تواند منجر به از دست رفتن یا خرابی داده‌ها شود.
```

```{note}
این دستور در رابط کاربری گرافیکی مولتی‌پاس نیز در دسترس است.
```

<!--?TODO: ADD RESTART?-->
