(how-to-guides-customise-multipass-configure-multipass-default-logging-level)=
# پیکربندی سطح ثبت وقایع پیش‌فرض مالتی‌پاس (Multipass)

> همچنین ببینید: [سطوح ثبت وقایع](reference-logging-levels)

این سند نحوه پیکربندی سطح ثبت وقایع (logging level) پیش‌فرض سرویس مالتی‌پاس را نشان می‌دهد. تغییر سطح ثبت وقایع می‌تواند مفید باشد؛ برای مثال، اگر بخواهید اندازه فایل‌های ثبت وقایع را کاهش دهید یا اطلاعات دقیق‌تری درباره کارهایی که دمون (daemon) انجام می‌دهد به دست آورید. سطوح ثبت وقایع را می‌توان روی یکی از مقادیر زیر تنظیم کرد: `error` (خطا)، `warning` (هشدار)، `info` (اطلاعات)، `debug` (اشکال‌زدایی) یا `trace` (ردیابی)، که به بزرگی و کوچکی حروف (case sensitivity) حساس هستند.

## تغییر سطح ثبت وقایع پیش‌فرض

`````{tab-set}

````{tab-item} لینوکس (Linux)

ابتدا دمون مالتی‌پاس را متوقف کنید:

```{code-block} text
sudo snap stop multipass
```

پس از آن، فایل پیکربندی بازنویسی (override) را ایجاد کنید و `<level>` را با سطح ثبت وقایع دلخواه خود جایگزین نمایید:

```{code-block} text
sudo mkdir /etc/systemd/system/snap.multipass.multipassd.service.d/
sudo tee /etc/systemd/system/snap.multipass.multipassd.service.d/override.conf <<EOF
[Service]
ExecStart=
ExecStart=/usr/bin/snap run multipass.multipassd --verbosity <level>
EOF
sudo systemctl daemon-reload
```

در نهایت، دمون مالتی‌پاس را راه‌اندازی کنید:

```{code-block} text
sudo snap start multipass
```

````

````{tab-item} مک‌اواس (macOS)

ابتدا به کاربر `root` تبدیل شوید:

```{code-block} text
sudo su
```

دمون مالتی‌پاس را متوقف کنید:

```{code-block} text
launchctl unload /Library/LaunchDaemons/com.canonical.multipassd.plist
```

سپس، فایل `/Library/LaunchDaemons/com.canonical.multipassd.plist` را در [ویرایشگر متن](https://www.google.com/search?q=vi) دلخواه خود باز کنید و مسیر `/dict/array/string[2]` را از `debug` به سطح ثبت وقایع مورد نظر خود ویرایش کنید.

در نهایت، دمون مالتی‌پاس را راه‌اندازی کنید:

```{code-block} text
launchctl load /Library/LaunchDaemons/com.canonical.multipassd.plist
```

````

````{tab-item} ویندوز (Windows)

ابتدا یک خط فرمان PowerShell با دسترسی مدیریتی (Administrator) باز کنید.

سرویس مالتی‌پاس را متوقف کنید:

```{code-block} powershell
Stop-Service Multipass
```

سپس، کلید رجیستری سرویس مالتی‌پاس را با دستور زیر ویرایش کنید:

```{code-block} powershell
Set-ItemProperty -path HKLM:\System\CurrentControlSet\Services\Multipass -Name ImagePath -Value "'C:\Program Files\Multipass\bin\multipassd.exe' /svc --verbosity <level>"
```

و `<level>` را با سطح ثبت وقایع دلخواه خود جایگزین نمایید.

در نهایت، سرویس مالتی‌پاس را راه‌اندازی کنید:

```{code-block} powershell
Start-Service Multipass
```

````

`````
