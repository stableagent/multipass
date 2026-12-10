(reference-command-line-interface-exec)=
# exec

دستور `exec` دستورات مشخص‌شده را در داخل نمونه اجرا می‌کند. اولین آرگومان، نمونه‌ای است که دستورات روی آن اجرا می‌شوند، و `––` به‌صورت اختیاری گزینه‌های `multipass` را از بقیه بخش‌ها — یعنی خود دستوری که باید اجرا شود — جدا می‌کند:

```{terminal}
:prompt: ">"

multipass exec primary -- uname -r

4.15.0-48-generic
```

می‌توانید ورودی و خروجی استاندارد را به دستور یا از آن پایپ (pipe) کنید؛ برای مثال:

```{terminal}
:prompt: ">"

multipass exec primary -- lsb_release -a | grep ^Codename:

No LSB modules are available.
Codename:       bionic
```

اگر می‌خواهید گزینه‌هایی را به دستوری که در حال اجراست ارسال کنید، استفاده از جداکننده `––` الزامی است. گزینه‌های مربوط به خود دستور `exec` باید قبل از `––` مشخص شوند.

## پوشه کاری (Working directory)

می‌توانید به سه روش مختلف مشخص کنید که دستور باید در چه پوشه‌ای از نمونه اجرا شود.

1. گزینه `--working-directory <dir>` به مولتی‌پاس می‌گوید که دستور باید در پوشه `<dir>` اجرا شود. برای مثال:

   ```{terminal}
   :prompt: ">"

   multipass exec arriving-pipefish --working-directory /home -- ls -a

   .  ..  ubuntu
   ```

   دستور `ls -a` محتویات پوشه `/home` را نشان می‌دهد، زیرا از همان‌جا اجرا شده است.

2. ابتدا پوشه‌های متصل‌شده (Mount شده) را بررسی کنید. در صورتی که در حال اجرای نام مستعار (alias) روی سیستم میزبان از پوشه‌ای باشیم که روی نمونه متصل شده است، دستور از همان‌جا روی نمونه اجرا خواهد شد. اگر پوشه کاری روی نمونه متصل نشده باشد، دستور در پوشه پیش‌فرض روی نمونه اجرا خواهد شد. این رفتار پیش‌فرض است و برای اعمال این نگاشت نیازی به مشخص کردن پارامتر خاصی نیست.

3. دستور را مستقیماً در پوشه پیش‌فرض روی نمونه اجرا کنید (معمولاً `/home/ubuntu` است). پارامتری که این رفتار را اجبار می‌کند `--no-map-working-directory` است.

---

خروجی کامل دستور `multipass help exec` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass exec [options] <name> [--] <command>
Run a command on an instance

Options:
  -h, --help                      Displays help on commandline options
  -v, --verbose                   Increase logging verbosity. Repeat the 'v' in
                                  the short option for more detail. Maximum
                                  verbosity is obtained with 4 (or more) v's,
                                  i.e. -vvvv.
  -d, --working-directory <dir>   Change to <dir> before execution
  -n, --no-map-working-directory  Do not map the host execution path to a
                                  mounted path

Arguments:
  name                            Name of instance to execute the command on
  command                         Command to execute on the instance
```

```{seealso}
{ref}`نحوه استفاده از نام‌های مستعار دستورات نمونه <how-to-guides-manage-instances-use-instance-command-aliases>`, [دستور `exec` و پوسته‌ها در مولتی‌پاس](explanation-multipass-exec-and-shells), [`shell`](reference-command-line-interface-shell)
```
