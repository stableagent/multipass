---
myst:
  html_meta:
    description: مستندات مولی‌پاس (Multipass)، ابزاری برای ایجاد ماشین‌های مجازی ابری‌شکل شامل اوبونتو روی لینوکس، مک‌اواس و ویندوز.
---

(index)=
# مولی‌پاس (Multipass)

<!--Welcome to the *Multipass Guide!*

Multipass is a mini-cloud on your workstation using native hypervisors of all the supported plaforms (Windows, macOS and Linux), it will give you an Ubuntu command line in just a click ("Open shell") or a simple `multipass shell` command, or even a keyboard shortcut. Find what images are available with `multipass images` and create new instances with `multipass launch`.

You can initialise instances through [cloud-init](https://cloudinit.readthedocs.io/en/latest/) as you normally would on all the clouds Ubuntu is supported on, just pass the configuration to `multipass launch --cloud-init`.

Accessing files from your host machine is supported through the `multipass mount` command, and to move files between the host and instances, you can use `multipass transfer`.

Please learn more details in the linked documentation topics.
-->

مولی‌پاس (Multipass) ابزاری است که به سرعت ماشین‌های مجازی ابری‌شکل را روی لینوکس، مک‌اواس و ویندوز ایجاد می‌کند. این ابزار یک کلاینت گرافیکی (GUI) و یک رابط خط فرمان (CLI) ساده اما قدرتمند فراهم می‌کند که به شما امکان می‌دهد به سرعت به خط فرمان اوبونتو دسترسی پیدا کنید، نمونه‌های ماشین مجازی از سایر توزیع‌های لینوکس را راه‌اندازی کنید، یا ابر کوچک محلی خود را بسازید.

توسعه و تست محلی می‌تواند چالش‌برانگیز باشد، اما مولی‌پاس با خودکارسازی فرآیندهای راه‌اندازی و پاکسازی، این فرآیندها را ساده می‌کند. مولی‌پاس دارای کتابخانه رو به رشدی از ایمیج‌ها است که می‌توانید از آن‌ها برای راه‌اندازی ماشین‌های مجازی با اهداف خاص یا ماشین‌های مجازی سفارشی که خودتان از طریق رابط قدرتمند `cloud-init` پیکربندی کرده‌اید، استفاده کنید.

توسعه‌دهندگان می‌توانند از مولی‌پاس برای نمونه‌سازی اولیه‌ی استقرار ابری و ایجاد محیط‌های توسعه‌ی لینوکس تازه و سفارشی‌سازی‌شده روی هر ماشینی استفاده کنند. مولی‌پاس سریع‌ترین راه برای کاربران مک و ویندوز است تا خط فرمان اوبونتو را روی سیستم‌های خود داشته باشند. همچنین می‌توانید از آن به عنوان یک سندباکس برای امتحان کردن چیزهای جدید بدون تأثیرگذاری بر روی ماشین میزبان یا نیاز به بوت دوگانه (Dual Boot) استفاده کنید.

---

## در این مستندات

### مبانی

````{domain}

```{slice} شروع به کار

{doc}`نصب مولی‌پاس <how-to-guides/install-multipass>`
{doc}`آموزش <tutorial/index>`
```

```{slice} رابط‌های خط فرمان و گرافیکی

{doc}`رابط خط فرمان <reference/command-line-interface/index>`
{doc}`کلاینت گرافیکی <reference/gui-client>`
```

```{slice} استفاده از ماشین مجازی:

{doc}`استفاده عمومی <how-to-guides/manage-instances/use-an-instance>` slice
{doc}`اجرا و پوسته‌های مولی‌پاس <explanation/multipass-exec-and-shells>`
```

````

### مفاهیم هسته و عملکرد

````{domain}

```{slice} مجازی‌سازی / ماشین‌های مجازی

{doc}`میزبان <explanation/index>`
{doc}`پلتفرم <explanation/platform>`
```

```{slice} نمونه‌ها (Instances)

{doc}`نمای کلی <explanation/instance>` slice
{doc}`ایجاد یک نمونه <how-to-guides/manage-instances/create-an-instance>`
{doc}`استفاده از یک نمونه <how-to-guides/manage-instances/use-an-instance>` slice
{doc}`تغییر یک نمونه <how-to-guides/manage-instances/modify-an-instance>`
{doc}`استفاده از نام مستعار دستورات نمونه <how-to-guides/manage-instances/use-instance-command-aliases>` slice
{doc}`حذف یک نمونه <how-to-guides/manage-instances/remove-an-instance>`
{doc}`وضعیت‌های نمونه <reference/instance-states>`
{doc}`قالب نام نمونه <reference/instance-name-format>`
```

```{slice} نماهای لحظه‌ای (Snapshots) و کلون‌سازی

{doc}`نمای لحظه‌ای <explanation/snapshot>`
{doc}`خط فرمان نمای لحظه‌ای <reference/command-line-interface/snapshot>`
{doc}`کلون‌سازی نمونه <reference/command-line-interface/clone>`
```

```{slice} ایمیج‌ها

{doc}`نمای کلی <explanation/image>` slice
{doc}`ساخت ایمیج‌های مولی‌پاس با Packer <how-to-guides/customise-multipass/build-multipass-images-with-packer>`
```

```{slice} تنظیمات

{doc}`تنظیمات موجود <reference/settings/index>`
{doc}`کلیدها و مقادیر تنظیمات <explanation/settings-keys-values>`
```

```{slice} حذف نصب

{doc}`حذف نصب مولی‌پاس <how-to-guides/install-multipass>`
```

````

### مولی‌پاس و میزبان آن

````{domain}

```{slice} معماری مولی‌پاس

{doc}`سرویس <explanation/service>`
{doc}`معماری مرجع <explanation/reference-architecture>`
{doc}`احراز هویت کاربران با سرویس مولی‌پاس <how-to-guides/customise-multipass/authenticate-users-with-the-multipass-service>`
{doc}`احراز هویت <explanation/authentication>` slice
```

```{slice} اشتراک‌گذاری داده با میزبان

{doc}`اتصال (Mount) <explanation/mount>`
{doc}`اشتراک‌گذاری داده با یک نمونه <how-to-guides/manage-instances/share-data-with-an-instance>`
{doc}`اتصال پوشه خانگی رمزگذاری‌شده <how-to-guides/troubleshoot/mount-an-encrypted-home-folder>`
{doc}`انتقال فایل‌ها <reference/command-line-interface/transfer>`
{doc}`ملاحظات امنیتی <explanation/mount>`
{doc}`نگاشت شناسه کاربر و گروه <explanation/id-mapping>`
```

```{slice} شبکه

{doc}`افزودن شبکه به یک نمونه موجود <how-to-guides/manage-instances/add-a-network-to-an-existing-instance>`
{doc}`پیکربندی IPهای ایستا <how-to-guides/manage-instances/configure-static-ips>`
{doc}`راه‌اندازی شبکه سفارشی <how-to-guides/manage-instances/set-up-custom-networking>`
```

```{slice} ذخیره‌سازی

{doc}`پیکربندی محل ذخیره‌سازی داده‌های خارجی توسط مولی‌پاس <how-to-guides/customise-multipass/configure-where-multipass-stores-external-data>`
```

```{slice} درایورهای هایپروایزر مخصوص پلتفرم

{doc}`درایور <explanation/driver>`
{doc}`راه‌اندازی درایور <how-to-guides/customise-multipass/set-up-the-driver>`
```

````

### قابلیت‌ها

````{domain}

```{slice} سفارشی‌سازی نمونه

{doc}`راه‌اندازی نمونه‌های سفارشی‌سازی شده با مولی‌پاس و cloud-init <how-to-guides/manage-instances/launch-customized-instances-with-multipass-and-cloud-init>`
```

```{slice} مناطق دسترسی (AZ)

{doc}`آموزش وب‌سایت‌های مناطق دسترسی <tutorial/availability-zones>`
{doc}`توضیحات <explanation/availability-zone>`
{doc}`خط فرمان مناطق دسترسی <reference/command-line-interface/zones>`
{doc}`فعال‌سازی مناطق <reference/command-line-interface/enable-zones>`
{doc}`غیرفعال‌سازی مناطق <reference/command-line-interface/disable-zones>`
```

```{slice} نام‌های مستعار (Aliases)

{doc}`نام مستعار <explanation/index>`
{doc}`استفاده از نام مستعار دستورات نمونه <how-to-guides/manage-instances/use-instance-command-aliases>` slice
```

```{slice} نمونه اصلی (Primary instance)

{doc}`استفاده از نمونه اصلی <how-to-guides/manage-instances/use-the-primary-instance>`
```

````

### کارایی، امنیت و ثبت وقایع (Logging)

````{domain}

```{slice} وقایع و سطوح وقایع

{doc}`دسترسی به وقایع (Logs) <how-to-guides/troubleshoot/access-logs>`
{doc}`سطوح ثبت وقایع <reference/logging-levels>`
{doc}`پیکربندی سطح پیش‌فرض ثبت وقایع مولی‌پاس <how-to-guides/customise-multipass/configure-multipass-default-logging-level>`
```

```{slice} امنیت

{doc}`معماری امنیتی <explanation/security/security-architecture>`
{doc}`کارکرد امن <explanation/security/operating-securely>`
{doc}`رمزنگاری <explanation/security/cryptography>`
{doc}`احراز هویت <explanation/authentication>` slice
```

```{slice} کارایی (Performance)

{doc}`درباره کارایی <explanation/about-performance>`
```

````

### موارد استفاده خاص، دغدغه‌ها و مشکلات

````{domain}

```{slice} موارد استفاده

{doc}`راه‌اندازی رابط گرافیکی <how-to-guides/customise-multipass/set-up-a-graphical-interface>`
```

```{slice} عیب‌یابی

{doc}`عیب‌یابی مسائل راه‌اندازی/شروع <how-to-guides/troubleshoot/troubleshoot-launch-start-issues>`
{doc}`عیب‌یابی شبکه <how-to-guides/troubleshoot/troubleshoot-networking>`
```

```{slice} مهاجرت

{doc}`مهاجرت از Hyperkit به QEMU روی مک‌اواس <how-to-guides/customise-multipass/migrate-from-hyperkit-to-qemu-on-macos>`
{doc}`مهاجرت از Hyper-V به HCS روی ویندوز <how-to-guides/customise-multipass/migrate-from-hyperv-to-hcs-on-windows>`
```

```{slice} مختص پلتفرم

{doc}`یکپارچه‌سازی با ترمینال ویندوز <how-to-guides/customise-multipass/integrate-with-windows-terminal>`
{doc}`استفاده از یک ترمینال متفاوت از آیکون سیستم <how-to-guides/customise-multipass/use-a-different-terminal-from-the-system-icon>`
```

````

---

## این مستندات چگونه سازماندهی شده‌اند

این مستندات از [ساختار مستندات دیاتاکس (Diátaxis)](https://diataxis.fr/) استفاده می‌کنند.

- [آموزش (Tutorial)](tutorial-index) شما را گام‌به‌گام در اولین چرخه کاری مولی‌پاس، از نصب تا راه‌اندازی و کار با نمونه‌ها همراهی می‌کند.

- [راهنماهای عملی (How-to guides)](how-to-guides-index) فرض می‌کنند که شما آشنایی پایه‌ای با مولی‌پاس دارید. آن‌ها وظایف کاربردی مانند مدیریت نمونه، پیکربندی، شبکه و عیب‌یابی را پوشش می‌دهند.

- [مرجع (Reference)](reference-index) جزئیات فنی مربوط به دستورات خط فرمان، تنظیمات، معماری و رفتار مختص پلتفرم را ارائه می‌دهد.

- [توضیحات (Explanation)](explanation-index) شامل بررسی‌های مفهومی، زمینه پیش‌زمینه و بحث عمیق‌تر درباره نحوه کارکرد مولی‌پاس است.

---

## پروژه و جامعه کاربری

ما برای نظرات و مشارکت‌های شما ارزش قائل هستیم! در اینجا برخی از راه‌هایی که می‌توانید به جامعه ما بپیوندید یا برای سوالات خود درباره مولی‌پاس کمک بگیرید آورده شده است:

* [قوانین رفتار حرفه‌ای (Code of Conduct)](https://ubuntu.com/community/code-of-conduct) ما را بخوانید.
* راهنمای سریع ما را بخوانید: {ref}`contribute-to-multipass-docs`
* به [انجمن دیسکورس (Discourse)](https://discourse.ubuntu.com/c/project/multipass/21/) بپیوندید.
* یک مسئله (Issue) گزارش دهید یا در کد در [گیت‌هاب (GitHub)](https://github.com/canonical/multipass/issues) مشارکت کنید.


```{toctree}
:hidden:
:titlesonly:

Home <self>
tutorial/index
how-to-guides/index
reference/index
explanation/index
reference/release-notes/index
contribute-to-multipass-docs
```
