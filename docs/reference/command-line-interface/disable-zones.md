(reference-command-line-interface-disable-zones)=
# غیرفعال کردن مناطق (disable-zones)

> همچنین ببینید: {ref}`منطقه دسترس‌پذیری <explanation-availability-zone>`، {ref}`enable-zones <reference-command-line-interface-enable-zones>`، {ref}`مناطق <reference-command-line-interface-zones>`

دستور `multipass disable-zones` یک یا چند {ref}`منطقه دسترس‌پذیری <explanation-availability-zone>` را غیرقابل‌دسترس می‌کند و قطعی دسترس‌پذیری در یک ارائه‌دهنده ابری را شبیه‌سازی می‌کند. نمونه‌های موجود در مناطق تحت تأثیر به‌زور خاموش می‌شوند و تا زمانی که با دستور [`multipass enable-zones`](reference-command-line-interface-enable-zones) دوباره فعال نشده‌اند، مااتی‌پس (Multipass) از راه‌اندازی نمونه‌های جدید در آن منطقه خودداری می‌کند.

یک یا چند نام منطقه را به عنوان آرگومان ارسال کنید، یا برای غیرفعال کردن هم‌زمان همه مناطق از `--all` استفاده کنید:

```{code-block} text
multipass disable-zones zone2
```

از آنجا که این دستور هرگونه نمونه در حال اجرایی را در منطقه به‌زور متوقف می‌کند، مااتی‌پس (Multipass) پیش از ادامه کار درخواست تأیید می‌کند:

```{code-block} text
This operation will forcefully stop the VMs in zone2. Are you sure you want to continue? [Y/n]:
```

```{code-block} text
Zone disabled: zone2
```

برای رد شدن از مرحله پرسش تأیید، از گزینه‌ی `--force` استفاده کنید. اگر دستور به‌صورت غیرتعاملی اجرا شود (یعنی ورودی استاندارد یا خروجی استاندارد هدایت مجدد شده باشند)، از آنجا که در آن حالت امکان پرس‌وجو از کاربر برای تأیید وجود ندارد، استفاده از این گزینه الزامی است.

---

خروجی کامل دستور `multipass help disable-zones` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass disable-zones [options] <zone> [<zone> ...]
Makes the given availability zones unavailable. Instances therein are
forcefully switched off and remain unavailable until their zone is
re-enabled (simulating a loss of availability on a cloud provider).

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short
                option for more detail. Maximum verbosity is obtained with
                4 (or more) v's, i.e. -vvvv.
  --all          Disable all zones
  --force        Do not ask for confirmation

Arguments:
  zone           Name of the zones to make unavailable
```
