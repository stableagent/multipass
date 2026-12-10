(reference-command-line-interface-restart)=
# restart

دستور `multipass restart` بدون هیچ آرگومانی، {ref}`primary-instance` را ری‌استارت می‌کند (و در صورت وجود نداشتن، با خطا مواجه می‌شود). همچنین می‌توانید یک یا چند نام نمونه یا گزینه `--all` را ارسال کنید تا چندین نمونه به‌طور هم‌زمان ری‌استارت شوند.

از گزینه `--running-only` برای محدود کردن عملیات ری‌استارت به زیرمجموعه در حال اجرای نمونه‌های ورودی استفاده کنید.

```{note}
فقط نمونه‌هایی با وضعیت `Running` (در حال اجرا)، `Stopped` (متوقف‌شده) یا `Suspended` (معلق) قابل ری‌استارت هستند. نمونه‌های `Stopped` صرفاً روشن می‌شوند، در حالی که نمونه‌های `Suspended` ابتدا از حالت تعلیق خارج شده و سپس به عنوان نمونه‌های `Running` ری‌استارت می‌شوند.
```

برای مثال:

```{code-block} text
multipass restart desirable-earwig
```

---

خروجی کامل دستور `multipass help restart` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass restart [options] [<name> ...]
Restart the named instances. If the instance is running, it will be rebooted.
If the instance is suspended, it will be started and then rebooted. If the
instance is stopped, it will be started. Exits with return code 0 when the
instances restart, or with an error code if any fail to restart.

Options:
  -h, --help           Displays help on commandline options
  -v, --verbose        Increase logging verbosity. Repeat the 'v' in the short
                       option for more detail. Maximum verbosity is obtained
                       with 4 (or more) v's, i.e. -vvvv.
  --all                Restart all instances
  --running-only       Avoid restarting non-running instances.
  --timeout <timeout>  Maximum time, in seconds, to wait for the command to
                       complete. Note that some background operations may
                       continue beyond that. By default, instance startup and
                       initialization is limited to 5 minutes each.

Arguments:
  name                 Names of instances to restart. If omitted, and without
                       the --all option, 'primary' will be assumed.
```
