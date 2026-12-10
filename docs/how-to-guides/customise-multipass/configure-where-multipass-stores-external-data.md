(how-to-guides-customise-multipass-configure-where-multipass-stores-external-data)=
# پیکربندی محل ذخیره‌سازی داده‌های خارجی توسط مولتی‌پس (Multipass)

این سند نحوه پیکربندی محلی را که مولتی‌پس (Multipass) نمونه‌ها (instances)، تصویرهای (images) کش‌شده و سایر داده‌ها را در آن ذخیره می‌کند، شرح می‌دهد. پیکربندی یک محل ذخیره‌سازی جدید می‌تواند مفید باشد، برای مثال اگر نیاز داشته باشید فضای ذخیره‌سازی را در پارتیشن بوت (boot partition) خود آزاد کنید.

(configuring-a-new-storage-location)=
## پیکربندی یک محل ذخیره‌سازی جدید

```{caution}
**نکات مهم:**
- مولتی‌پس داده‌های موجود شما را به طور خودکار منتقل نمی‌کند؛ این مقاله نحوه انجام دستی آن را توضیح می‌دهد. اگر داده‌ها را منتقل نکنید، باید تمام تصویرها (images) را دوباره دانلود کرده و هر نمونه‌ای (instance) را که نیاز دارید، مجدداً راه‌اندازی (reinitialise) کنید.
- هنگام حذف نصب مولتی‌پس، برنامه نصب‌زدایی (uninstaller) داده‌های ذخیره‌شده در مکان‌های سفارشی را حذف نخواهد کرد، بنابراین باید آن‌ها را به صورت دستی پاک کنید.
```

`````{tab-set}

````{tab-item} Linux
:sync: Linux

ابتدا سرویس‌دهنده (daemon) مولتی‌پس را متوقف کنید:

```{code-block} text
sudo snap stop multipass
```

از آنجایی که مولتی‌پس با استفاده از یک اسنپ (snap) کاملاً محدود (strictly confined) نصب می‌شود، کارهایی که می‌تواند روی میزبان (host) شما انجام دهد یا به آن‌ها دسترسی داشته باشد محدود است. بسته به اینکه دایرکتوری ذخیره‌سازی جدید در کجا قرار دارد، باید رابط (interface) مربوطه را به اسنپ مولتی‌پس متصل کنید. به دلیل [محدودسازی اسنپ (snap confinement)](https://snapcraft.io/docs/snap-confinement)، این دایرکتوری باید یا در پوشه خانگی شما (`~`، به عنوان مثال `/home/username/` که به طور پیش‌فرض متصل است) و یا در یکی از نقاط اتصال قابل جابجایی (`/mnt` یا `/media`) قرار داشته باشد. برای اتصال نقاط اتصال قابل جابجایی، از دستور زیر استفاده کنید:

  ```{code-block} text
  sudo snap connect multipass:removable-media
  ```

دایرکتوری جدیدی که مولتی‌پس داده‌های خود را در آن ذخیره خواهد کرد ایجاد کنید:

```{code-block} text
mkdir -p <path>
sudo chown root <path>
```

پس از آن، فایل تنظیمات بازنویسی (override config file) را ایجاد کرده و `<path>` را با مسیر مطلق (absolute path) دایرکتوری ایجاد شده در بالا جایگزین کنید.

```{code-block} text
sudo mkdir /etc/systemd/system/snap.multipass.multipassd.service.d/
sudo tee /etc/systemd/system/snap.multipass.multipassd.service.d/override.conf <<EOF
[Service]
Environment=MULTIPASS_STORAGE=<path>
EOF
```

خروجی در این مرحله به شکل زیر خواهد بود:
```{code-block} text
[Service]
Environment=MULTIPASS_STORAGE=<path>
```

سپس به `systemd` دستور دهید تا فایل‌های پیکربندی سرویس‌دهنده را دوباره بارگذاری (reload) کند:

```{code-block} text
sudo systemctl daemon-reload
```

اکنون می‌توانید داده‌ها را از محل اصلی به محل جدید منتقل کنید:

```{code-block} text
sudo cp -r /var/snap/multipass/common/data/multipassd <path>/data
sudo cp -r /var/snap/multipass/common/cache/multipassd <path>/cache
```

<!-- گام زیر برای حل مسئله شماره 3254 در گیت‌هاب اضافه شده است https://github.com/canonical/multipass/issues/3254 -->

همچنین باید فایل‌های پیکربندی زیر را ویرایش کنید تا مسیرهای مشخص‌شده به دایرکتوری ذخیره‌سازی جدید مولتی‌پس اشاره کنند، در غیر این صورت نمونه‌های (instances) شما در شروع به کار با خطا مواجه خواهند شد:

* `multipass-vm-instances.json`: مسیر مطلق تصویرهای نمونه (instance images) را در کلید "arguments" برای هر نمونه به‌روزرسانی کنید.
* `vault/multipassd-instance-image-records.json`: کلید "path" را برای هر نمونه به‌روزرسانی کنید.

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} text
sudo snap start multipass
```

برای آزاد کردن فضا، می‌توانید داده‌های اصلی را به صلاح‌دید خود حذف کنید:

```{code-block} text
sudo rm -rf /var/snap/multipass/common/data/multipassd/vault
sudo rm -rf /var/snap/multipass/common/cache/multipassd
```

````

````{tab-item} macOS
:sync: macOS

ابتدا کاربر خود را به `root` تغییر دهید:

```{code-block} text
sudo su
```

سرویس‌دهنده مولتی‌پس را متوقف کنید:

```{code-block} text
launchctl unload /Library/LaunchDaemons/com.canonical.multipassd.plist
```

داده‌های فعلی خود را از محل اصلی به `<path>` منتقل کنید، و `<path>` را با مسیر دلخواه و سفارشی خود جایگزین نمایید:

```{code-block} text
mv /var/root/Library/Application\ Support/multipassd <path>
```

```{caution}
مطمئن شوید که دایرکتوری `multipassd` به درون `<path>` منتقل می‌شود، نه اینکه داخل پوشه‌ای با نام `<path>` قرار گیرد.
```

یک پیوند نمادین (symbolic link) از محل اصلی به مسیر مطلق محل جدید ایجاد کنید:

```{code-block} text
ln -s <path> /var/root/Library/Application\ Support/multipassd
```

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} text
launchctl load /Library/LaunchDaemons/com.canonical.multipassd.plist
```

````

````{tab-item} Windows
:sync: Windows

ابتدا یک خط فرمان پاورشل (PowerShell) با دسترسی‌های مدیریت (administrator privileges) باز کنید.

نمونه‌های مولتی‌پس را متوقف کنید:

```{code-block} powershell
multipass stop --all
```

سرویس‌دهنده مولتی‌پس را متوقف کنید:

```{code-block} powershell
Stop-Service Multipass
```

محل ذخیره‌سازی جدید را ایجاد و تنظیم کنید، و `<path>` را با مسیر مطلق دلخواه خود جایگزین نمایید:

```{code-block} powershell
New-Item -ItemType Directory -Path "<path>"
Set-ItemProperty -Path "HKLM:System\CurrentControlSet\Control\Session Manager\Environment" -Name MULTIPASS_STORAGE -Value "<path>"
```

اکنون می‌توانید داده‌ها را از محل اصلی به محل جدید منتقل کنید:

```{code-block} powershell
Copy-Item -Path "C:\ProgramData\Multipass\*" -Recurse -Force -Destination "<path>"
```

```{caution}
کپی کردن داده‌های موجود به محل جدید بسیار مهم است. این کار از بروز مشکلات مربوط به کاربران احراز هویت‌نشده، مشکلات مجوز و به‌طور کلی برای در دسترس بودن هرگونه نمونه‌ای که قبلاً ایجاد شده است جلوگیری می‌کند.
```

همچنین باید چندین تنظیمات را ویرایش کنید تا مسیرهای مشخص‌شده به دایرکتوری ذخیره‌سازی جدید مولتی‌پس اشاره کنند، در غیر این صورت نمونه‌های شما در شروع به کار با خطا مواجه خواهند شد:

* `<path>/data/vault/multipassd-instance-image-records.json`: کلید "path" را برای هر نمونه به‌روزرسانی کنید.
* مدیریت هایپر-وی (Hyper-V Manager) را باز کنید > روی هر نمونه کلیک راست کرده و تنظیمات (settings) را باز کنید. به بخش SCSI Controller > Hard Drive بروید و مسیر رسانه (Media path) را به‌روزرسانی کنید. همین کار را برای مسیر SCSI Controller > DVD Drive > Media Image file نیز انجام دهید.

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} powershell
Start-Service Multipass
```

برای آزاد کردن فضا، می‌توانید داده‌های اصلی را به صلاح‌دید خود حذف کنید:

```{code-block} powershell
Remove-Item -Path "C:\ProgramData\Multipass\cache\*" -Recurse
Remove-Item -Path "C:\ProgramData\Multipass\data\vault\*" -Recurse
```

````

`````

## بازنشانی به محل پیش‌فرض

`````{tab-set}

````{tab-item} Linux
:sync: Linux

سرویس‌دهنده مولتی‌پس را متوقف کنید:

```{code-block} text
sudo snap stop multipass
```

اگرچه اجباری نیست، اما برای اطمینان از اینکه مولتی‌پس به دایرکتوری‌هایی که نباید دسترسی داشته باشد، می‌توانید رابط مربوطه را بسته به اینکه محل ذخیره‌سازی سفارشی در کجا تنظیم شده بود قطع کنید (به بخش {ref}`configuring-a-new-storage-location` در بالا مراجعه کنید).
برای مثال، برای قطع اتصال نقاط اتصال قابل جابجایی (`/mnt` یا `/media`)، اجرا کنید:

```{code-block} text
sudo snap disconnect multipass:removable-media
```

سپس، فایل تنظیمات بازنویسی را حذف کنید:

```{code-block} text
sudo rm /etc/systemd/system/snap.multipass.multipassd.service.d/override.conf
sudo systemctl daemon-reload
```

اکنون می‌توانید داده‌های خود را از محل سفارشی به محل اصلی بازگردانید:

```{code-block} text
sudo cp -r <path>/data /var/snap/multipass/common/data/multipassd
sudo cp -r <path>/cache /var/snap/multipass/common/cache/multipassd
```

همچنین باید فایل‌های پیکربندی زیر را ویرایش کنید تا مسیرهای مشخص‌شده به دایرکتوری ذخیره‌سازی اصلی مولتی‌پس اشاره کنند، در غیر این صورت نمونه‌های شما در شروع به کار با خطا مواجه خواهند شد:

* `multipass-vm-instances.json`: مسیر مطلق تصویرهای نمونه را در کلید "arguments" برای هر نمونه به‌روزرسانی کنید.
* `vault/multipassd-instance-image-records.json`: کلید "path" را برای هر نمونه به‌روزرسانی کنید.

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} text
sudo snap start multipass
```

برای آزاد کردن فضا، می‌توانید داده‌های موجود در محل سفارشی را به صلاح‌دید خود حذف کنید:

```{code-block} text
sudo rm -rf <path>
```

````

````{tab-item} macOS
:sync: macOS

ابتدا کاربر خود را به `root` تغییر دهید:

```{code-block} text
sudo su
```

سرویس‌دهنده مولتی‌پس را متوقف کنید:

```{code-block} text
launchctl unload /Library/LaunchDaemons/com.canonical.multipassd.plist
```

پیوند (link) اشاره‌کننده به محل سفارشی خود را حذف کنید:

```{code-block} text
unlink /var/root/Library/Application\ Support/multipassd
```

داده‌ها را از محل سفارشی به محل اصلی بازگردانید:

```{code-block} text
mv <path> /var/root/Library/Application\ Support/multipassd
```

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} text
launchctl load /Library/LaunchDaemons/com.canonical.multipassd.plist
```

````

````{tab-item} Windows
:sync: Windows

ابتدا یک خط فرمان پاورشل با دسترسی‌های مدیریتی باز کنید.

نمونه‌های مولتی‌پس را متوقف کنید:

```{code-block} powershell
multipass stop --all
```

سرویس‌دهنده مولتی‌پس را متوقف کنید:

```{code-block} powershell
Stop-Service Multipass
```

تنظیمات مربوط به محل ذخیره‌سازی سفارشی را حذف کنید:

```{code-block} powershell
Remove-ItemProperty -Path "HKLM:System\CurrentControlSet\Control\Session Manager\Environment" -Name MULTIPASS_STORAGE
```

اکنون می‌توانید داده‌ها را به محل اصلی بازگردانید:

```{code-block} powershell
Copy-Item -Path "<path>\*" -Destination "C:\ProgramData\Multipass" -Recurse -Force
```

دستورالعمل‌های مشابه را از بخش راه‌اندازی محل تصویر سفارشی دنبال کنید تا مسیرها به محل اصلی خود به‌روزرسانی شوند.

در نهایت، سرویس‌دهنده مولتی‌پس را شروع کنید:

```{code-block} powershell
Start-Service Multipass
```

برای آزاد کردن فضا، می‌توانید داده‌های موجود در محل سفارشی را به صلاح‌دید خود حذف کنید:

```{code-block} powershell
Remove-Item -Path "<path>" -Recurse -Force
```

````

`````
