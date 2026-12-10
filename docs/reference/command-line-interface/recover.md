(reference-command-line-interface-recover)=
# بازیابی (recover)

```{caution}
دستور `recover` منسوخ شده است و در نسخه آینده حذف خواهد شد. پس از حذف، تمام نمونه‌های `DELETED` به‌طور خودکار بازیابی خواهند شد.
```

دستور `multipass recover` نمونه‌ای را که توسط نسخه قدیمی‌تری از Multipass به عنوان حذف‌شده علامت‌گذاری شده بود، احیا می‌کند. نمونه‌هایی که با دستور فعلی `multipass delete` حذف شده‌اند، به طور دائم پاک می‌شوند و قابل بازیابی نیستند.

برای بازیابی هم‌زمان تمام نمونه‌های حذف‌شده، از گزینه `--all` استفاده کنید:

```{terminal}
:prompt: ">"

multipass recover --all

>
```

---

خروجی کامل دستور `multipass help recover` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass recover [options] <name> [<name> ...]
Recover deleted instances so they can be used again.

Options:
  -h, --help     Display this help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.
  --all          Recover all deleted instances

Arguments:
  name           Names of instances to recover
```

```{seealso}
{ref}`نحوه حذف یک نمونه <how-to-guides-manage-instances-remove-an-instance>`, [`delete`](/reference/command-line-interface/delete)
```
