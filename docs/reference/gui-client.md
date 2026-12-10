(reference-gui-client)=
# کلاینت گرافیکی (GUI)

> همچنین ببینید: [نمونه](/explanation/instance)، [سرویس](/explanation/service)، [تنظیمات](/reference/settings/index)

```{caution}
رابط کاربری گرافیکی (GUI) در نسخه ۱.۱۴ مالتی‌پس معرفی شد. این بخش همچنان در مرحله MVP (حداقل محصول پذیرفتنی) خود قرار دارد، بنابراین با تکامل آن، احتمال تغییراتی در طراحی‌اش وجود دارد.
```

رابط کاربری گرافیکی مالتی‌پس (GUI) برنامه‌ای است که به عنوان یک کلاینت برای تعامل با سرویس مالتی‌پس عمل می‌کند. هدف آن ساده‌سازی روند مدیریت نمونه‌ها برای کاربرانی است که تمایلی به استفاده از کلاینت خط فرمان (CLI) ندارند.
شما می‌توانید رابط کاربری گرافیکی را یا با استفاده از راه‌انداز برنامه‌های سیستم خود و یا با اجرای دستور `multipass.gui` در ترمینال راه‌اندازی کنید.

> برای اطلاعات بیشتر درباره لاگ‌های رابط کاربری گرافیکی، به بخش [نحوه دسترسی به لاگ‌ها](/how-to-guides/troubleshoot/access-logs) مراجعه کنید.

در حال حاضر، رابط کاربری گرافیکی مالتی‌پس مجموعه‌ای از قابلیت‌های زیر را در قالب چهار تب ارائه می‌دهد:

- {ref}`gui-client-catalogue-tab`
- {ref}`gui-client-instances-tab`
- {ref}`gui-client-settings-tab`

و همچنین یک منوی {ref}`gui-client-tray-icon`.

(gui-client-catalogue-tab)=
## تب کاتالوگ (Catalogue)

در اینجا می‌توانید تصاویر (Images) موجود اوبونتو، دبیان و فدورا را مرور کنید.

```{figure} /images/gui-client/multipass-gui-catalogue-tab.png
   :width: 720px
   :alt: کلاینت گرافیکی - تب کاتالوگ
```

<!-- Original image on the Asset Manager
![Catalogue page](https://assets.ubuntu.com/v1/1edb2dfb-multipass-gui-catalogue-tab.png)
-->

شما می‌توانید گزینه‌های راه‌اندازی یک نمونه را پیکربندی کرده و پارامترهایی مانند نام، منابع تخصیص‌یافته، نقاط اتصال (Mounts) و داده‌های کاربری cloud-init را مشخص کنید. می‌توانید داده‌های کاربری را مستقیماً در ویرایشگر Cloud-init وارد کنید، آن‌ها را از یک فایل بارگذاری نمایید و یا به قالب پیش‌فرض بازنشانی کنید.

```{figure} /images/gui-client/multipass-gui-configure-instance-1.png
   :width: 720px
   :alt: کلاینت گرافیکی - پیکربندی نام نمونه، منابع، شبکه و نقاط اتصال
```

```{figure} /images/gui-client/multipass-gui-configure-instance-2.png
   :width: 720px
   :alt: کلاینت گرافیکی - پیکربندی داده‌های کاربری cloud-init نمونه
```

هنگامی که یک ماشین مجازی را راه‌اندازی می‌کنید، می‌توانید جزئیات مربوط به تمام مراحل انجام‌شده را مشاهده کرده و از خطاهای احتمالی مطلع شوید.

```{figure} /images/gui-client/multipass-gui-launching-instance.png
   :width: 720px
   :alt: کلاینت گرافیکی - در حال راه‌اندازی نمونه
```

<!-- Original image on the Asset Manager
![Launching page](https://assets.ubuntu.com/v1/17f00d22-multipass-gui-launching-instance.png)
-->

(gui-client-instances-tab)=
## تب نمونه‌ها (Instances)

در اینجا می‌توانید نمای کلی از تمام نمونه‌های خود را مشاهده کنید و اقدامات دسته‌جمعی مانند شروع، توقف، تعلیق یا حذف موارد انتخاب‌شده را انجام دهید. همچنین می‌توانید نمونه‌ها را بر اساس نام و وضعیت ("در حال اجرا" یا "متوقف‌شده") فیلتر کنید.

```{figure} /images/gui-client/multipass-gui-instances-tab.png
   :width: 720px
   :alt: کلاینت گرافیکی - تب نمونه‌ها
```

<!-- Original image on the Asset Manager
![List of all instances page](https://assets.ubuntu.com/v1/909fad4d-multipass-gui-instances-tab.png)
-->

شما می‌توانید روی یک نمونه‌ی منفرد اقداماتی مانند شروع، توقف، تعلیق یا حذف را انجام دهید. همچنین می‌توانید پوسته‌ها (Shells) را درون یک نمونه‌ی در حال اجرا باز کنید، جایی که می‌توانید تمام کارهای اختصاصی مربوط به آن نمونه را انجام دهید.

```{figure} /images/gui-client/multipass-gui-instance.png
   :width: 720px
   :alt: کلاینت گرافیکی - پوسته نمونه
```

<!-- Original image on the Asset Manager
![Instance shell page](https://assets.ubuntu.com/v1/740d7ab4-multipass-gui-instance.png)
-->

همچنین می‌توانید یک نمونه را ویرایش کنید؛ به‌ویژه، می‌توانید منابع تخصیص‌یافته به آن را تغییر دهید، آن را به یک شبکه بریج‌شده (Bridged) متصل کنید یا نقاط اتصال آن را ویرایش کنید. برخی از این تنظیمات نیازمند این هستند که پیش از اعمال، نمونه متوقف شود.

```{figure} /images/gui-client/multipass-gui-instance-edit.png
   :width: 720px
   :alt: کلاینت گرافیکی - ویرایش نمونه
```

<!-- Original image on the Asset Manager
![Edit instance page](https://assets.ubuntu.com/v1/38a180c4-multipass-gui-instance-edit.png)
-->

(gui-client-settings-tab)=
## تب تنظیمات (Settings)

در اینجا می‌توانید تنظیمات مختلف مالتی‌پس را تغییر دهید، هرچند تمام تنظیماتی که در رابط خط فرمان (CLI) موجود هستند در رابط گرافیکی (GUI) حضور ندارند و برعکس.

```{figure} /images/gui-client/multipass-gui-settings-tab.png
   :width: 720px
   :alt: کلاینت گرافیکی - تب تنظیمات
```

<!-- Original image on the Asset Manager
![Settings page](https://assets.ubuntu.com/v1/4ad40d35-multipass-gui-settings-tab.png)
-->

(gui-client-tray-icon)=
## آیکون سینی سیستم (Tray icon)

شما همچنین می‌توانید با استفاده از منوی آیکون سینی سیستم، نمونه‌های خود را مدیریت کنید.

```{figure} /images/gui-client/multipass-gui-tray-icon-menu.png
   :width: 419px
   :alt: کلاینت گرافیکی - منوی آیکون سینی سیستم
```

<!-- Original image on the Asset Manager
![Tray icon menu](https://assets.ubuntu.com/v1/7e16f6bd-multipass-gui-tray-icon-menu.png)
-->
