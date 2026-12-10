(reference-command-line-interface-help)=
# راهنما (help)

دستور `multipass help` بدون هیچ آرگومانی، تمام دستورات موجود را به همراه توضیحات مختصری فهرست می‌کند. این دستور یک آرگومان `<command>` را برای دریافت راهنمای تفصیلی درباره دستور مورد نظر می‌پذیرد.

خروجی نمونه:

```{code-block} text
Usage: multipass [options] <command>
Create, control and connect to cloud instances.

This is a command line utility for multipass, a
service that manages cloud instances.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.

Available commands:
...
```

برای کسب اطلاعات در مورد دستورات موجود، [مرجع رابط خط فرمان (CLI)](/reference/command-line-interface/index) ما را ببینید.

گزینه `--verbose` میزان جزئیات خروجی را افزایش می‌دهد و می‌توانید آن را (تا سه بار) تکرار کنید تا خروجی‌های بیشتری دریافت کنید. به طور پیش‌فرض، فقط خطاها نمایش داده می‌شوند؛ با `-v` اخطارها اضافه می‌شوند، `-vv` پیام‌های اطلاعاتی را فعال می‌کند و `-vvv` اطلاعات عیب‌یابی را چاپ می‌کند.
