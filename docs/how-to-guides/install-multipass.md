---
myst:
  html_meta:
    description: نحوه نصب مالتی‌پاس روی لینوکس، مک‌اواس و ویندوز، و نحوه ارتقا یا حذف نصب آن در هر پلتفرم.
---

(how-to-guides-install-multipass)=
# نصب مالتی‌پاس

<!-- This page combines the 3 different how-to pages ([Linux](/), [macOS](/), [Windows](/)) into a single page, using conditional tabs. -->

<!-- Merged contributions by @bagustris on the Open Documentation Academy -->

این راهنما نحوه نصب و مدیریت مالتی‌پاس را روی سیستم شما توضیح می‌دهد.

```{note}
تب مربوط به سیستم‌عامل خود (مثلاً لینوکس) را انتخاب کنید تا محتوای مرتبط در هر بخش نمایش داده شود. انتخاب شما تا زمانی که سیستم‌عامل دیگری را از منوی کشویی انتخاب کنید، حفظ خواهد شد.
```
(install-multipass-prerequisites)=
## بررسی پیش‌نیازها

`````{tab-set}

````{tab-item} Linux
:sync: Linux

مالتی‌پاس برای لینوکس به صورت یک [بسته اسنپ (snap package)](https://snapcraft.io/docs/) منتشر می‌شود و در [فروشگاه اسنپ (Snap Store)](https://snapcraft.io/multipass) در دسترس است. قبل از اینکه بتوانید از آن استفاده کنید، باید [`snapd` را نصب کنید](https://snapcraft.io/docs/tutorials/install-the-daemon/). `snapd` به طور پیش‌فرض در اوبونتو گنجانده شده است.

````

````{tab-item} macOS
:sync: macOS

بک‌اند پیش‌فرض روی مک‌اواس `qemu` است که فریم‌ورک هایپروایزر اپل را پوشش می‌دهد. شما می‌توانید از هر مک (بر پایه تراشه‌های سری M یا اینتل) با **macOS 14 Sonoma یا جدیدتر** استفاده کنید.

````

````{tab-item} Windows
:sync: Windows

مالتی‌پاس از ویندوز ۱۰ یا ۱۱ در نسخه‌های Home، Pro و Enterprise پشتیبانی می‌کند. حداقل نسخه مورد نیاز **۱۸۰۹** («به‌روزرسانی اکتبر ۲۰۱۸») است. شما باید [قابلیت پلتفرم ماشین مجازی (Virtual Machine Platform feature)](https://support.microsoft.com/en-us/windows/experience/enable-virtualization-on-windows) را فعال کرده باشید.

````

`````

## نصب

`````{tab-set}

````{tab-item} Linux
:sync: Linux

برای نصب مالتی‌پاس، دستور زیر را اجرا کنید:

```{code-block} text
snap install multipass
```

همچنین می‌توانید برای دریافت آخرین نسخه توسعه‌یافته از کانال `edge` استفاده کنید:

```{code-block} text
snap install multipass --edge
```

مطمئن شوید که عضوی از گروهی هستید که مالتی‌پاس به سوکت آن دسترسی نوشتن می‌دهد (در اینجا `sudo`، اما بسته به توزیع شما ممکن است `wheel` یا `admin` نیز باشد).

1. این دستور را اجرا کنید تا بررسی کنید کدام گروه توسط سوکت مالتی‌پاس استفاده می‌شود:
   ```{code-block} text
   ls -l /var/snap/multipass/common/multipass_socket
   ```
   خروجی مشابه موارد زیر خواهد بود:
   ```{code-block} text
   srw-rw---- 1 root sudo 0 Dec 19 09:47 /var/snap/multipass/common/multipass_socket
   ```

2. دستور `groups` را اجرا کنید تا مطمئن شوید عضو آن گروه هستید (در مثال ما، "sudo"):

   ```{code-block} text
   groups | grep sudo
   ```

   خروجی مشابه موارد زیر خواهد بود:

   ```{code-block} text
   adm cdrom sudo dip plugdev lpadmin
   ```

می‌توانید با استفاده از دستور `snap info` اطلاعات بیشتری درباره بسته اسنپ مشاهده کنید:

```{code-block} text
snap info multipass
```

برای مثال:

```{code-block} text
name:      multipass
summary:   Instant cloud VMs
publisher: Canonical✓
store-url: https://snapcraft.io/multipass
contact:   https://github.com/canonical/multipass/issues/new
license:   GPL-3.0
description: |
  Multipass is a tool to launch and manage VMs on Windows, Mac and Linux that simulates a cloud
  environment with support for cloud-init. Get on-demand cloud VMs with clean integration to your IDE
  and version control on your native platform.
  ...
commands:
  - multipass.gui
  - multipass
services:
  multipass.multipassd: simple, enabled, active
snap-id:      mA11087v6dR3IEcQLgICQVjuvhUUBUKM
tracking:     latest/candidate
refresh-date: 5 days ago, at 10:13 CEST
channels:
  latest/stable:    1.3.0                 2020-06-17 (2205) 228MB -
  latest/candidate: 1.3.0                 2020-06-17 (2205) 228MB -
  latest/beta:      1.3.0-dev.17+gf89e1db 2020-04-28 (2019) 214MB -
  latest/edge:      1.4.0-dev.83+g149f10a 2020-06-17 (2216) 228MB -
installed:          1.3.0                            (2205) 228MB -
```

````

````{tab-item} macOS
:sync: macOS

```{note}
برای تکمیل نصب به یک حساب کاربری با دسترسی‌های مدیریتی (Administrator) نیاز خواهید داشت.
```

آخرین برنامه نصب (Installer) را از [صفحه دانلود ما](https://canonical.com/multipass/download/macos) دانلود کنید. همچنین می‌توانید نسخه‌های پیش‌انتشار را از صفحه [انتشار‌های گیتهاب (GitHub releases)](https://github.com/canonical/multipass/releases/) دریافت کنید، به دنبال بسته `.pkg` باشید.

برنامه نصب دانلودشده را اجرا کنید و مراحل راهنما را دنبال کنید.

```{figure} /images/multipass-installer-macos.png
   :width: 658px
   :alt: برنامه نصب مالتی‌پاس روی مک‌اواس
```

<!-- Original image on the Asset Manager
![Multipass installer on macOS|658x475](https://assets.ubuntu.com/v1/ac6f638d-multipass-installer-macos.png)
-->

````

````{tab-item} Windows
:sync: Windows

```{note}
باید قابلیت پلتفرم ماشین مجازی را در ویندوز فعال کرده باشید. به {ref}`install-multipass-prerequisites` مراجعه کنید.
```

آخرین برنامه نصب را از [صفحه دانلود ما](https://canonical.com/multipass/download/windows) دانلود کنید. همچنین می‌توانید نسخه‌های پیش‌انتشار را از صفحه [انتشار‌های گیتهاب (GitHub releases)](https://github.com/canonical/multipass/releases/) دریافت کنید، به دنبال بسته `.msi` باشید.

برنامه نصب دانلودشده را اجرا کنید و مراحل راهنما را دنبال کنید. برنامه نصب نیازمند دسترسی‌های مدیریت (Administrator) خواهد بود.

````

`````

همچنین می‌توانید مدیر بسته (Package Manager) دلخواه خود را بررسی کنید تا ببینید آیا مالتی‌پاس را ارائه می‌دهد یا خیر، যদিও این گزینه به صورت رسمی پشتیبانی نمی‌شود.

## اجرا

`````{tab-set}

````{tab-item} Linux
:sync: Linux

شما مالتی‌پاس را نصب کرده‌اید. وقت آن است که اولین دستورات خود را اجرا کنید! از `multipass version` برای بررسی نسخه خود یا از `multipass launch` برای ایجاد اولین نمونه (instance) خود استفاده کنید.

````

````{tab-item} macOS
:sync: macOS

شما مالتی‌پاس را نصب کرده‌اید. وقت آن است که اولین دستورات خود را اجرا کنید! از `multipass version` برای بررسی نسخه خود یا از `multipass launch` برای ایجاد اولین نمونه خود استفاده کنید.

مالتی‌پاس به صورت پیش‌فرض از QEMU به عنوان ارائه‌دهنده مجازی‌سازی خود استفاده می‌کند. اگر می‌خواهید از فریم‌ورک مجازی‌سازی اپل استفاده کنید، می‌توانید با استفاده از دستور زیر این کار را انجام دهید:

```{code-block} text
multipass set local.driver=applevz
```

```{seealso}
[نحوه تنظیم درایور](/how-to-guides/customise-multipass/set-up-the-driver)، [نحوه استفاده از یک ترمینال متفاوت از آیکون سیستم](/how-to-guides/customise-multipass/use-a-different-terminal-from-the-system-icon)
```

````

````{tab-item} Windows
:sync: Windows

شما مالتی‌پاس را نصب کرده‌اید. وقت آن است که اولین دستورات خود را اجرا کنید! یک **خط فرمان (Command Prompt)** (`cmd.exe`) یا **پاورشل (PowerShell)** را به عنوان یک کاربر عادی اجرا کنید. از `multipass version` برای بررسی نسخه خود یا از `multipass launch` برای ایجاد اولین نمونه خود استفاده کنید.

````

`````
(how-to-guides-install-multipass-upgrade)=
## ارتقا

`````{tab-set}

````{tab-item} Linux
:sync: Linux

از آنجا که نصب از طریق اسنپ انجام شده است، نیازی نیست نگران ارتقا باشید؛ این کار به صورت خودکار انجام خواهد شد.

````

````{tab-item} macOS
:sync: macOS

```{note}
برای تکمیل ارتقا به یک حساب کاربری با دسترسی‌های مدیریتی نیاز خواهید داشت.
```

برای ارتقا، آخرین برنامه نصب را از [صفحه دانلود ما](https://canonical.com/multipass/download/macos) دانلود کنید. همچنین می‌توانید نسخه‌های پیش‌انتشار را از صفحه [انتشار‌های گیتهاب (GitHub releases)](https://github.com/canonical/multipass/releases/) دریافت کنید، به دنبال بسته `.pkg` باشید.

برنامه نصب دانلودشده را اجرا کنید و مراحل راهنما را دنبال کنید.

هرگونه نمونه موجود حفظ خواهد شد.

````

````{tab-item} Windows
:sync: Windows

برای ارتقا، [آخرین برنامه نصب را دانلود کنید](https://canonical.com/multipass/download/windows) و آن را اجرا کنید. همچنین می‌توانید نسخه‌های پیش‌انتشار را از صفحه [انتشار‌های گیتهاب (GitHub releases)](https://github.com/canonical/multipass/releases/) دریافت کنید، به دنبال بسته `.msi` باشید.

از شما خواسته می‌شود که نسخه قدیمی را حذف نصب کنید و سپس بپرسید که آیا هنگام حذف نصب، تمام داده‌ها پاک شوند یا خیر. اگر می‌خواهید نمونه‌های موجود خود را نگه دارید، به آن «خیر» (پیش‌فرض) پاسخ دهید.

````

`````

## حذف نصب

`````{tab-set}

````{tab-item} Linux
:sync: Linux

برای حذف نصب مالتی‌پاس، دستور زیر را اجرا کنید:

```{code-block} text
snap remove multipass
```

````

````{tab-item} macOS
:sync: macOS

برای حذف نصب مالتی‌پاس، اسکریپت زیر را اجرا کنید:
```{code-block} text
sudo sh "/Library/Application Support/com.canonical.multipass/uninstall.sh"
```

````

````{tab-item} Windows
:sync: Windows

مانند هر برنامه دیگری، مالتی‌پاس را با دنبال کردن روند معمول حذف نصب کنید.

````

`````

<!-- Discourse contributors
<small>**Contributors:** @saviq , @townsend , @sowasred2012 , @ya-bo-ng , @shuuji3 , @henryschreineriii , @sven , @nick3499 , @undefynd , @sparkiegeek , @nottrobin , @tmihoc , @nhart , @luisp , @sharder996 , @aaryan-porwal , @andreitoterman , @ricab , @gzanchi , @bagustris </small>
-->
