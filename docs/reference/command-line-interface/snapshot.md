(reference-command-line-interface-snapshot)=
# snapshot

```{caution}
دستور `snapshot` روی درایور فریم‌ورک مجازی‌سازی اپل (Apple Virtualization) پشتیبانی نمی‌شود. به {ref}`driver-feature-disparities` مراجعه کنید.
```

دستور `multipass snapshot` از یک نمونه (instance) تصویر پشتیبان (snapshot) تهیه می‌کند؛ برای مثال:

```{terminal}
:prompt: ">"

multipass snapshot maximal-stag

Snapshot 'snapshot1' of 'maximal-stag' created.
```

تصویر پشتیبان تمام اطلاعات لازم برای بازگردانی بعدی نمونه به همان وضعیت را ضبط خواهد کرد.

## نمونه‌های در حال اجرا و معلق

اگر نمونه هنگام گرفتن تصویر پشتیبان در حال اجرا باشد،multipass باید ابتدا آن را متوقف کند. در یک ترمینال تعاملی، از شما درخواست تأیید می‌شود:

```{code-block} text
Instance 'maximal-stag' is running. Would you like to stop it, take a snapshot, and restart the instance? (yes/No)
```

اگر در عوض نمونه معلق باشد، از شما خواسته می‌شود ابتدا آن را از حالت تعلیق خارج کنید:

```{code-block} text
Instance 'maximal-stag' is suspended. Would you like to resume and stop it, take a snapshot, and then restart the instance? (yes/No)
```

اگر تأیید کنید، نمونه متوقف می‌شود (ابتدا اگر معلق بوده از حالت تعلیق خارج می‌شود)، تصویر پشتیبان گرفته می‌شود و نمونه دوباره به‌طور خودکار راه‌اندازی می‌شود. شما می‌توانید با ارسال گزینه `--restart` (یا `-r`) از این پرسش صرف‌نظر کنید؛ این گزینه بدون پرسش، نمونه را متوقف کرده، از آن تصویر پشتیبان می‌گیرد و دوباره راه‌اندازی می‌کند. اگر دستور به‌صورت غیرتعاملی اجرا شود (یعنی ورودی استاندارد یا خروجی استاندارد هدایت (redirect) شده باشد) و گزینه `--restart` داده نشده باشد، دستور با شکست مواجه می‌شود، زیرا هیچ راهی برای پرس‌وجو از کاربر جهت تأیید وجود ندارد.

## گزینه‌های `--name` و `--comment`

شما این اختیار را دارید که با استفاده از گزینه `--name`، نامی برای تصویر پشتیبان مشخص کنید که از همان فرمت {ref}`فرمت نام نمونه <reference-instance-name-format>` پیروی می‌کند.

اگر نامی مشخص نکنید، تصویر پشتیبان "snapshotN" نام‌گذاری خواهد شد که در آن N کل تعداد تصاویر پشتیبانی است که تاکنون از آن نمونه گرفته شده است. همچنین می‌توانید یک توضیحات اختیاری با `--comment` اضافه کنید. هر دوی این ویژگی‌ها را می‌توان بعداً با دستور [`set`](reference-command-line-interface-set)، از طریق کلیدهای تنظیمات تصویر پشتیبان که در {ref}`تنظیمات <reference-settings-index>` مستند شده‌اند، تغییر داد.

---

خروجی کامل دستور `multipass help snapshot` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass snapshot [options] instance
Take a snapshot of an instance that can later be restored to recover the current state.
Info: if the instance is running, you will be prompted to stop it before taking the
snapshot, unless the '--restart' option is given.

Options:
  -h, --help                   Displays help on commandline options
  -v, --verbose                Increase logging verbosity. Repeat the 'v' in
                               the short option for more detail. Maximum
                               verbosity is obtained with 4 (or more) v's, i.e.
                               -vvvv.
  -n, --name <name>            An optional name for the snapshot, subject to
                               the same validity rules as instance names (see
                               `help launch`). Default: "snapshotN", where N is
                               one plus the number of snapshots that were ever
                               taken for <instance>.
  --comment, -c, -m <comment>  An optional free comment to associate with the
                               snapshot. (Hint: quote the text to avoid spaces
                               being parsed by your shell)
  --restart, -r                Stop the instance if it is running before taking
                               the snapshot and start it after the snapshot has
                               been taken without an interactive prompt.

Arguments:
  instance                     The instance to take a snapshot of.
```

```{seealso}
{ref}`تصویر پشتیبان <explanation-snapshot>`، [`restore`](reference-command-line-interface-restore)، [`snapshots`](reference-command-line-interface-snapshots)، [`info`](reference-command-line-interface-info)، [`delete`](reference-command-line-interface-delete)
```
