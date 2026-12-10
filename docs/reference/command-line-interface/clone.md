(reference-command-line-interface-clone)=
# clone (کلون کردن)

```{note}
دستور `clone` از نسخه ۱.۱۵.۰ به بعد در مالتی‌پاس (Multipass) در دسترس است.
```

دستور `multipass clone` یک کپی (کلون) از یک نمونه (instance) ایجاد می‌کند. نمونه کلون‌شده یک نمونه مستقل است که در زمان کلون‌سازی، از نظر پیکربندی، نرم‌افزارهای نصب‌شده و داده‌ها، رونوشتی از نمونه اصلی محسوب می‌شود. کلون کردن یک نمونه می‌تواند برای اهداف پشتیبان‌گیری، آزمایش یا ایجاد ماشین‌های مجازی (VM) یکسان از روی یک قالب کاری مفید باشد.

در حال حاضر، فقط نمونه‌هایی که در وضعیت `Stopped` (متوقف‌شده) هستند را می‌توان کلون کرد.

شما می‌توانید دستور `clone` را روی یک نمونه مبدأ بدون هیچ گزینه اضافی اجرا کنید. برای مثال، دستور `multipass clone natty-nilgai` خروجی زیر را تولید خواهد کرد:

```{terminal}
:prompt: ">"

multipass clone natty-nilgai

Cloned from natty-nilgai to natty-nilgai-clone1.
```

به طور پیش‌فرض، دستور `multipass clone` به طور خودکار نامی را برای نمونه کلون‌شده با استفاده از قالب *<نام_مبدأ_ماشین_مجازی>-cloneN* تولید می‌کند که در آن *N* نشان‌دهنده تعداد نمونه‌های کلون‌شده از آن نمونه مبدأ خاص است که از ۱ شروع می‌شود. در این مثال، نام ماشین مجازی مبدأ "natty-nilgai" است و نام تولیدشده خودکار برای کلون آن "natty-nilgai-clone1" می‌باشد.

همچنین می‌توانید با استفاده از گزینه `--name` و پیروی از [قالب استاندارد نام نمونه](/reference/instance-name-format)، یک نام دلخواه برای نمونه کلون‌شده مشخص کنید. برای مثال:

```{terminal}
:prompt: ">"

multipass clone natty-nilgai --name custom-clone

Cloned from natty-nilgai to custom-clone.
```

---

خروجی کامل دستور `multipass help clone` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass clone [options] <source_name>
Create an independent copy of an existing (stopped) instance.

Options:
  -h, --help                     Displays help on commandline options
  -v, --verbose                  Increase logging verbosity. Repeat the 'v' in
                                 the short option for more detail. Maximum
                                 verbosity is obtained with 4 (or more) v's,
                                 i.e. -vvvv.
  -n, --name <destination-name>  An optional custom name for the cloned
                                 instance. The name must follow the usual
                                 validity rules (see "help launch"). Default:
                                 "<source_name>-cloneN", where N is the Nth
                                 cloned instance.

Arguments:
  source_name                    The name of the source instance to be cloned
```
