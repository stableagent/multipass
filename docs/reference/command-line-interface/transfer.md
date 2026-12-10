(reference-command-line-interface-transfer)=
# انتقال (transfer)

دستور `multipass transfer` فایل‌ها را بین میزبان (host) و نمونه (instance) کپی می‌کند، بدون اینکه نیازی به اتصال (mount) یک پوشه روی نمونه باشد.

برای مثال، برای کپی کردن یک فایل محلی `local_file.txt` به پوشه خانه (home) پیش‌فرض نمونه `good-prawn`، از دستور زیر استفاده کنید:

```{code-block} text
multipass transfer local_file.txt good-prawn:.
```

برعکس، برای کپی کردن یک فایل `instance_file.txt` از پوشه خانه پیش‌فرض نمونه `ample-pigeon` به پوشه کاری فعلی، از دستور زیر استفاده کنید:

```{code-block} text
multipass transfer ample-pigeon:remote_file.txt .
```

فایل مبدأ می‌تواند ورودی استاندارد (stdin) میزبان باشد؛ در این صورت جریان داده روی فایل مقصد در نمونه نوشته خواهد شد. به همین ترتیب، مقصد می‌تواند خروجی استاندارد میزبان و مبدأ فایلی روی نمونه باشد. در هر دو حالت، ورودی و خروجی استاندارد با `-` مشخص می‌شوند.

اگر مسیر مقصد وجود نداشته باشد، می‌توانید از گزینه `--parents` استفاده کنید که هر پوشه والد مفقودی را ایجاد خواهد کرد. برای مثال، اگر دستور زیر را اجرا کنید:

```{code-block} text
multipass transfer local_file.txt ample-pigeon:non/existent/path/remote_file.txt
```

و سیستم به شما اطلاع دهد که:

```{code-block} text
[2022-10-11T13:07:25.789] [error] [sftp] remote target does not exist
```

می‌توانید از گزینه `--parents` برای ایجاد پوشه‌های والد مفقود استفاده کنید:

```{code-block} text
multipass transfer --parents local_file.txt ample-pigeon:non/existent/path/remote_file.txt
```

همچنین می‌توانید با استفاده از گزینه `--recursive` یک درخت پوشه کامل را کپی کنید:

```{code-block} text
multipass transfer --recursive ample-pigeon:dir .
```

```{caution}پیوندهای نمادین (symbolic links) در طول انتقال بازگشتی دنبال نمی‌شوند.```

هنگام کپی کردن از یک نمونه به میزبان، مسیرهای مبدأ می‌توانند حاوی کاراکترهای عام (wildcard) مانند `*`، `?` و بازه‌های کاراکتری باشند. مبدأ را داخل نقل‌قول قرار دهید تا شل میزبان الگو را بدون تغییر به مولتی‌پاس منتقل کند:

```{code-block} text
multipass transfer 'ample-pigeon:logs/*.txt' .
```

الگوهای کاراکتر عام با 항목‌های پنهان مطابقت ندارند، مگر اینکه بخش الگو با `.` شروع شود (برای مثال `logs/.*.txt`)، و الگویی که به `/` ختم می‌شود فقط با پوشه‌ها مطابقت دارد. هنگام کپی کردن در یک پوشه میزبان، چندین تطابق نیازمند یک مقصد پوشه‌ای است؛ نوشتن در `-` دقیقاً نیازمند یک تطابق است. کاراکترهای عام در مسیرهای مبدأ محلی طبق معمول توسط شل میزبان گسترش می‌یابند. مسیری که به صورت تحت‌اللفظی وجود دارد، همان‌طور که هست منتقل می‌شود، حتی اگر حاوی کاراکترهای عام باشد؛ برای تطبیق یک `[` تحت‌اللفظی در یک الگو، آن را در یک کلاس کاراکتری قرار دهید، مانند `logs/a_[[]*].txt`.

---

خروجی کامل دستور `multipass help transfer` گزینه‌های موجود را شرح می‌دهد:
```{code-block} text
Usage: multipass transfer [options] <source> [<source> ...] <destination>
Copy files and directories between the host and instances.

Options:
  -h, --help       Displays help on commandline options
  -v, --verbose    Increase logging verbosity. Repeat the 'v' in the short
                   option for more detail. Maximum verbosity is obtained with 4
                   (or more) v's, i.e. -vvvv.
  -r, --recursive  Recursively copy entire directories
  -p, --parents    Make parent directories as needed

Arguments:
  source           One or more paths to transfer, prefixed with <name:> for
                   paths inside the instance, or '-' for stdin
  destination      The destination path, prefixed with <name:> for a path
                   inside the instance, or '-' for stdout
```
