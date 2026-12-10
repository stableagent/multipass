(reference-command-line-interface-set)=
# set

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [تنظیمات](/reference/settings/index)

دستور `multipass set` آرگومانی به فرمت `<key>=<value>` را برای پیکربندی یک تنظیم منفرد دریافت می‌کند. بخش *کلید (key)* مسیری نقطه‌جداکننده است که تنظیم را در یک درخت تنظیمات سلسله‌مرباتی شناسایی می‌کند. بخش *مقدار (value)* نیز مقداری است که تنظیم باید روی آن قرار گیرد:

```{code-block} text
multipass set client.gui.autostart=false
```

برای آگاهی از مقدار پیکربندی‌شده در هر لحظه، به [`get`](/reference/command-line-interface/get) مراجعه کنید.

می‌توانید اطلاعات بیشتر درباره تنظیمات موجود را در صفحه مرجع [تنظیمات](/reference/settings/index) مطالعه کنید.

---

خروجی کامل دستور `multipass help set` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass set [options] <key>[=<value>]
Set, to the given value, the configuration setting corresponding to the given key.

Some common settings keys are:
  - client.gui.autostart
  - local.driver
  - local.privileged-mounts

Use `multipass get --keys` to obtain the full list of available settings at any given time.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.

Arguments:
  keyval         A key, or a key-value pair. The key specifies a path to the
                 setting to configure. The value is its intended value. If only
                 the key is given, the value will be prompted for.
```
