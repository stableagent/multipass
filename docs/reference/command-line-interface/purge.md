(reference-command-line-interface-purge)=
# purge

```{caution}
دستور `purge` منسوخ شده است و در نسخه آینده حذف خواهد شد. به جای آن از `multipass delete <instance>` استفاده کنید.
```

دستور `multipass purge` تمام نمونه‌هایی را که در وضعیت `Deleted` (حذف‌شده) قرار دارند، به‌طور دائم پاک می‌کند. این کار تمام آثار نمونه را نابود می‌کند و غیرقابل بازگشت است.

برای مثال:

```{terminal}
:prompt: ">"

multipass purge

*** Warning: `multipass purge` is deprecated and will be removed in an upcoming release. ***

Use `multipass delete <instance>` to permanently delete an instance.
```

---

خروجی کامل دستور `multipass help purge` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass purge [options]
Purge all deleted instances permanently, including all their data.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.
```

```{seealso}
{ref}`نحوه حذف یک نمونه <how-to-guides-manage-instances-remove-an-instance>`, [`delete`](/reference/command-line-interface/delete), [`recover`](/reference/command-line-interface/recover)
```
