---
myst:
  html_meta:
    description: "راهنماهای کاربردی برای مولتی‌پس (Multipass): نصب آن، ایجاد و مدیریت نمونه‌های ماشین مجازی، سفارشی‌سازی درایورها و شبکه، و عیب‌یابی مشکلات راه‌اندازی و شروع."
---

(how-to-guides-index)=
# راهنماهای کاربردی

راهنماهای کاربردی زیر دستورالعمل‌های گام‌به‌گام را درباره نصب، استفاده، مدیریت و عیب‌یابی مولتی‌پس (Multipass) ارائه می‌دهند.

## نصب و استقرار مولتی‌پس (Multipass)

نصب مولتی‌پس یک فرآیند ساده است، اما ممکن است بسته به سیستم میزبان شما به برخی مراحل پیش‌نیاز نیاز داشته باشد. می‌توانید دستورالعمل‌های نصب خاص سیستم‌عامل خود را در این راهنما پیدا کنید:
- [نحوه نصب مولتی‌پس](install-multipass)

## مدیریت نمونه‌ها

مولتی‌پس به شما امکان می‌دهد با یک دستور واحد، نمونه‌های ماشین مجازی (VM) ایجاد کنید. با رشد نیازهای خود، می‌توانید نمونه‌ها را از طریق گزینه‌های مختلف یا با استفاده از فایل‌های cloud-init تغییر دهید و سفارشی‌سازی کنید: <!--- This line added by @nielsenjared -->

- [ایجاد یک نمونه](manage-instances/create-an-instance)
- [ویرایش یک نمونه](manage-instances/modify-an-instance)
- [راه‌اندازی نمونه‌های سفارشی‌سازی شده با مولتی‌پس و cloud-init](manage-instances/launch-customized-instances-with-multipass-and-cloud-init)
- [استفاده از یک نمونه](manage-instances/use-an-instance)
- [استفاده از نمونه اصلی](manage-instances/use-the-primary-instance)
- [استفاده از نام‌های مستعار دستورات نمونه](manage-instances/use-instance-command-aliases)
- [اشتراک‌گذاری داده‌ها با یک نمونه](manage-instances/share-data-with-an-instance)
- [حذف یک نمونه](manage-instances/remove-an-instance)
- [راه‌اندازی شبکه سفارشی](manage-instances/set-up-custom-networking)
- [افزودن شبکه به یک نمونه موجود](manage-instances/add-a-network-to-an-existing-instance)
- [پیکربندی IPهای ایستا](manage-instances/configure-static-ips)

## سفارشی‌سازی مولتی‌پس (Multipass)

همچنین ممکن است بخواهید مولتی‌پس را برای رفع نیازهای خاص، از مدیریت درایورهای مولتی‌پس گرفته تا پیکربندی رابط کاربری گرافیکی، سفارشی‌سازی کنید:

- [راه‌اندازی درایور](customise-multipass/set-up-the-driver)
- [مهاجرت از Hyperkit به QEMU روی macOS](customise-multipass/migrate-from-hyperkit-to-qemu-on-macos)
- [مهاجرت از Hyper-V به درایور HCS روی ویندوز](customise-multipass/migrate-from-hyperv-to-hcs-on-windows)
- [احراز هویت کاربران با سرویس مولتی‌پس](how-to-guides-customise-multipass-authenticate-users-with-the-multipass-service)
- [ساخت ایمیج‌های مولتی‌پس با Packer](customise-multipass/build-multipass-images-with-packer)
- [راه‌اندازی رابط گرافیکی](customise-multipass/set-up-a-graphical-interface)
- [استفاده از ترمینال متفاوت از آیکون سیستم](customise-multipass/use-a-different-terminal-from-the-system-icon)
- [یکپارچه‌سازی با ترمینال ویندوز (Windows Terminal)](customise-multipass/integrate-with-windows-terminal)
- [پیکربندی محل ذخیره‌سازی داده‌های خارجی توسط مولتی‌پس](customise-multipass/configure-where-multipass-stores-external-data)
- [پیکربندی سطح ثبت وقایع (logging) پیش‌فرض مولتی‌پس](customise-multipass/configure-multipass-default-logging-level)

<!-- REMOVED FROM DOCS AND MOVED TO COMMUNITY KNOWLEDGE
- [Use Multipass remotely](/)
-->

## عیب‌یابی

از راهنماهای کاربردی زیر برای عیب‌یابی مشکلات مربوط به نصب مولتی‌پس خود استفاده کنید و با بررسی لاگ‌ها شروع کنید: <!--- This line added by @nielsenjared -->

- [دسترسی به لاگ‌ها](troubleshoot/access-logs)
- [متصل کردن یک پوشه خانگی رمزگذاری شده](troubleshoot/mount-an-encrypted-home-folder)
- [عیب‌یابی مشکلات راه‌اندازی/شروع](troubleshoot/troubleshoot-launch-start-issues)
- [عیب‌یابی شبکه](troubleshoot/troubleshoot-networking)

```{toctree}
:hidden:
:titlesonly:
:maxdepth: 2
:glob:

install-multipass
manage-instances/index
customise-multipass/index
troubleshoot/index
```
