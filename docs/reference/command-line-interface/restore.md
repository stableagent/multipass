(reference-command-line-interface-restore)=
# بازیابی (restore)

```{caution}
اسنپ‌شات‌ها روی درایور چارچوب مجازی‌سازی اپل (Apple Virtualization framework) پشتیبانی نمی‌شوند، بنابراین این دستور هیچ اسنپ‌شاتی را روی آن درایور پیدا نمی‌کند. نگاه کنید به {ref}`driver-feature-disparities`.
```

دستور `multipass restore` یک نمونه (instance) را به حالتی که در زمان گرفته شدن اسنپ‌شات مشخص‌شده داشته است، بازمی‌گرداند.

برای مثال، وقتی دستور زیر را اجرا می‌کنید:

```{terminal}
:prompt: ">"

multipass restore relative-lion.snapshot2

Do you want to take a snapshot of relative-lion before discarding its current state? [Y/n]: y
Snapshot taken: relative-lion.snapshot3
Snapshot restored: relative-lion.snapshot2
```

همان‌طور که در مثال نشان داده شده است، بدون هیچ گزینه اضافی، دستور پیشنهاد می‌کند که یک اسنپ‌شات دیگر بگیرید. این اسنپ‌شات خودکار، وضعیت فعلی نمونه را قبل از دور انداختن آن ذخیره می‌کند. نام‌گذاری آن مطابق با قرارداد نام‌گذاری پیش‌فرض دستور [`snapshot`](reference-command-line-interface-snapshot) خواهد بود و دارای یک توضیح خودکار برای نشان دادن هدف آن است.

در مثال ما، اگر اجرا کنید:

```{terminal}
:prompt: ">"

multipass info relative-lion.snapshot3 | grep Comment

Comment:        Before restoring snapshot2
```

می‌توانید از گزینه `--destructive` (یا `-d`) برای رد کردن سؤال و دور انداختن وضعیت فعلی استفاده کنید. اگر دستور به صورت غیرتعاملی اجرا شود (یعنی ورودی استاندارد یا خروجی استاندارد هدایت (redirect) شده باشد)، این پرچم الزامی است، زیرا هیچ راهی برای پرسیدن تایید از کاربر وجود ندارد.

---

خروجی کامل `multipass help restore` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass restore [options] <instance>.<snapshot>
Restore an instance to the state of a previously taken snapshot.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  -d, --destructive  Discard the current state of the instance

Arguments:
  instance.snapshot  The instance to restore and snapshot to use, in
                     <instance>.<snapshot> format, where <instance> is the name
                     of an instance, and <snapshot> is the name of a snapshot
```

```{seealso}
{ref}`اسنپ‌شات <explanation-snapshot>`, [`snapshot`](reference-command-line-interface-snapshot), [`list`](reference-command-line-interface-list), [`info`](reference-command-line-interface-info), [`delete`](reference-command-line-interface-delete)
```
