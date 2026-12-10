(tutorial-getting-started)=
# شروع کار با مولتی‌پاس (Multipass)

<!-- Merged contributions by @bagustris and @pitifulpete on the Open Documentation Academy -->

مولتی‌پاس ابزاری انعطاف‌پذیر و قدرتمند است که می‌تواند برای اهداف گوناگونی استفاده شود. در ساده‌ترین شکل، می‌توانید از آن برای ایجاد و حذف سریع ماشین‌های مجازی اوبونتو (اینستانس‌ها) روی هر دستگاه میزبان (Host) استفاده کنید. همچنین می‌توانید از مولتی‌پاس برای ساخت یک مینی‌کلود محلی روی لپ‌تاپ خود جهت تست و توسعه برنامه‌های ابری چند اینستانسی یا مبتنی بر کانتینر بهره ببرید.

این آموزش به شما کمک می‌کند تا نحوه کارکرد مولتی‌پاس و مهارت‌های لازم برای استفاده از ویژگی‌های اصلی آن را درک کنید.

## نصب مولتی‌پاس

مولتی‌پاس برای لینوکس، مک‌اواس و ویندوز در دسترس است. برای نصب آن روی سیستم‌عامل دلخواه خود، لطفاً دستورالعمل‌های موجود در بخش [نحوه نصب مولتی‌پاس](/how-to-guides/install-multipass) را دنبال کنید.

```{note}
تب مربوط به سیستم‌عامل خود (مثلاً لینوکس) را انتخاب کنید تا محتوای مرتبط در هر بخش نمایش داده شود. این انتخاب تا زمانی که سیستم‌عامل دیگری را از منوی کشویی انتخاب نکنید، باقی خواهد ماند.
```

## ایجاد و استفاده از یک اینستانس پایه

`````{tab-set}

````{tab-item} لینوکس
:sync: Linux

مولتی‌پاس را از لانچر برنامه‌ها اجرا کنید. در اوبونتو، کلید Super را فشار داده و کلمه "Multipass" را تایپ کنید، یا مولتی‌پاس را در پنل Applications در پایین سمت چپ دسکتاپ پیدا کنید.

```{figure} /images/tutorial/mp-linux-1.png
   :width: 800px
   :alt: پیدا کردن مولتی‌پاس در پنل برنامه‌ها
```

<!-- Original image on the Asset Manager
![|800x450](https://assets.ubuntu.com/v1/949aa05e-mp-linux-1.png)
-->

پس از اجرای برنامه، باید آیکون سینی سیستم (Tray Icon) مولتی‌پاس را در قسمت بالا سمت راست صفحه مشاهده کنید.

```{figure} /images/tutorial/mp-linux-2.png
   :width: 688px
   :alt: آیکون سینی سیستم مولتی‌پاس
```

<!--
![|688x52](https://assets.ubuntu.com/v1/5ec546da-mp-linux-2.png)
-->

روی آیکون مولتی‌پاس کلیک کرده و گزینه **Open Shell** را انتخاب کنید.

```{figure} /images/tutorial/mp-linux-2a.png
   :width: 286px
   :alt: آیکون سینی سیستم مولتی‌پاس - انتخاب گزینه "Open shell"
```

<!--
![|286x274](https://assets.ubuntu.com/v1/3ecc5e7d-mp-linux-2a.png)
-->

کلیک کردن روی این دکمه کارهای زیادی را در پس‌زمینه انجام می‌دهد:
* یک ماشین مجازی (اینستانس) جدید به نام `primary` با ۱ گیگابایت رم، ۵ گیگابایت دیسک و ۱ پردازنده مرکزی (CPU) ایجاد می‌کند. همچنین ببینید: {ref}`primary-instance`
* جدیدترین نسخه پشتیبانی بلندمدت (LTS) اوبونتو را روی آن اینستانس نصب می‌کند.
* پوشه `$HOME` شما را درون اینستانس مانت (Mount) می‌کند.
* یک شل (Shell) به درون اینستانس باز می‌کند که با خط فرمان `ubuntu@primary` مشخص می‌شود.

<!-- note added for https://github.com/canonical/multipass/issues/3537 -->

```{caution}
اگر پوشه خانه (Home) محلی شما با استفاده از `fscrypt` رمزگذاری شده است و هنگام مانت خودکار آن در داخل اینستانس اصلی خود در دسترسی به محتویات آن دچار مشکل هستید، به بخش [مانت کردن یک پوشه خانه رمزگذاری‌شده](/how-to-guides/troubleshoot/mount-an-encrypted-home-folder) مراجعه کنید.
```

شما می‌توانید بخش‌هایی از این موارد را در خروجی زیر مشاهده کنید:

```{code-block} text
Launched: primary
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

ubuntu@primary:~$
```

بیایید آن را تست کنیم. همان‌طور که آموختید، مرحله قبل به طور خودکار پوشه `$HOME` شما را در اینستانس مانت کرد. از این ویژگی برای اشتراک‌گذاری داده‌ها با اینستانس خود استفاده کنید. به طور مشخص، یک پوشه جدید به نام `Multipass_Files` در پوشه `$HOME` خود ایجاد کنید:

```{figure} /images/tutorial/mp-linux-3.png
   :width: 720px
   :alt: ایجاد پوشه جدید "Multipass_Files"
```

<!--
![|720x405](https://assets.ubuntu.com/v1/fbfc8304-mp-linux-3.png)
-->

همان‌طور که می‌بینید، یک فایل `README.md` به پوشه اشتراک‌گذاری‌شده اضافه شده است. وجود پوشه را بررسی کرده و فایل را از اینستانس جدید خود بخوانید:

```{code-block} text
cd ./Home/Multipass_Files/
cat README.md
```

نمونه خروجی:

```{code-block} text
## Shared Folder

This folder could be a great place to keep files that need to be accessed by both your host machine and Ubuntu VM!
```

````

````{tab-item} مک‌اواس
:sync: macOS

مولتی‌پاس را از لانچر برنامه‌ها اجرا کنید. در مک‌اواس، لانچر برنامه‌ها را باز کرده، کلمه "Multipass" را تایپ کنید و برنامه را اجرا نمایید.

```{figure} /images/tutorial/mp-macos-1.png
   :width: 720px
   :alt: اجرای برنامه مولتی‌پاس
```

<!--
![|720x451](https://assets.ubuntu.com/v1/a4ff7fad-mp-macos-1.png)
-->

پس از اجرای برنامه، باید آیکون سینی سیستم مولتی‌پاس را در قسمت بالا سمت راست صفحه مشاهده کنید.

```{figure} /images/tutorial/mp-macos-2.png
   :width: 684px
   :alt: آیکون سینی سیستم مولتی‌پاس
```

<!--
![|684x48](https://assets.ubuntu.com/v1/42bb4ccb-mp-macos-2.png)
-->

روی آیکون مولتی‌پاس کلیک کرده و گزینه **Open Shell** را انتخاب کنید.

```{figure} /images/tutorial/mp-macos-3.png
   :width: 304px
   :alt: آیکون سینی سیستم مولتی‌پاس - انتخاب گزینه "Open shell"
```

<!--
![|304x352](https://assets.ubuntu.com/v1/eb92083a-mp-macos-3.png)
-->

کلیک کردن روی این دکمه کارهای زیادی را در پس‌زمینه انجام می‌دهد:

* یک ماشین مجازی (اینستانس) جدید به نام "primary" با ۱ گیگابایت رم، ۵ گیگابایت دیسک و ۱ پردازنده مرکزی ایجاد می‌کند.
* جدیدترین نسخه LTS اوبونتو را روی آن اینستانس نصب می‌کند.
* پوشه `$HOME` شما را درون اینستانس مانت می‌کند.
* یک شل به درون اینستانس باز می‌کند که با خط فرمان `ubuntu@primary` مشخص می‌شود.

شما می‌توانید بخش‌هایی از این موارد را در خروجی زیر مشاهده کنید:

```{code-block} text
Launched: primary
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

ubuntu@primary:~$
```

بیایید آن را آزمایش کنیم. همان‌طور که آموختید، مرحله قبل به طور خودکار پوشه `$HOME` شما را در اینستانس مانت کرد. از این قابلیت برای اشتراک‌گذاری داده‌ها با اینستانس خود استفاده کنید. به طور مشخص، یک پوشه جدید به نام `Multipass_Files` در پوشه `$HOME` خود ایجاد کنید.

```{figure} /images/tutorial/mp-macos-4.png
   :width: 720px
   :alt: ایجاد پوشه جدید "Multipass_Files"
```

<!--
![|720x329](https://assets.ubuntu.com/v1/5867fb49-mp-macos-4.png)
-->

همان‌طور که می‌بینید، یک فایل `README.md` به پوشه اشتراک‌گذاری‌شده اضافه شده است. وجود پوشه را بررسی کرده و فایل را از اینستانس جدید خود بخوانید:

```{code-block} text
ubuntu@primary:~$ cd ./Home/Multipass_Files/
ubuntu@primary:~/Home/Multipass_Files$ cat README.md
## Shared Folder

This folder could be a great place to keep files that need to be accessed by both your host machine and Ubuntu VM!

ubuntu@primary:~/Home/Multipass_Files$
```

````

````{tab-item} ویندوز
:sync: Windows

مولتی‌پاس را از لانچر برنامه‌ها اجرا کنید. کلید Windows را فشار داده و کلمه "Multipass" را تایپ کنید، سپس برنامه را اجرا نمایید.

```{figure} /images/tutorial/mp-windows-1.png
   :width: 720px
   :alt: اجرای برنامه مولتی‌پاس
```

<!--
![|720x625](https://assets.ubuntu.com/v1/50b86111-mp-windows-1.png)
-->

پس از اجرای برنامه، باید آیکون سینی سیستم مولتی‌پاس را در قسمت پایین سمت راست صفحه مشاهده کنید (ممکن است لازم باشد روی فلش کوچکی که در آنجا قرار دارد کلیک کنید).

```{figure} /images/tutorial/mp-windows-2.png
   :width: 429px
   :alt: آیکون سینی سیستم مولتی‌پاس
```

<!--
![|429x221](https://assets.ubuntu.com/v1/8c28e82a-mp-windows-2.png)
-->

روی آیکون مولتی‌پاس کلیک کرده و گزینه **Open Shell** را انتخاب کنید.

```{figure} /images/tutorial/mp-windows-3.png
   :width: 423px
   :alt: آیکون سینی سیستم مولتی‌پاس - انتخاب گزینه "Open shell"
```

<!--
![|423x241](https://assets.ubuntu.com/v1/33a6bf4d-mp-windows-3.png)
-->

کلیک کردن روی این دکمه کارهای زیادی را در پس‌زمینه انجام می‌دهد:
* ابتدا، یک ماشین مجازی (اینستانس) جدید به نام "primary" با ۱ گیگابایت رم، ۵ گیگابایت دیسک و ۱ پردازنده مرکزی ایجاد می‌کند.
* سپس، جدیدترین نسخه LTS اوبونتو را روی آن اینستانس نصب می‌کند.
* در نهایت، یک شل به درون اینستانس باز می‌کند که با خط فرمان `ubuntu@primary` مشخص می‌شود.

شما می‌توانید بخش‌هایی از این موارد را در خروجی زیر مشاهده کنید:

```{code-block} text
Launched: primary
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

ubuntu@primary:~$
```

چند دستور لینوکس را امتحان کنید تا ببینید با چه محیطی کار می‌کنید.

```{code-block} text
ubuntu@primary:~$ free
               total        used        free      shared  buff/cache   available
Mem:          925804      203872      362484         916      359448      582120
Swap:              0           0           0
ubuntu@primary:~$ df
Filesystem       1K-blocks    Used  Available Use% Mounted on
tmpfs                92584     912      91672   1% /run
/dev/sda1          4893836 1477300    3400152  31% /
tmpfs               462900       0     462900   0% /dev/shm
tmpfs                 5120       0       5120   0% /run/lock
/dev/sda15          106858    5329     101529   5% /boot/efi
tmpfs                92580       4      92576   1% /run/user/1000
```

````

`````

تبریک می‌گویم، شما اولین اینستانس خود را دریافت کردید!

این اینستانس زمانی که فقط به یک ماشین مجازی سریع اوبونتو نیاز دارید بسیار عالی است، اما فرض کنید یک اینستانس سفارشی‌تر می‌خواهید، چگونه می‌توانید این کار را انجام دهید؟ مولتی‌پاس در آنجا نیز به کمک شما می‌آید.

```{dropdown} تمرین‌های اختیاری

تمرین ۱:
هنگامی که گزینه Open Shell را انتخاب می‌کنید، آنچه در پس‌زمینه اتفاق می‌افتد معادل دستورات خط فرمان `multipass launch --name primary` و به دنبال آن `multipass shell` است. یک ترمینال باز کنید و `multipass shell` را امتحان کنید (اگر مراحل بالا را دنبال نکرده‌اید، ابتدا باید دستور `launch` را اجرا کنید).

تمرین ۲:
در مولتی‌پاس، یک اینستانس با نام "primary" دارای امتیاز ویژه است. یعنی به عنوان آرگومان پیش‌فرض دستور `multipass shell` و در کنار سایر قابلیت‌ها عمل می‌کند. در اینستانس‌های مختلف ترمینال، دستورات `multipass shell primary` و `multipass shell` را بررسی کنید. هر دو دستور باید نتیجه یکسانی بدهند.
```

## ایجاد یک اینستانس سفارشی

مولتی‌پاس ویژگی فوق‌العاده‌ای برای کمک به شما در شروع ایجاد اینستانس‌های سفارشی دارد. یک ترمینال باز کنید و دستور `multipass images` را اجرا کنید. نتیجه، لیستی از ایمیج‌هایی را که در حال حاضر می‌توانید از طریق مولتی‌پاس راه‌اندازی کنید، نشان می‌دهد.

```{code-block} text
$ multipass images
Image             Aliases                     Version          Description
22.04             jammy                       20261004         Ubuntu 22.04 LTS
24.04             noble                       20260926         Ubuntu 24.04 LTS
26.04             resolute,lts,ubuntu         20260927         Ubuntu 26.04 LTS
debian            trixie                      20261001         Debian 13
fedora                                        20260422         Fedora 44
```

`````{tab-set}

````{tab-item} لینوکس
:sync: Linux

با تایپ کردن دستور `multipass launch resolute` یک اینستانس در حال اجرای اوبونتو ۲۶.۰۴ ("Resolute Raccoon") را راه‌اندازی کنید:

```{code-block} text
$ multipass launch resolute
Launched: coherent-croaker
```

اکنون، شما یک اینستانس در حال اجرا دارید که نام آن به طور تصادفی توسط مولتی‌پاس تعیین شده است. در این مورد، نام آن "coherent-croaker" گذاشته شده است.

می‌توانید با اجرای دستور زیر، اطلاعات پایه‌ای درباره اینستانس جدید خود را بررسی کنید:

```{code-block} text
$ multipass exec coherent-croaker -- lsb_release -a
No LSB modules are available.
Distributor ID:   Ubuntu
Description:      Ubuntu 26.04 LTS
Release:          26.04
Codename:         resolute
```

این دستور به مولتی‌پاس می‌گوید که دستور `lsb_release -a` را روی اینستانس "coherent-croaker" اجرا کند.

اکنون، یک اینستانس دیگر راه‌اندازی کنید و نام، حافظه، دیسک و پردازنده‌های مرکزی خاص آن را با اجرای این دستور تنظیم کنید:

`multipass launch lts --name ltsInstance --memory 2G --disk 10G --cpus 2`

می‌توانید با اجرای دستور `multipass info ltsInstance` تأیید کنید که اینستانس جدید دارای مشخصات مورد نیاز شما است.

```{code-block} text
$ multipass info ltsInstance
Name:           ltsInstance
State:          Running
IPv4:           10.110.66.139
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         2
Load:           1.11 0.36 0.12
Disk usage:     1.4GiB out of 9.5GiB
Memory usage:   170.4MiB out of 1.9GiB
Mounts:         --
```

````

````{tab-item} مک‌اواس
:sync: macOS

با تایپ کردن دستور `multipass launch resolute` یک اینستانس در حال اجرای اوبونتو ۲۶.۰۴ ("Resolute Raccoon") را راه‌اندازی کنید:

```{code-block} text
$ multipass launch resolute
Launched: coherent-croaker
```

اکنون، شما یک اینستانس در حال اجرا دارید که نام آن به طور تصادفی توسط مولتی‌پاس تعیین شده است. در این مورد، نام آن "coherent-croaker" گذاشته شده است.

می‌توانید با اجرای دستور زیر، اطلاعات پایه‌ای درباره اینستانس جدید خود را بررسی کنید:

```{code-block} text
$ multipass exec coherent-croaker -- lsb_release -a
No LSB modules are available.
Distributor ID:   Ubuntu
Description:      Ubuntu 26.04 LTS
Release:          26.04
Codename:         resolute
```

این دستور به مولتی‌پاس می‌گوید که دستور `lsb_release -a` را روی اینستانس "coherent-croaker" اجرا کند.

اکنون، یک اینستانس دیگر راه‌اندازی کنید و نام، حافظه، دیسک و پردازنده‌های مرکزی خاص آن را با اجرای این دستور تنظیم کنید:

`multipass launch lts --name ltsInstance --memory 2G --disk 10G --cpus 2`

می‌توانید با اجرای دستور `multipass info ltsInstance` تأیید کنید که اینستانس جدید دارای مشخصات مورد نیاز شما است.

```{code-block} text
$ multipass info ltsInstance
Name:           ltsInstance
State:          Running
IPv4:           10.110.66.139
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         2
Load:           1.11 0.36 0.12
Disk usage:     1.4GiB out of 9.5GiB
Memory usage:   170.4MiB out of 1.9GiB
Mounts:         --
```

````

````{tab-item} ویندوز
:sync: Windows

با تایپ کردن دستور `multipass launch resolute` یک اینستانس در حال اجرای اوبونتو ۲۶.۰۴ ("Resolute Raccoon") را راه‌اندازی کنید:

```{code-block} text
C:\WINDOWS\system32> multipass launch resolute
Launched: coherent-croaker
```

اکنون، شما یک اینستانس در حال اجرا دارید که نام آن به طور تصادفی توسط مولتی‌پاس تعیین شده است. در این مورد، نام آن "coherent-croaker" گذاشته شده است.

می‌توانید با اجرای دستور زیر، اطلاعات پایه‌ای درباره اینستانس جدید خود را بررسی کنید:

```{code-block} text
C:\WINDOWS\system32> multipass exec coherent-croaker -- lsb_release -a
No LSB modules are available.
Distributor ID:   Ubuntu
Description:      Ubuntu 26.04 LTS
Release:          26.04
Codename:         resolute
```

این دستور به مولتی‌پاس می‌گوید که دستور `lsb_release -a` را روی اینستانس "coherent-croaker" اجرا کند.

اکنون، یک اینستانس دیگر راه‌اندازی کنید و نام، حافظه، دیسک و پردازنده‌های مرکزی خاص آن را با اجرای این دستور تنظیم کنید:

`multipass launch lts --name ltsInstance --memory 2G --disk 10G --cpus 2`

می‌توانید با اجرای دستور `multipass info ltsInstance` تأیید کنید که اینستانس جدید دارای مشخصات مورد نیاز شما است.

```{code-block} text
C:\WINDOWS\system32> multipass info ltsInstance
Name:           ltsInstance
State:          Running
IPv4:           10.110.66.139
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         2
Load:           1.11 0.36 0.12
Disk usage:     1.4GiB out of 9.5GiB
Memory usage:   170.4MiB out of 1.9GiB
Mounts:         --
```

````

`````

## مدیریت اینستانس‌ها

احتمالاً پس از استفاده از اینستانس "coherent-croaker" برای مدتی، تصمیم می‌گیرید آن را با اجرای دستور زیر حذف کنید:

`multipass delete coherent-croaker`


`````{tab-set}

````{tab-item} لینوکس
:sync: Linux

شما تعداد زیادی اینستانس ایجاد و حذف کرده‌اید. وقت آن است که دستور `multipass list` را اجرا کنید تا اینستانس‌هایی را که در حال حاضر دارید مشاهده کنید.

```{code-block} text
$ multipass list
Name               State     IPv4            Image              Mounts  Zone
primary            Running   10.110.66.242   Ubuntu 26.04 LTS   1       zone1
ltsInstance        Running   10.110.66.139   Ubuntu 26.04 LTS   0       zone1
```

نتیجه نشان می‌دهد که شما دو اینستانس در حال اجرا دارید، اینستانس "primary" و ماشین LTS با مشخصات سفارشی.

````

````{tab-item} مک‌اواس
:sync: macOS

شما تعداد زیادی اینستانس ایجاد و حذف کرده‌اید. وقت آن است که دستور `multipass list` را اجرا کنید تا اینستانس‌هایی را که در حال حاضر دارید مشاهده کنید.

```{code-block} text
$ multipass list
Name               State     IPv4            Image              Mounts  Zone
primary            Running   10.110.66.242   Ubuntu 26.04 LTS   1       zone1
ltsInstance        Running   10.110.66.139   Ubuntu 26.04 LTS   0       zone1
```

نتیجه نشان می‌دهد که شما دو اینستانس در حال اجرا دارید، اینستانس "primary" و ماشین LTS با مشخصات سفارشی.

````

````{tab-item} ویندوز
:sync: Windows

شما تعداد زیادی اینستانس ایجاد و حذف کرده‌اید. وقت آن است که دستور `multipass list` را اجرا کنید تا اینستانس‌هایی را که در حال حاضر دارید مشاهده کنید.

```{code-block} text
C:\WINDOWS\system32> multipass list
Name               State     IPv4            Image              Mounts  Zone
primary            Running   10.110.66.242   Ubuntu 26.04 LTS   0       zone1
ltsInstance        Running   10.110.66.139   Ubuntu 26.04 LTS   0       zone1
```

نتیجه نشان می‌دهد که شما دو اینستانس در حال اجرا دارید، اینستانس "primary" و ماشین LTS با مشخصات سفارشی.

````

`````

اکنون چند روش برای ایجاد، سفارشی‌سازی و حذف یک اینستانس را مشاهده کرده‌اید. وقت آن است که آن اینستانس‌ها را به کار بگیرید!

## به کارگیری اینستانس‌ها: اجرای یک وب‌سور فراتر (ساده)

بیایید یک مثال کاربردی از آنچه می‌توانید با اینستانس‌های مولتی‌پاس خود انجام دهید را ببینیم. یکی از راه‌های به‌کارگیری اینستانس مولتی‌پاس، اجرای یک وب‌سرویس محلی (Web Server) در آن است.

به اینستانس LTS سفارشی‌سازی‌شده خود بازگردید. آدرس IP آن را که هنگام اجرای `multipass list` نمایان شد، یادداشت کنید. سپس دستور `multipass shell ltsInstance` را اجرا کنید تا یک شل در اینستانس باز شود.

از طریق شل، می‌توانید اجرا کنید:

```{code-block} text
sudo apt update

sudo apt install apache2
```

یک مرورگر باز کنید و آدرس IP اینستانس خود را در نوار آدرس تایپ کنید. اکنون باید صفحه اصلی پیش‌فرض آپاچی (Apache) را ببینید.

<!-- This used to be platform dependent but that does not make sense... -->

```{figure} /images/tutorial/mp-apache.png
   :width: 720px
   :alt: صفحه اصلی پیش‌فرض آپاچی
```

<!-- Original image on the Asset Manager
![|720x545](https://assets.ubuntu.com/v1/e106f7f9-mp-linux-4.png)
-->


در همین سادگی، شما یک وب‌سرویس را در یک اینستانس مولتی‌پاس در حال اجرا دارید!

می‌توانید از این وب‌سرویس به صورت محلی برای هر نوع توسعه یا تست محلی استفاده کنید. با این حال، اگر می‌خواهید از اینترنت (مثلاً یک کامپیوتر دیگر) به این وب‌سرویس دسترسی داشته باشید، به یک اینستانس نیاز دارید که در معرض شبکه خارجی قرار گرفته باشد.

## گام‌های بعدی

تبریک می‌گویم! اکنون می‌توانید به طور ماهرانه‌ای از مولتی‌پاس استفاده کنید.

موارد بیشتری برای یادگیری درباره مولتی‌پاس و قابلیت‌های آن وجود دارد. برای ایده‌ها و کمک به پروژه‌تان، [راهنمای کاربردی](/how-to-guides/index) ما را بررسی کنید. در صفحات [توضیحات](/explanation/index) و [مرجع](/reference/index) ما می‌توانید تعاریف مفاهیم کلیدی، مرجع کامل دستورات CLI، گزینه‌های تنظیمات و موارد بیشتر را بیابید.

به گفتگوها در [انجمن مولتی‌پاس](https://discourse.ubuntu.com/c/project/multipass/21/) بپیوندید و به ما اطلاع دهید که با اینستانس‌های خود چه کارهایی انجام می‌دهید!

<!-- Discourse contributors
<small>**Contributors:** @nhart, @saviq, @townsend, @andreitoterman, @tmihoc, @luisp, @ricab, @sharder996, @georgeliaojia, @mscho7969, @itecompro, @mr-cal, @sally-makin, @gzanchi, @bagustris , @pitifulpete </small>
-->

<!-- Hiding for now, this will be useful to have when we have more than one tutorial.
When that's the case, the title of the page also needs to change to "Tutorials".

```{toctree}
:hidden:
:titlesonly:
:maxdepth: 2
:glob:
```
-->