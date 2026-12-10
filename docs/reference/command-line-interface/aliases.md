(reference-command-line-interface-aliases)=
# aliases

> همچنین ببینید: [نحوه استفاده از نام‌های مستعار دستور](/how-to-guides/manage-instances/use-instance-command-aliases)

دستور `aliases` نام‌های مستعار تعریف‌شده برای تمام نمونه‌ها را نمایش می‌دهد.

```{code-block} text
multipass aliases
```

خروجی چیزی مشابه زیر خواهد بود:

```{code-block} text
Alias   Instance          Command   Context    Working directory   Context status
lsrm    rewarded-merlin   ls        default*   default             active
topfp   flying-pig        top       default*   map                 active
```

زمینه (context) `default` با یک ستاره مشخص شده و وضعیت آن `active` است؛ نام‌های مستعار آن قابل استفاده باقی می‌مانند. زمینه‌های غیرپیش‌فرض دارای وضعیت `inactive` هستند. تعاریف آن‌ها همچنان فهرست می‌شود، اما نام‌های مستعار آن‌ها قابل اجرا نیستند، از جمله از طریق نام‌های واجد شرایط زمینه یا اسکریپت‌های نام مستعار موجود.

ستون `Working directory` (دایرکتوری کاری) دایرکتوری میزبان را که نام مستعار در آن اجرا خواهد شد، نشان می‌دهد. مقدار `default` به این معناست که نام مستعار در دایرکتوری کاری پیش‌فرض نمونه (به طور معمول، `/home/ubuntu`) اجرا خواهد شد. مقدار `map` به این معناست که اگر دایرکتوری میزبانی که کاربر نام مستعار را از آن فراخوانی می‌کند روی نمونه سوار (mount) شده باشد، نام مستعار روی دایرکتوری سوارشده روی نمونه اجرا خواهد شد.

```{note}
مقدار تنها در صورتی `default` خواهد بود که نام مستعار با گزینه `--no-map-working-directory` ایجاد شده باشد.
```

این دستور را می‌توان همراه با گزینه‌های `--format` یا `-f` برای مشخص کردن فرمت خروجی دلخواه استفاده کرد: `csv`، `json`، `table` یا `yaml`.

خروجی CSV همچنین شامل ستون `Context status` است. خروجی‌های JSON و YAML شامل نگاشتی از نام‌های زمینه به `active` یا `inactive` به ترتیب در `context-status` و `context_status` هستند. تعاریف موجود حفظ می‌شوند؛ زمینه فعال همیشه `default` است.

برای استفاده از یک نام مستعار غیرفعال، نمونه و تعریف دستور آن را با `multipass alias <instance>:<command> <new-name>` دوباره ایجاد کنید. نام‌های مستعار جدید در `default` ایجاد می‌شوند. هنگام ایجاد مجدد نام مستعاری که دایرکتوری کاری آن `default` است، گزینه `--no-map-working-directory` را حفظ کنید.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های لاگ به عنوان متن ساده به جریان خطای استاندارد چاپ می‌شوند و شکست‌ها با وضعیت خروجی غیرصفر اعلام می‌شوند.
```

---

خروجی کامل `multipass help aliases` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass aliases [options]
List available aliases

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --format <format>  Output list in the requested format. Valid formats are:
                     table (default), json, csv and yaml. The json, csv and yaml
                     formats cover regular output only. Errors and log messages
                     are printed to the standard error stream as plain text,
                     with failures signaled by a non-zero exit status. The
                     output working directory states whether the alias runs in
                     the instance's default directory or the alias running
                     directory should try to be mapped to a mounted one.
```
