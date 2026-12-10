(reference-command-line-interface-delete)=
# delete

دستور `multipass delete` نمونه‌ها (instances) یا اسنپ‌شات‌های (snapshots) مشخص‌شده به‌عنوان آرگومان را حذف می‌کند.

شما می‌توانید چندین آرگومان را در یک دستور حذف، از جمله هم نمونه‌ها و هم اسنپ‌شات‌ها، وارد کنید؛ برای مثال:

```{terminal}
:prompt: ">"

multipass delete legal-takin calm-squirrel.snapshot2

Instance 'legal-takin' and snapshot 'calm-squirrel.snapshot2' will be deleted permanently. Would you like to proceed? [y/N]: y
legal-takin is deleted.
calm-squirrel.snapshot2 is deleted.
```

برای رد شدن از مرحله تأیید، مثلاً در اسکریپت‌ها، از گزینه `--force` استفاده کنید. زمانی که مولتی‌پاس (Multipass) نتواند درخواست تأیید کند (مثلاً وقتی دستور در یک ترمینال تعاملی اجرا نمی‌شود)، دستور با خطا مواجه خواهد شد مگر اینکه `--force` داده شود.

گزینه `--all` تمام نمونه‌ها و اسنپ‌شات‌های آن‌ها را حذف خواهد کرد. در هنگام استفاده از این گزینه دقت کنید.

---

خروجی دستور `multipass help delete` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass delete [options] <instance>[.snapshot] [<instance>[.snapshot] ...]
Permanently delete instances and snapshots (in stopped instances).
Deleted instances and snapshots cannot be recovered after deletion.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.
  --all          Delete all instances and snapshots
  --force        Do not ask for confirmation

Arguments:
  name           Names of instances and snapshots to delete
```

```{seealso}
{ref}`نحوه حذف یک نمونه <how-to-guides-manage-instances-remove-an-instance>`
```
