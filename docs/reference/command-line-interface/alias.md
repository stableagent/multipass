(reference-command-line-interface-alias)=
# نام مستعار (alias)

> همچنین ببینید: [نحوه استفاده از نام‌های مستعار دستورات](/how-to-guides/manage-instances/use-instance-command-aliases).

دستور `alias` به مالتی‌پاس (Multipass) امکان می‌دهد تا یک نام مستعار دائمی برای اجرای دستورات روی یک نمونه (instance) مشخص ایجاد کند. سینتکس آن به شرح زیر است:

```{code-block} text
multipass alias instance:command [name]
```

اگر `name` (نام) مشخص نشود، به طور پیش‌فرض همان `command` (دستور) در نظر گرفته خواهد شد.

پس از اجرای این دستور، یک نام مستعار جدید برای اجرای `command` روی نمونه‌ی مورد نظر تعریف می‌شود.

به طور پیش‌فرض، اگر پوشه‌ی میزبان (host) که نام مستعار در آن اجرا می‌شود روی نمونه متصل (mount) شده باشد، دایرکتوری کاری نمونه به دایرکتوری متصل‌شده تغییر می‌کند. با تعریف نام مستعار با گزینه `--no-map-working-directory` می‌توان از این رفتار جلوگیری کرد.

---

خروجی کامل دستور `multipass help alias` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass alias [options] <definition> [<name>]
Create an alias to be executed on a given instance.

Options:
  -h, --help                      Displays help on commandline options
  -v, --verbose                   Increase logging verbosity. Repeat the 'v' in
                                  the short option for more detail. Maximum
                                  verbosity is obtained with 4 (or more) v's,
                                  i.e. -vvvv.
  -n, --no-map-working-directory  Do not automatically map the host execution
                                  path to a mounted path

Arguments:
  definition                      Alias definition in the form
                                  <instance>:<command>
  name                            Name given to the alias being defined,
                                  defaults to <command>
```
