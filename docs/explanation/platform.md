(explanation-platform)=
# پلتفرم

> همچنین ببینید: [نحوه نصب مولتی‌پاس](/how-to-guides/install-multipass)، [درایور](/explanation/driver)

در مولتی‌پاس، **پلتفرم** به سیستم‌عامل رایانه میزبان (Host) اشاره دارد. این سیستم‌عامل می‌تواند ویندوز، macOS یا لینوکس باشد.

## حداقل سیستم مورد نیاز

`````{tab-set}

````{tab-item} لینوکس
:sync: Linux

مولتی‌پاس برای لینوکس به صورت یک [بسته‌ی اسنپ (snap package)](https://snapcraft.io/docs/) منتشر شده و در [فروشگاه اسنپ (Snap Store)](https://snapcraft.io/multipass) در دسترس است. پیش از استفاده از آن، باید [`snapd` را نصب کنید](https://snapcraft.io/docs/tutorials/install-the-daemon/). `snapd` به طور پیش‌فرض در اوبونتو گنجانده شده است.

````

````{tab-item} macOS
:sync: macOS

شما می‌توانید از هر مک‌بوکی (با پردازنده‌های سری M یا اینتل) که سیستم‌عامل **macOS 14 سونوما (Sonoma) یا جدیدتر** روی آن نصب شده باشد، استفاده کنید.

````

````{tab-item} ویندوز
:sync: Windows

مولتی‌پاس از ویندوز ۱۰ یا ۱۱ در نسخه‌های Home، Pro و Enterprise پشتیبانی می‌کند.
حداقل نسخه مورد نیاز، ۱۸۰۹ (به‌روزرسانی اکتبر ۲۰۱۸) است.
ویژگی [پلتفرم ماشین مجازی (Virtual Machine Platform feature)](https://support.microsoft.com/en-us/windows/experience/enable-virtualization-on-windows) باید فعال باشد.

````

`````

## تفاوت‌های ویژگی‌ها

اگرچه ما تلاش می‌کنیم یک رابط کاربری یکنواخت در همه جا ارائه دهیم، اما همه ویژگی‌ها در همه پلتفرم‌ها در دسترس نیستند و برخی تفاوت‌های رفتاری وجود دارد:

| ویژگی | فقط در این موارد پشتیبانی می‌شود... | یادداشت‌ها |
|--- | --- | --- |
| **یکپارچه‌سازی با ترمینال ویندوز** | <ul><li>ویندوز</li></ul> | این مورد روی تنظیم [`client.apps.windows-terminal.profiles`](/reference/settings/client-apps-windows-terminal-profiles) تأثیر می‌گذارد. |
| **اتصال پوشه‌ها (Mounts)** | <ul><li>لینوکس</li><li>macOS</li><li>ویندوز <em>(به‌طور پیش‌فرض غیرفعال)</em></li></ul> | در ویندوز، اتصال پوشه‌ها را می‌توان با تنظیم [`local.privileged-mounts`](/reference/settings/local-privileged-mounts) فعال کرد. <br/>این موضوع بر دستورات [`mount`](/reference/command-line-interface/mount)، [`unmount`](/reference/command-line-interface/unmount) و [`launch`](/reference/command-line-interface/launch) تأثیر می‌گذارد. |
| **IPv6 سراسری (QEMU)** | <ul><li>لینوکس</li><li>macOS</li></ul> | هنگام استفاده از درایور QEMU، آدرس‌های IPv6 سراسری فقط در macOS در دسترس هستند. |
| **درایورها** | <ul><li>لینوکس</li><li>macOS</li><li>ویندوز</li></ul> | درایورهای مختلفی در پلتفرم‌های مختلف در دسترس هستند. <br/>این مورد روی تنظیم [`local.driver`](/reference/settings/local-driver) تأثیر می‌گذارد. <br/>برای تفاوت‌های رفتاری بیشتر بسته به درایور انتخاب‌شده، به {ref}`driver-feature-disparities` مراجعه کنید. |
| **پل زدن روی شبکه‌های Wi-Fi** | <ul><li>macOS</li></ul> | شبکه‌های Wi-Fi در خروجی دستور [`networks`](/reference/command-line-interface/networks) در لینوکس و ویندوز نمایش داده نمی‌شوند. |

<!--
- *Windows terminal integration* is offered only on Windows. This affects the setting [`client.apps.windows-terminal.profiles`](/reference/settings/client-apps-windows-terminal-profiles)
- *File and URL launches* are only possible on Linux. This affects the [`launch`](/reference/command-line-interface/launch) command.
- *Mounts* are disabled on Windows by default, though they can be enabled with the setting [`local.privileged-mounts`](/reference/settings/local-privileged-mounts). They are enabled by default on macOS and Linux. This affects the [`mount`](/reference/command-line-interface/mount), [`unmount`](/reference/command-line-interface/unmount), and [`launch`](/reference/command-line-interface/launch) commands.
- When using the QEMU driver, *extra networks* are supported only on macOS. This affects the [`networks`](/reference/command-line-interface/networks) command, as well as `--network` and `--bridged` options in [`launch`](/reference/command-line-interface/launch).
- Different *drivers* are available on different platforms. This affects the [`local.driver`](/reference/settings/local-driver) setting. See [driver](/explanation/driver) for further behaviour differences depending on what driver is selected.
- *Bridging Wi-Fi networks* is only supported at the moment on macOS. Thus, Wi-Fi networks are not shown in the output of the [`networks`](/reference/command-line-interface/networks) command on Linux and Windows.
-->
