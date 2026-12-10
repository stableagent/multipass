(reference-command-line-interface-start)=
# شروع (start)

دستور `multipass start` بدون هیچ آرگومانی، {ref}`primary-instance` را روشن می‌کند (و اگر وجود نداشته باشد، آن را می‌سازد). همچنین می‌توانید یک یا چند نام نمونه یا گزینه `--all` را برای روشن کردن همزمان چندین نمونه ارسال کنید.

برای مثال، دستور `multipass start` خروجی زیر را تولید می‌کند:

```{terminal}
:prompt: ">"

multipass start

Creating primary in zone1
...
Launched: primary in zone1
...
```

فقط نمونه‌هایی با وضعیت `Stopped` (متوقف‌شده) یا `Suspended` (معلق) قابل روشن شدن هستند. نمونه‌های در حال اجرا را می‌توان با [`multipass restart`](reference-command-line-interface-restart) راه‌اندازی مجدد کرد، با [`multipass stop`](reference-command-line-interface-stop) متوقف کرد، و با [`multipass suspend`](reference-command-line-interface-suspend) به حالت تعلیق درآورد.

---

خروجی کامل دستور `multipass help start` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass start [options] [<name> ...]
Start the named instances. Exits with return code 0
when the instances start, or with an error code if
any fail to start.

Options:
  -h, --help           Displays help on commandline options
  -v, --verbose        Increase logging verbosity. Repeat the 'v' in the short
                       option for more detail. Maximum verbosity is obtained
                       with 4 (or more) v's, i.e. -vvvv.
  --all                Start all instances
  --timeout <timeout>  Maximum time, in seconds, to wait for the command to
                       complete. Note that some background operations may
                       continue beyond that. By default, instance startup and
                       initialisation is limited to 5 minutes each.

Arguments:
  name                 Names of instances to start. If omitted, and without the
                       --all option, 'primary' (the configured primary instance
                       name) will be assumed. If 'primary' does not exist but is
                       included in a successful start command (either implicitly
                       or explicitly), it is launched automatically (see
                       `launch` for more info).

```

```{seealso}
{ref}`چگونگی استفاده از یک نمونه <how-to-guides-manage-instances-use-an-instance>`
```
