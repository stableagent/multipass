(reference-command-line-interface-unalias)=
# unalias

> همچنین ببینید: [`alias`](/reference/command-line-interface/alias)، [نحوه استفاده از نام‌های مستعار دستورات](/how-to-guides/manage-instances/use-instance-command-aliases)

دستور `multipass unalias` یک نام مستعار تعریف‌شده قبلی را حذف می‌کند.

```{code-block} text
multipass unalias name
```

این کار نام مستعار مشخص‌شده `name` را حذف می‌کند و اگر نام مستعار تعریف نشده باشد، خطایی برمی‌گرداند.

```{note}
اگر یک نمونه حذف شود، نیازی به اجرای `unalias` برای نام‌های مستعار تعریف‌شده روی آن نمونه نیست، زیرا آن‌ها به‌طور خودکار حذف می‌شوند.
```

شما می‌توانید چندین نام مستعار را در یک دستور حذف کنید:

```{code-block} text
multipass unalias name1 name2 name3
```

یا از آرگومان `--all` برای حذف تمام نام‌های مستعار تعریف‌شده استفاده کنید:

```{code-block} text
multipass unalias --all
```

---

خروجی کامل `multipass help unalias` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass unalias [options] <name> [<name> ...]
Remove aliases

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.
  --all          Remove all aliases

Arguments:
  name           Names of aliases to remove
```
