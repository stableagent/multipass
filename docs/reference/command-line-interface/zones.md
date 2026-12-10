(reference-command-line-interface-zones)=
# zones

> همچنین ببینید: {ref}`منطقه دسترسی <explanation-availability-zone>`، {ref}`enable-zones <reference-command-line-interface-enable-zones>`، {ref}`disable-zones <reference-command-line-interface-disable-zones>`، {ref}`launch <reference-command-line-interface-launch>`

دستور `multipass zones` تمام {ref}`مناطق دسترسی <explanation-availability-zone>` شناخته‌شده برای مولتی‌پاس را به همراه وضعیت دسترسی فعلی آن‌ها و زیرشبکه رزرو شده برای نمونه‌هایی که در آن‌ها راه‌اندازی می‌شوند، فهرست می‌کند.

برای مثال:

```{code-block} text
Name    State        Subnet
zone1   Available    10.42.0.0/24
zone2   Available    10.42.1.0/24
zone3   Unavailable  10.42.2.0/24
```

یک منطقه در وضعیت `Unavailable` (غیرقابل‌دسترس) با استفاده از [`multipass disable-zones`](reference-command-line-interface-disable-zones) غیر فعال شده است؛ امکان راه‌اندازی نمونه‌ها در آن وجود ندارد و هر نمونه‌ای که از قبل در آن قرار داشته باشد، به‌زور متوقف می‌شود تا زمانی که منطقه مجدداً با [`multipass enable-zones`](reference-command-line-interface-enable-zones) فعال شود.

مشابه [`multipass list`](reference-command-line-interface-list)، دستور `multipass zones` از گزینه‌ها `--format` برای دریافت خروجی قابل‌پشتیبانی توسط ماشین (machine-readable) پشتیبانی می‌کند.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های گزارش (log) به عنوان متن ساده به جریان خطای استاندارد چاپ می‌شوند و شکست‌ها با یک وضعیت خروج غیرصفر اعلام می‌شوند.
```

برای مثال، `multipass zones --format yaml`:

```{code-block} text
zone1:
  available: true
  subnet: 10.42.0.0/24
zone2:
  available: true
  subnet: 10.42.1.0/24
zone3:
  available: false
  subnet: 10.42.2.0/24
```

---

خروجی کامل دستور `multipass help zones` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass zones [options]
List all availability zones, along with their availability status.

Options:
  -h, --help          Displays help on commandline options
  -v, --verbose       Increase logging verbosity. Repeat the 'v' in the short
                      option for more detail. Maximum verbosity is obtained with
                      4 (or more) v's, i.e. -vvvv.
  --format <format>   Output list in the requested format.
                      Valid formats are: table (default), json, csv and yaml. The
                      json, csv and yaml formats cover regular output only.
                      Errors and log messages are printed to the standard error
                      stream as plain text, with failures signaled by a
                      non-zero exit status.
```
