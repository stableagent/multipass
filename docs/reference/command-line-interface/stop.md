(reference-command-line-interface-stop)=
# stop

دستور `multipass stop` بدون هیچ آرگومانی، {ref}`primary-instance` را متوقف می‌کند (و اگر وجود نداشته باشد، با خطا مواجه می‌شود). همچنین می‌توانید یک یا چند نام نمونه یا گزینه `--all` را برای متوقف کردن هم‌زمان نمونه‌های بیشتر ارسال کنید.

```{note}
فقط نمونه‌هایی که در وضعیت `Running` (در حال اجرا) هستند را می‌توان متوقف کرد.
```

برای مثال:

```{terminal}
:prompt: ">"

multipass stop boisterous-tortoise

>
```

نمونه‌های `Stopped` (متوقف‌شده) را می‌توان دوباره با [`multipass start`](/reference/command-line-interface/start) راه‌اندازی کرد.

می‌توانید از گزینه `--force` (*قابل دسترس از نسخه 1.14 مالتی‌پاس به بعد*) برای متوقف کردن نمونه هنگامی که در وضعیت غیرپاسخگو، ناشناخته یا معلق است استفاده کنید. همچنین می‌توان آن را به همراه گزینه `--all` برای متوقف کردن اجباری تمام نمونه‌ها به کار برد.

---

خروجی کامل دستور `multipass help stop` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass stop [options] [<name> ...]
Stop the named instances. Exits with return code 0
if successful.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --all              Stop all instances
  -t, --time <time>  Time from now, in minutes, to delay shutdown of the
                     instance
  -c, --cancel       Cancel a pending delayed shutdown
  --force            Force the instance to shut down immediately. Warning: This
                     could potentially corrupt a running instance, so use with
                     caution.

Arguments:
  name               Names of instances to stop. If omitted, and without the
                     --all option, 'primary' will be assumed.

```

```{seealso}
{ref}`نحوه استفاده از یک نمونه <how-to-guides-manage-instances-use-an-instance>`, [`start`](/reference/command-line-interface/start)
```
