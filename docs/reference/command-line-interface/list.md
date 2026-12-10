(reference-command-line-interface-list)=
# list

دستور `multipass list` نمونه‌های موجود را فهرست می‌کند. این دستور یک نمای کلی از نمونه‌ها به همراه برخی از ویژگی‌های آن‌ها، از جمله تعداد {ref}`mountهای <reference-command-line-interface-mount>` هر نمونه و {ref}`منطقه دسترسی <explanation-availability-zone>` که در آن قرار دارد را ارائه می‌دهد؛ برای مثال:

```{terminal}
:prompt: ">"

multipass list

Name             State        IPv4             Image              Mounts  Zone
primary          Suspended    --               Ubuntu 26.04 LTS   1       zone1
calm-squirrel    Running      10.218.69.109    Ubuntu 26.04 LTS   0       zone2
```

اگر منطقه یک نمونه با استفاده از [`multipass disable-zones`](reference-command-line-interface-disable-zones) غیرفعال شده باشد، عبارت `(n/a)` به نام منطقه آن در خروجی جدول اضافه می‌شود و وضعیت آن به صورت `Unavailable` نمایش داده می‌شود (به {ref}`وضعیت‌های نمونه <reference-instance-states>` مراجعه کنید).

همچنین می‌توانید از گزینه `--format` برای دریافت خروجی قابل خواندن توسط ماشین (CSV، JSON یا YAML) استفاده کنید که شامل تعداد مونت‌ها، نام منطقه و دسترسی هر نمونه نیز می‌شود.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های گزارش (log) به صورت متن ساده در جریان خطای استاندارد چاپ می‌شوند و شکست‌ها با یک وضعیت خروج غیرصفر اعلام می‌شوند.
```

برای مثال، `multipass list --format yaml`:

```{terminal}
:prompt: ">"

multipass list --format yaml

primary:
  - state: Suspended
    zone:
      name: zone1
      available: true
    ipv4:
      - ""
    release: 26.04 LTS
    mounts: 1
calm-squirrel:
  - state: Running
    zone:
      name: zone2
      available: true
    ipv4:
      - 10.218.69.109
    release: 26.04 LTS
    mounts: 0
```

---
خروجی کامل دستور `multipass help list` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass list [options]
List all instances which have been created.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --format <format>  Output list in the requested format.
                     Valid formats are: table (default), json, csv and yaml. The
                     json, csv and yaml formats cover regular output only.
                     Errors and log messages are printed to the standard error
                     stream as plain text, with failures signaled by a non-zero
                     exit status.
```

```{seealso}
{ref}`منطقه دسترسی <explanation-availability-zone>`، {ref}`info <reference-command-line-interface-info>`، {ref}`launch <reference-command-line-interface-launch>`، {ref}`snapshot <reference-command-line-interface-snapshot>`
```
