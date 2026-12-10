(how-to-guides-troubleshoot-access-logs)=
# گزارش‌های دسترسی

وقتی مشکلی پیش می‌آید، گزارش‌ها (لاگ‌ها) اولین ابزار ما برای عیب‌یابی هستند. چندپس (Multipass) شامل یک فرایند دیمن (سرویس) و کلاینت‌های [خط فرمان](/reference/command-line-interface/index) و [رابط گرافیکی (GUI)](/reference/gui-client) است که هر یک وضعیت سلامت خود را گزارش می‌کنند.

دستور `multipass` گزینه `--verbose` (یا به صورت مختصر `-v`) را می‌پذیرد که می‌توان آن را تکرار کرد تا سطح گزارش‌گیری از مقدار پیش‌فرض (*error*) به ترتیب از *warning*، *info*، *debug* تا *trace* تغییر کند.

> همچنین ببینید: [سطوح گزارش‌گیری](/reference/logging-levels)، [پیکربندی سطح گزارش‌گیری پیش‌فرض چندپس](/how-to-guides/customise-multipass/configure-multipass-default-logging-level)

ما از امکانات گزارش‌گیری پلتفرم زیرساخت استفاده می‌کنیم تا اطمینان حاصل کنیم که در هر کجا که هستید، رفتار آشنایی را تجربه می‌کنید.

`````{tab-set}

````{tab-item} لینوکس

در لینوکس، از [`systemd-journald`](https://www.freedesktop.org/software/systemd/man/systemd-journald.service.html) استفاده می‌شود که با استاندارد رایج در سیستم‌های مدرن لینوکسی یکپارچه است.

برای دسترسی به گزارش‌های دیمن (و فرآیندهای فرزند آن):

```{code-block} text
journalctl --unit 'snap.multipass*'
```

رابط گرافیکی چندپس گزارش‌های مخصوص خود را تولید می‌کند که در مسیر زیر قابل دسترسی است:
`~/snap/multipass/current/data/multipass_gui/multipass_gui.log`

````

````{tab-item} مک‌اوس

در مک‌اوس، فایل‌های گزارش در مسیر `/Library/Logs/Multipass` ذخیره می‌شوند که فایل `multipassd.log` حاوی پیام‌های دیمن است. برای دسترسی به آن به `sudo` نیاز خواهید داشت.

رابط گرافیکی چندپس گزارش‌های مخصوص خود را تولید می‌کند که در مسیر زیر قابل دسترسی است:
`~/Library/Application\ Support/com.canonical.multipassGui/multipass_gui.log`

````

````{tab-item} ویندوز

در ویندوز، از سیستم رویداد (Event system) استفاده می‌شود و «نمایشگر رویداد» (Event Viewer) به شما اجازه دسترسی به آن‌ها را می‌دهد. گزارش‌های ما در حال حاضر در بخش "Windows Logs/Application" قرار دارند که می‌توانید بر اساس منبع رویداد "Multipass" فیلتر کنید. سپس می‌توانید رویدادهای انتخاب‌شده را به یک فایل صادر (export) کنید.

گزارش‌های مربوط به روند نصب و حذف در مسیر `%TEMP%` قرار دارند. محتویات پوشه را بر اساس "Date Modified" مرتب کنید تا جدیدترین فایل‌ها در بالا قرار گیرند. نام فایل حاوی گزارش‌ها از الگوی `MSI[0-9a-z].LOG` پیروی می‌کند.

رابط گرافیکی چندپس گزارش‌های مخصوص خود را تولید می‌کند که در مسیر زیر قابل دسترسی است:
`%APPDATA%\com.canonical\Multipass GUI\multipass_gui.log`

````

`````
