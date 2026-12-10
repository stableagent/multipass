(reference-command-line-interface-info)=
# info

> همچنین ببینید: {ref}`list <reference-command-line-interface-list>`، {ref}`حالت‌های نمونه <reference-instance-states>`، {ref}`منطقه در دسترس <explanation-availability-zone>`

دستور `multipass info` ویژگی‌های نمونه‌ها و نماگرفت‌ها (snapshots) را نمایش می‌دهد.

برای نمونه، `multipass info calm-squirrel`:

```{code-block} text
Name:           calm-squirrel
State:          Running
Zone:           zone1
Snapshots:      0
IPv4:           10.97.0.76
Release:        Ubuntu 26.04 LTS
Image hash:     dced94c031cc (Ubuntu 26.04 LTS)
CPU(s):         1
Load:           0.16 0.09 0.08
Disk usage:     2.2GiB out of 4.8GiB
Memory usage:   169.8MiB out of 950.4MiB
Mounts:         --
```

یا در صورت استفاده از نماگرفت، `multipass info relative-lion.snapshot3`:

```{code-block} text
Snapshot:       snapshot3
Instance:       relative-lion
CPU(s):         1
Disk space:     5.0GiB
Memory size:    1.0GiB
Mounts:         --
Created:        2023-10-30T13:31:37.239Z
Parent:         snapshot1
Children:       --
Comment:        Before restoring snapshot2
```

برای دریافت اطلاعات در مورد تمام نماگرفت‌های یک نمونه، می‌توانید نام نمونه را مشخص کرده و گزینه `--snapshots` را به دستور اضافه کنید.

بدون هیچ آرگومان موقعیتی، `multipass info` اطلاعات تمام نمونه‌ها را نمایش می‌دهد. اگر پرچم `--snapshots` را بدون آرگومان‌های موقعیتی اضافه کنید، دستور اطلاعات مربوط به تمام نماگرفت‌های تمام نمونه‌ها را نمایش می‌دهد.

گزینه `--format` به شما اجازه می‌دهد نحوه قالب‌بندی خروجی را انتخاب کنید. گزینه‌های موجود عبارتند از قالب خوانا برای انسان (`table`) یا قالب‌های قابل خواندن توسط ماشین: `json`، `yaml` یا `csv`.

```{note}
قالب‌های `json`، `csv` و `yaml` تنها خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های ثبت وقایع (log) به عنوان متن ساده در جریان خطای استاندارد چاپ می‌شوند و شکست‌ها با یک وضعیت خروج غیرصفر نشان داده می‌شوند.
```

برای نمونه، دستور `multipass info --format yaml calm-squirrel` خروجی زیر را تولید می‌کند:

```{code-block} text
errors:
  - ~
calm-squirrel:
  - state: Running
    zone:
      name: zone1
      available: true
    snapshot_count: 0
    image_hash: dced94c031cc1f23dee14419a3723a5b110df9938de0ac31913a2bfd07c755b4
    image_release: 26.04 LTS
    release: Ubuntu 26.04 LTS
    cpu_count: 1
    load:
      - 0.04
      - 0.06
      - 0.06
    disks:
      - sda1:
          used: 2402924032
          total: 5120138752
    memory:
      usage: 178364416
      total: 996544512
    ipv4:
      - 10.97.0.76
    mounts: ~
```

## جزئیات موجود برای نمونه‌ها و نماگرفت‌ها

در اینجا می‌توانید فهرست کاملی از جزئیاتی که `multipass info` به ترتیب برای نمونه‌ها و نماگرفت‌ها ارائه می‌دهد، بیابید.

### جزئیات نمونه

| ورودی | توضیحات |
| ----------- | ----------- |
|  `Name`  |  نام نمونه‌ای که اطلاعات به آن مربوط می‌شود  |
|  `State`   |  حالت فعلی نمونه (همچنین ببینید: [حالت‌های نمونه](/reference/instance-states))  |
|  `Zone`   |  {ref}`منطقه در دسترس <explanation-availability-zone>` که نمونه در آن راه‌اندازی شده است، به طور خودکار یا از طریق گزینه `--zone` دستور [`multipass launch`](reference-command-line-interface-launch) انتخاب می‌شود. اگر منطقه با دستور [`multipass disable-zones`](reference-command-line-interface-disable-zones) غیرفعال شده باشد، عبارت `(n/a)` در خروجی جدول اضافه می‌شود.  |
| `Snapshots` | تعداد نماگرفت‌های نمونه |
| `IPv4` | فهرستی از IPهایی که از طریق آن‌ها ماشینی در همان شبکه نمونه می‌تواند به نمونه دسترسی پیدا کند. افزودن آدرس‌های IP علاوه بر آدرس تولید شده به طور خودکار توسط Multipass در {ref}`create-an-instance-with-multiple-network-interfaces` شرح داده شده است. |
| `Release` | عنوان نسخه ایمیج نصب شده روی این نمونه |
| `Image hash` | هش SHA-256 ایمیج ذکر شده. از این می‌توان برای بررسی اعتبار ایمیج استفاده کرد. |
| `CPU(s)` | تعداد هسته‌هایی که نمونه می‌تواند استفاده کند، همان‌طور که توسط گزینه `--cpus` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.cpus`](/reference/settings/local-instance-name-cpus) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. بسته به درایور استفاده شده، این مقدار می‌تواند از تعداد CPUهای روی ماشین میزبان بیشتر باشد. |
| `Load` | سهsetValue (سه تایی) از مقادیر که میانگین تعداد فرآیندهای در حال اجرا روی CPU یا در صف انتظار برای زمان CPU را توصیف می‌کند، که به ترتیب طی ۱ دقیقه، ۵ دقیقه و ۱۵ دقیقه گذشته نمونه‌برداری شده‌اند. مقادیر بر اساس تعداد هسته‌های CPU نرمال‌سازی می‌شوند، بنابراین برای ماشینی با N هسته، میانگین بار N نشان می‌دهد که CPU در بازه زمانی مربوطه با حداکثر ظرفیت استفاده می‌شود، در حالی که مقداری کمتر یا بیشتر از N نشان می‌دهد که CPU کمتر یا بیشتر از حد استفاده شده است. |
| `Disk usage` | مقدار فضای دیسک استفاده شده توسط نمونه، همان‌طور که توسط گزینه `--disk` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.disk`](/reference/settings/local-instance-name-disk) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. |
| `Memory usage` | مقدار حافظه استفاده شده توسط نمونه، همان‌طور که توسط گزینه `--memory` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.memory`](/reference/settings/local-instance-name-memory) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. بسته به درایور استفاده شده، مقدار کل می‌تواند از میزان حافظه موجود روی ماشین میزبان بیشتر باشد، اما مقدار استفاده شده نمی‌تواند. |
| `Mounts` | فهرست دایرکتوری‌های روی ماشین میزبان که از طریق دایرکتوری‌های مربوطه از داخل نمونه قابل دسترسی هستند. هر نگاشت دایرکتوری دارای فهرستی از نگاشت‌های UID و GID است که نشان می‌دهد چگونه مالکیت دایرکتوری‌های میزبان آن‌ها به مالکیت دایرکتوری‌های نمونه مربوطه ترجمه می‌شود. همچنین ببینید: [متصل کردن (Mount)](/explanation/mount). |

### جزئیات نماگرفت

| ورودی | توضیحات |
| ----------- | ----------- |
| `Snapshot` | نام نماگرفت که جزئیات زیر به آن مربوط می‌شود، همان‌طور که توسط گزینه `--name` دستور [`snapshot`](/reference/command-line-interface/snapshot) یا توسط کلید [`local.<instance>.<snapshot>.name`](/reference/settings/local-instance-name-snapshot-name-name) در دستور [`set`](/reference/command-line-interface/set) تعریف شده است. |
| `Instance` | نام نمونه‌ای که نماگرفت به آن تعلق دارد |
| `CPU(s)` | تعداد هسته‌هایی که هنگام گرفته شدن نماگرفت به نمونه اختصاص داده شده بودند، همان‌طور که توسط گزینه `--cpus` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.cpus`](/reference/settings/local-instance-name-cpus) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. |
| `Disk space` | اندازه دیسک نمونه هنگام گرفته شدن نماگرفت، همان‌طور که توسط گزینه `--disk` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.disk`](/reference/settings/local-instance-name-disk) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. |
| `Memory size` | مقدار حافظه‌ای که هنگام گرفته شدن نماگرفت به نمونه اختصاص داده شده بود، همان‌طور که توسط گزینه `--memory` دستور [`launch`](/reference/command-line-interface/launch) تعریف شده یا توسط کلید [`local.<instance-name>.memory`](/reference/settings/local-instance-name-memory) دستور [`set`](/reference/command-line-interface/set) تغییر یافته است. |
| `Mounts` | فهرست دایرکتوری‌های روی ماشین میزبان که در زمان گرفته شدن نماگرفت در داخل نمونه متصل (mount) شده بودند. همچنین ببینید: [متصل کردن (Mount)](/explanation/mount). |
| `Created` | برچسب زمانی حاوی تاریخ و زمانی که نماگرفت ایجاد شده است |
| `Parent` | نماگرفتی که هنگام گرفته شدن این نماگرفت آخرین بار فعال بود، و تغییرات نماگرفت فعلی نسبت به آن ثبت می‌شود |
| `Children` | فهرستی از نماگرفت‌ها که این نماگرفت والد آن‌ها است |
| `Comment` | نظری (comment) که با نماگرفت مرتبط است، همان‌طور که توسط گزینه `--comment` دستور [`snapshot`](/reference/command-line-interface/snapshot) یا توسط کلید [`local.<instance>.<snapshot>.comment`](/reference/settings/local-instance-name-snapshot-name-comment) در دستور [`set`](/reference/command-line-interface/set) تعریف شده است. |

---

خروجی کامل `multipass help info` گزینه‌های موجود را توضیح می‌دهد:
```{code-block} text
Usage: multipass info [options] <instance>[.snapshot] [<instance>[.snapshot] ...]
Display information about instances or snapshots

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --snapshots        Display detailed information about the snapshots of
                     specified instances. This option has no effect on snapshot
                     arguments. Omit instance/snapshot arguments to obtain
                     detailed information on all the snapshots of all instances.
  --format <format>  Output info in the requested format.
                     Valid formats are: table (default), json, csv and yaml. The
                     json, csv and yaml formats cover regular output only.
                     Errors and log messages are printed to the standard error
                     stream as plain text, with failures signaled by a non-zero
                     exit status.

Arguments:
  instance/snapshot  Names of instances or snapshots to display information
                     about
```
