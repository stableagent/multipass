(reference-command-line-interface-suspend)=
# suspend

```{caution}
دستور `suspend` در درایور چارچوب مجازی‌سازی اپل (Apple Virtualization framework) پشتیبانی نمی‌شود. به {ref}`driver-feature-disparities` مراجعه کنید.
```

دستور `multipass suspend` بدون هیچ آرگومانی، {ref}`primary-instance` (نمونه اصلی) را به حالت تعلیق درمی‌آورد (و اگر وجود نداشته باشد، با خطا مواجه می‌شود). همچنین می‌توانید یک یا چند نام نمونه یا گزینه `--all` را ارسال کنید تا چندین نمونه به‌طور هم‌زمان به حالت تعلیق درآیند.

```{note}
فقط نمونه‌هایی که در وضعیت `Running` (در حال اجرا) هستند را می‌توان به حالت تعلیق درآورد.
```

برای مثال:

```{terminal}
:prompt: ">"

multipass start boisterous-tortoise
multipass suspend boisterous-tortoise

>
```

اگر نمونه‌های خود را با دستور `multipass list` بررسی کنید، خواهید دید که وضعیت آن اکنون روی `Suspended` (معلق) تنظیم شده است:

```{terminal}
:prompt: ">"

multipass list

Name                  State       IPv4         Image              Mounts  Zone
boisterous-tortoise   Suspended   --           Ubuntu 26.04 LTS   0       zone1
```

نمونه‌های معلق را می‌توان با استفاده از دستور [`multipass start`](/reference/command-line-interface/start) دوباره راه‌اندازی (از سرگیری) کرد.

---

خروجی کامل `multipass help suspend` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass suspend [options] [<name> ...]
Suspend the named instances, if running. Exits with
return code 0 if successful.

Options:
  -h, --help     Display this help
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.
  --all          Suspend all instances

Arguments:
  name           Names of instances to suspend. If omitted, and without the
                 --all option, 'primary' will be assumed.
```

```{seealso}
{ref}`نحوه استفاده از یک نمونه <how-to-guides-manage-instances-use-an-instance>`, [`start`](/reference/command-line-interface/start)
```
