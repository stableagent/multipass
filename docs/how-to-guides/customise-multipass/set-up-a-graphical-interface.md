---
myst:
  html_meta:
    description: نحوه راه‌اندازی یک رابط گرافیکی برای ماشین مجازی مالتی‌پاس، با استفاده از RDP به همراه محیط دسکتاپ و xrdp، یا ارسال X11 از طریق SSH.
---

(how-to-guides-customise-multipass-set-up-a-graphical-interface)=
# راه‌اندازی رابط گرافیکی

```{seealso}

[مشتری گرافیکی (GUI Client)](reference-gui-client)، [راه‌اندازی (launch)](reference-command-line-interface-launch)، [فهرست (list)](reference-command-line-interface-list)، [پوسته (shell)](reference-command-line-interface-shell)، [اطلاعات (info)](reference-command-line-interface-info)، [اجرا (exec)](reference-command-line-interface-exec)،
```

<!-- This document combines
https://discourse.ubuntu.com/t/how-to-use-a-desktop-in-multipass/16229
https://discourse.ubuntu.com/t/how-to-use-stand-alone-windows-in-multipass/16340
-->

<!-- updated thanks to @dan-roscigno's contribution to CODA GitHub issue #128
https://github.com/canonical/open-documentation-academy/issues/128
-->

شما می‌توانید دسکتاپ گرافیکی را به روش‌های مختلفی نمایش دهید. در این سند، دو گزینه را شرح می‌دهیم: پروتکل ریموت دسکتاپ (RDP) و ارسال ساده‌ی X11. روش‌های دیگر شامل VNC و اجرای پوسته‌ی Mir از طریق ارسال X11 می‌شود، همان‌طور که در [یک پوسته‌ی گرافیکی ساده برای ماشین مجازی مالتی‌پاس](https://discourse.ubuntu.com/t/20439) توضیح داده شده است.

## استفاده از RDP

تصاویر (Images) استفاده‌شده توسط مالتی‌پاس به صورت پیش‌فرض با یک دسکتاپ گرافیکی نصب‌شده ارائه نمی‌شوند. به همین دلیل، شما باید یک محیط دسکتاپ (در اینجا ما از `ubuntu-desktop` استفاده می‌کنیم، اما به تعداد طعم‌های اوبونتو گزینه‌های دیگر نیز وجود دارد) به همراه سرور RDP (از `xrdp` استفاده می‌کنیم، اما گزینه‌های دیگری مانند `freerdp` نیز موجودند) را نصب کنید.

```{admonition} پیش‌نیازهای ubuntu-desktop
:class: important

نصب یک محیط دسکتاپ به منابعی بیش از تنظیمات پیش‌فرض نمونه‌ی مالتی‌پاس نیاز دارد. برای راه‌اندازی و اجرای موفقیت‌آمیز یک رابط گرافیکی تحت `ubuntu-desktop`، توصیه می‌شود نمونه‌ای با حداقل **10 گیگابایت** فضای دیسک و **2 گیگابایت** رم داشته باشید.

```

اگر هنوز یک نمونه‌ی مناسب ایجاد نکرده‌اید، دستور زیر را برای راه‌اندازی نمونه‌ای با این الزامات اجرا کنید:

```bash
multipass launch -d 10G -m 2G
```

پس از ایجاد نمونه، باید به نمونه‌ی در حال اجرای مناسب وارد شوید.
با فهرست کردن نمونه‌های خود شروع کنید:

```{code-block} text
multipass list
```

نمونه خروجی:

```{code-block} text
Name                State      IPv4           Image              Mounts  Zone
headbanging-squid   Running    10.49.93.209   Ubuntu 26.04 LTS   0       zone1
```

سپس، یک پوسته (shell) به درون نمونه‌ی در حال اجرا باز کنید:

```{code-block} text
multipass shell headbanging-squid
```

هنگامی که وارد نمونه شدید، دستورات زیر را برای نصب `ubuntu-desktop` و `xrdp` اجرا کنید:

```{code-block} text
sudo apt update
sudo apt install ubuntu-desktop xrdp
```

اکنون به یک کاربر همراه با رمز عبور برای ورود نیاز داریم. یک راه این است که یک رمز عبور برای کاربر پیش‌فرض `ubuntu` تنظیم کنیم:

```{code-block} text
sudo passwd ubuntu
```

از شما خواسته می‌شود که رمز عبور را وارد کرده و دوباره آن را تایید کنید.

کار شما در سمت سرور به پایان رسیده است!

با دستور `exit` از پوسته‌ی اوبونتو روی نمونه‌ی در حال اجرا خارج شوید و آدرس IP را برای اتصال یادداشت کنید. می‌توانید آدرس IP نمونه را در خروجی دستور `multipass list` از مرحله‌ی اول در بالا پیدا کنید، یا همچنین می‌توانید از دستور `multipass info` استفاده کنید.

```{code-block} text
multipass info headbanging-squid
```

نمونه خروجی:

```{code-block} text:
Name:           headbanging-squid
State:          Running
Zone:           zone1
Snapshots:      0
IPv4:           10.49.93.209
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         1
Load:           0.16 0.09 0.08
Disk usage:     2.2GiB out of 9.8GiB
Memory usage:   294.8MiB out of 1.9GiB
Mounts:         --
```

در این مثال، از آدرس IP `10.49.93.209` برای اتصال به سرور RDP روی نمونه استفاده خواهیم کرد.

```{note}
اگر آدرس IP نمونه در خروجی `multipass list` نمایش داده نشد، می‌توانید آن را مستقیماً از داخل نمونه با دستور `ip addr` به دست آورید.
```

`````{tab-set}

````{tab-item} لینوکس (Linux)
:sync: Linux

در لینوکس، برنامه‌هایی مانند Remmina برای تجسم دسکتاپ وجود دارند (مطمئن شوید که بسته‌ی `remmina-plugin-rdp` به همراه `remmina` روی میزبان شما نصب شده است).

برای اجرای مستقیم کلاینت، دستور زیر را اجرا کنید:

```{code-block} text
remmina -c rdp://10.49.93.209
```

سیستم نام کاربری (`ubuntu`) و رمز عبوری را که در بالا تنظیم کرده‌اید درخواست می‌کند و سپس دسکتاپ اوبونتو روی نمونه نمایش داده خواهد شد.

```{figure} /images/multipass-remmina.png
   :width: 690px
   :alt: ورود به سرور RDP با Remmina
```

<!-- Original image on the Asset Manager
![Logging in to the RDP server with Remmina|690x567](https://assets.ubuntu.com/v1/83c7e6d7-multipass-remmina.png)
-->

````

````{tab-item} مک‌اوس (macOS)
:sync: macOS

برای اتصال در مک‌اوس، می‌توانیم از برنامه‌ی «Microsoft Remote Desktop» از فروشگاه اپلیکیشن مک (Mac App Store) استفاده کنیم.

````

````{tab-item} ویندوز (Windows)
:sync: Windows

در ویندوز، می‌توانیم با برنامه‌ی «Remote Desktop Connection» به سرور RDP متصل شویم. در آنجا، آدرس IP ماشین مجازی را وارد می‌کنیم، نشست (session) را روی XOrg تنظیم می‌کنیم و نام کاربری و رمز عبوری را که در مرحله‌ی قبل ایجاد کرده‌ایم وارد می‌کنیم.

````

`````

و کار تمام شد... یک دسکتاپ گرافیکی!

## استفاده از ارسال X11 (X11 forwarding)

ممکن است مواردی پیش بیاید که ما فقط بخواهیم مالتی‌پاس یک برنامه را اجرا کند و فقط همان پنجره را ببینیم، بدون اینکه نیازی به یک دسکتاپ کامل داشته باشیم. مشخص می‌شود که این راه‌اندازی ساده‌تر از رویکرد RDP است، زیرا نیازی نداریم که نمونه‌ی مالتی‌پاس یک دسکتاپ کامل را مستقر کند. در عوض، می‌توانیم از X11 برای اتصال برنامه‌های درون نمونه با قابلیت‌های گرافیکی میزبان استفاده کنیم.

`````{tab-set}

````{tab-item} لینوکس (Linux)
:sync: Linux

لینوکس به طور پیش‌فرض X را اجرا می‌کند، بنابراین هیچ نرم‌افزار اضافه‌ای در میزبان مورد نیاز نیست.

در لینوکس، می‌توانیم از احراز هویت در ارسال X استفاده کنیم تا امنیت کمی بیشتر شود. با این حال، برای جلوگیری از درگیر شدن با `xauth`، از طریق SSH ارسال را انجام می‌دهیم. کاربر ما در میزبان از طریق SSH به نمونه‌ی مالتی‌پاس وارد می‌شود تا بتوانیم پارامترهای اضافی را به آن ارسال کنیم.

برای امکان‌پذیر شدن این امر، کلید عمومی خود را که در `~/.ssh/id_rsa.pub` ذخیره شده است، به فهرست کلیدهای مجاز نمونه، در فایل `~/.ssh/authorized_keys` کپی کنید. به یاد داشته باشید که نام نمونه‌ی استفاده‌شده در مثال را با نام خود جایگزین کنید:

```{code-block} text
multipass exec headbanging-squid -- bash -c "echo `cat ~/.ssh/id_rsa.pub` >> ~/.ssh/authorized_keys"
```

```{note}
اگر فایل `~/.ssh/id_rsa.pub` وجود ندارد، به این معنی است که باید کلیدهای SSH خود را ایجاد کنید. از `ssh-keygen` برای ایجاد آن‌ها استفاده کنید و سپس دستور قبلی را دوباره اجرا کنید.
```

آدرس IP نمونه را با استفاده از `multipass info headbanging-squid` بررسی کنید. در نهایت، با استفاده از دستور زیر و ارسال X، به نمونه وارد شوید (`xx.xx.xx.xx` را با آدرس IP به دست آمده در بالا جایگزین کنید):

```{code-block} text
ssh -X ubuntu@xx.xx.xx.xx
```

تنظیمات را با اجرای یک برنامه دلخواه روی نمونه آزمایش کنید؛ برای مثال:

```{code-block} text
sudo apt -y install x11-apps
xlogo &
```

```{figure} /images/multipass-xlogo.png
   :width: 420px
   :alt: لوگوی X روی لینوکس
```

<!-- Original image on the Asset Manager
![Xlogo on Linux|420x455](https://assets.ubuntu.com/v1/657475f0-multipass-xlogo.png)
-->

یک پنجره‌ی کوچک حاوی لوگوی X ظاهر خواهد شد. کار تمام است!

````

````{tab-item} مک‌اوس (macOS)
:sync: macOS

اولین قدم در مک این است که مطمئن شویم یک سرور X در حال اجرا است. ساده‌ترین راه نصب [XQuartz](https://www.xquartz.org) است.

هنگامی که سرور X در حال اجرا است، رویه‌ی کار برای مک‌اوس مشابه لینوکس است.

```{note}
نکته برای کاربران اپل سیلیکون (Apple Silicon): برخی از برنامه‌هایی که به OpenGL نیاز دارند از طریق ارسال X11 کار نخواهند کرد.
```

````

````{tab-item} ویندوز (Windows)
:sync: Windows

ویندوز هیچ شناختی از X ندارد، بنابراین باید یک سرور X نصب کنیم. در اینجا از [VcXsrv](https://sourceforge.net/projects/vcxsrv/) استفاده خواهیم کرد. گزینه‌های دیگر می‌توانند [Xming](http://www.straightrunning.com/XmingNotes/) (نسخه‌های جدیدتر پولی هستند، اما نسخه‌های قدیمی‌تر را هنوز می‌توان به صورت رایگان از [سایت SourceForge آن‌ها](https://sourceforge.net/projects/xming/) دانلود کرد) یا نصب یک سرور X در [Cygwin](https://cygwin.com/) باشند.

بنابراین اولین قدم نصب VcXsrv و اجرای سرور X از طریق گزینه‌ی تازه ایجاد شده در منوی شروع «XLaunch» خواهد بود. برخی گزینه‌ها نمایش داده خواهند شد. در صفحه اول، «Multiple windows» را انتخاب کرده و شماره‌ی نمایشگر (display number) را تنظیم کنید؛ رها کردن آن روی 1- یک گزینه‌ی امن است. دکمه‌ی «Next» شما را به پنجره‌ی «Client startup» هدایت می‌کند، جایی که باید «Start no client» را انتخاب کنید. روی «Next» کلیک کنید تا به صفحه‌ی «Extra settings» بروید، جایی که باید گزینه‌ی «Disable access control» را فعال کنید. هنگامی که روی «Next» کلیک می‌کنید، به شما این امکان داده می‌شود که تنظیمات را ذخیره کنید و در نهایت می‌توانید سرور X را راه‌اندازی کنید.

یک آیکون در نوار وظیفه (dock) ظاهر خواهد شد: کار شما با سرور X به پایان رسیده است!

برای پیکربندی کلاینت (یعنی نمونه‌ی مالتی‌پاس) به آدرس IP میزبان نیاز خواهید داشت؛ می‌توانید آن را با دستور کنسول `ipconfig` به دست آورید.

سپس، نمونه را راه‌اندازی کرده و متغیر محیطی `DISPLAY` را روی نمایشگر سرور روی IP میزبان تنظیم کنید (`xx.xx.xx.xx` را با آدرس IP به دست آمده در بالا جایگزین کنید):

```{code-block} text
export DISPLAY=xx.xx.xx.xx:0.0
```

کار شما تمام شده است و اکنون می‌توانید ارسال را با اجرای یک برنامه‌ی دلخواه روی نمونه آزمایش کنید؛ برای مثال:

```{code-block} text
sudo snap install firefox
firefox &
```

```{figure} /images/multipass-windows-desktop-firefox.jpeg
   :width: 690px
   :alt: فایرفاکس در حال اجرا روی یک نمونه‌ی مالتی‌پاس
```

<!-- Original image on the Asset Manager
![Firefox running on a Multipass instance|690x388](https://assets.ubuntu.com/v1/82019ef0-multipass-windows-desktop-firefox.jpeg)
-->

````

`````

<!-- Discourse contributors
<small>**Contributors:** @andreitoterman , @luisp , @ricab , @gzanchi @dan-roscigno </small>
-->
