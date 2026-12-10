(how-to-guides-customise-multipass-integrate-with-windows-terminal)=
# نحوه یکپارچه‌سازی با ترمینال ویندوز (Windows Terminal)

اگر از سیستم‌عامل ویندوز استفاده می‌کنید و می‌خواهید از [ترمینال ویندوز (Windows Terminal)](https://aka.ms/terminal) بهره ببرید، مالتی‌پس (Multipass) می‌تواند با آن یکپارچه شود تا یک پروفایل خودکار `primary` را به شما ارائه دهد.

## پروفایل مالتی‌پس

در حال حاضر، مالتی‌پس می‌تواند یک پروفایل برای {ref}`primary-instance` به ترمینال ویندوز اضافه کند. هنگامی که یک تب ترمینال ویندوز را با این پروفایل باز می‌کنید، به‌طور خودکار خود را در یک شل (shell) نمونه اصلی (primary instance) خواهید یافت. مالتی‌پس در صورت نیاز، نمونه اصلی را به‌طور خودکار روشن یا راه‌اندازی می‌کند.

```{figure} /images/multipass-windows-terminal-1.png
   :width: 680px
   :alt: تصویر صفحه: شل اصلی
```

<!-- Original image on the Asset Manager
![Screenshot: primary shell|800x490, 85%](https://assets.ubuntu.com/v1/f875c1d3-multipass-windows-terminal-1.png)
-->

## نصب ترمینال ویندوز

اولین قدم، [نصب ترمینال ویندوز](https://github.com/microsoft/terminal#installing-and-running-windows-terminal) است. پس از نصب آن در کنار مالتی‌پس، می‌توانید یکپارچه‌سازی را فعال کنید.

## فعال‌سازی یکپارچه‌سازی

یک ترمینال (ترمینال ویندوز یا هر ترمینال دیگری) را باز کرده و با استفاده از دستور زیر، یکپارچه‌سازی را فعال کنید:

```{code-block} text
multipass set client.apps.windows-terminal.profiles=primary
```

برای اطلاعات بیشتر درباره این تنظیم، بخش [`client.apps.windows-terminal.profiles`](reference-settings-client-apps-windows-terminal-profiles) را ببینید. تا زمانی که این تنظیم را تغییر ندهید، مالتی‌پس در صورت نبود پروفایل، سعی می‌کند آن را اضافه کند. برای حذف این پروفایل، بخش {ref}`integrate-with-windows-terminal-revert` را در ادامه ببینید.

## باز کردن یک تب مالتی‌پس

اکنون می‌توانید یک تب «Multipass» باز کنید تا به یک شل در نمونه اصلی دسترسی داشته باشید. این کار با کلیک روی منوی کشویی تب جدید و انتخاب پروفایل مالتی‌پس امکان‌پذیر است:

```{figure} /images/multipass-windows-terminal-2.jpeg
   :width: 680px
   :alt: تصویر صفحه: منوی کشویی
```

<!-- Original image on the Asset Manager
![Screenshot: drop-down menu|800x490, 85%](https://assets.ubuntu.com/v1/d14d32d6-multipass-windows-terminal-2.jpeg)
-->

کار تمام است!

(integrate-with-windows-terminal-revert)=
## بازگردانی (غیرفعال‌سازی)

اگر می‌خواهید پروفایل را مجدداً غیرفعال کنید، می‌توانید با دستور زیر این کار را انجام دهید:

```{code-block} text
multipass set client.apps.windows-terminal.profiles=none
```

سپس مالتی‌پس در صورت وجود داشتن پروفایل، آن را حذف خواهد کرد.
