(reference-command-line-interface-prefer)=
# prefer

> همچنین ببینید: [نحوه استفاده از نام‌های مستعار دستورات](/how-to-guides/manage-instances/use-instance-command-aliases)

```{caution}
دستور `prefer` منسوخ شده است و در نسخه آینده حذف خواهد شد. برای جلوگیری از تغییر زمینه‌های نام مستعار، از نام‌های مستعار یکتا استفاده کنید.
```

دستور `prefer` قبلاً زمینه‌های نام مستعار (alias contexts) را تغییر می‌داد. این دستور در طول دوره منسوخ شدن همچنان شناخته می‌شود، اما به جای ایجاد یا تغییر زمینه‌ها، یک خطا برمی‌گرداند.

فقط زمینه `default` فعال است. نام‌های مستعار آن به کار خود ادامه می‌دهند. زمینه‌های غیرپیش‌فرض موجود غیرفعال هستند: تعاریف آن‌ها در [`aliases`](/reference/command-line-interface/aliases) قابل مشاهده می‌ماند، اما حتی با استفاده از یک نام واجد شرایطِ زمینه نیز قابل اجرا نیستند.

برای استفاده از یک تعریف از زمینه غیرفعال، آن را با استفاده از [`alias`](/reference/command-line-interface/alias) و با انتخاب یک نام یکتا در `default` دوباره ایجاد کنید. برای مراحل مهاجرت به [استفاده از نام‌های مستعار دستورات نمونه](/how-to-guides/manage-instances/use-instance-command-aliases) مراجعه کنید.

---

خروجی کامل دستور `multipass help prefer` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass prefer [options] <name>
Switch the current alias context. If it does not exist, create it before switching.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.

Arguments:
  name           Name of the context to switch to
```
