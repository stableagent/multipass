(reference-command-line-interface-enable-zones)=
# enable-zones

> همچنین ببینید: {ref}`منطقه دسترسی‌پذیری <explanation-availability-zone>`، {ref}`disable-zones <reference-command-line-interface-disable-zones>`، {ref}`zones <reference-command-line-interface-zones>`

دستور `multipass enable-zones` یک یا چند {ref}`منطقه دسترسی‌پذیری <explanation-availability-zone>` را پس از غیرفعال شدن با [`multipass disable-zones`](reference-command-line-interface-disable-zones) دوباره در دسترس قرار می‌دهد. هر نمونه‌ای که هنگام غیرفعال شدن منطقه در حال اجرا بوده است، مجدداً راه‌اندازی می‌شود.

نام یک یا چند منطقه را به عنوان آرگومان ارسال کنید، یا از `--all` برای فعال کردن همه مناطق به طور همزمان استفاده کنید:

```{code-block} text
multipass enable-zones zone2 zone3
```

```{code-block} text
Zones enabled: zone2, zone3
```

---

خروجی کامل دستور `multipass help enable-zones` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass enable-zones [options] <zone> [<zone> ...]
Makes the given availability zones available. Instances therein are
started if they were running when their zone was last disabled.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short
                option for more detail. Maximum verbosity is obtained with
                4 (or more) v's, i.e. -vvvv.
  --all          Enable all zones

Arguments:
  zone           Name of the zones to make available
```
