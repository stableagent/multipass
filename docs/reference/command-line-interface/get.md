(reference-command-line-interface-get)=
# get

> همچنین ببینید: [`set`](/reference/command-line-interface-set)، [تنظیمات](/reference/settings/index)

دستور `get` مقدار یک تنظیم منفرد را که با یک آرگومان کلید مشخص شده است، بازیابی می‌کند. این کلید به شکل یک مسیر نقطه‌گذاری‌شده در یک درخت تنظیمات سلسله‌مراتبی است؛ برای مثال:

```{code-block} text
multipass get client.gui.autostart
```

می‌توانید از گزینه `--keys` برای دریافت فهرستی از تمام کلیدهای تنظیمات موجود استفاده کنید:

```{code-block} text
multipass get --keys
```

نمونه خروجی:

```{code-block} text
client.primary-name
local.bridged-network
local.driver
local.image.mirror
local.passphrase
local.privileged-mounts
```

برای تنظیم مقدار یک تنظیم خاص، به [`set`](/reference/command-line-interface-set) مراجعه کنید.

می‌توانید اطلاعات بیشتر درباره تنظیمات موجود را در صفحه مرجع [تنظیمات](/reference/settings/index) مطالعه کنید.

---

خروجی کامل دستور `multipass help get` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass get [options] [<arg>]
Get the configuration setting corresponding to the given key, or all settings if no key is specified.
(Support for multiple keys and wildcards coming...)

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
  --raw          Output in raw format. For now, this affects only the
                 representation of empty values (i.e. "" instead of "<empty>").
  --keys         List available settings keys. This outputs the whole list of
                 currently available settings keys, or just <arg>, if provided
                 and a valid key.

Arguments:
  arg            Setting key, i.e. path to the intended setting.
```
