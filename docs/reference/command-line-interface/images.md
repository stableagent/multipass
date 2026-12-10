(reference-command-line-interface-images)=
# تصاویر (images)

دستور `multipass images` فهرست تصاویری را که مولتی‌پس می‌تواند برای اجرای نمونه‌ها با استفاده از [`launch`](/reference/command-line-interface/launch) در سیستم شما استفاده کند، به همراه اطلاعات نسخه مرتبط نمایش می‌دهد. برای مثال:

```{code-block} text
Image             Aliases                     Version          Description
22.04             jammy                       20261004         Ubuntu 22.04 LTS
24.04             noble                       20260926         Ubuntu 24.04 LTS
26.04             resolute,lts,ubuntu         20260927         Ubuntu 26.04 LTS
debian            trixie                      20261001         Debian 13
fedora                                        20260422         Fedora 44
```

اگر هیچ آرگومان ارائه نشود، `multipass images` فقط تصاویر را از ریموت‌های پیش‌فرض فهرست می‌کند.
گزینه `--all` شامل تصاویر از تمام ریموت‌های موجود می‌شود.

```{code-block} text
Remote              Image             Aliases                     Version          Description
(default)           22.04             jammy                       20261004         Ubuntu 22.04 LTS
(default)           24.04             noble                       20260926         Ubuntu 24.04 LTS
(default)           26.04             resolute,lts,ubuntu         20260927         Ubuntu 26.04 LTS
(default)           debian            trixie                      20261001         Debian 13
(default)           fedora                                        20260422         Fedora 44
core                core16                                        current          Ubuntu Core 16
core                core18                                        current          Ubuntu Core 18
...
snapcraft           26.04             resolute,lts,core26         20260802         Ubuntu 26.04 LTS
snapcraft           26.10             stonking,devel              20261006         Ubuntu 26.10
```

نام‌های مستعار راه‌اندازی (Launch aliases)، اطلاعات نسخه و یک توضیح مختصر در کنار هر نام در خروجی دستور نمایش داده می‌شوند.

راه‌اندازی یک تصویر با استفاده از نام یا نام مستعار آن نتیجه یکسانی می‌دهد. برای مثال، `multipass launch 23.10` و `multipass launch mantic` همان تصویر را راه‌اندازی خواهند کرد.

نام‌های مستعار `lts` و `devel` پویا هستند؛ یعنی بسته به نسخه اوبونتو، تصویری را که به آن اشاره می‌کنند هر از گاهی تغییر می‌دهند.

نام‌های مستعار موجود عبارتند از:
- `default` - تصویر پیش‌فرض روی آن ریموت
- `lts` - جدیدترین تصویر پشتیبانی بلندمدت (Long Term Support)
- `devel` - جدیدترین تصویر [سریال توسعه](https://launchpad.net/ubuntu/devel) (فقط روی `daily:`)
- `<codename>` - نام رمز یک [سریال اوبونتو](https://launchpad.net/ubuntu/+series)
- `<c>` - حرف اول نام رمز
- `<XX.YY>` - شماره نسخه یک سریال

فهرست تصاویر موجود به‌طور دوره‌ای به‌روزرسانی می‌شود. گزینه `--force-update` قبل از نمایش خروجی، به‌روزرسانی فوری فهرست را از سرورها اجبار می‌کند.

گزینه `--show-unsupported` شامل تصاویر قدیمی اوبونتو می‌شود که در مقطعی در دسترس بودند اما دیگر پشتیبانی نمی‌شوند. این یعنی برخی از ویژگی‌های مولتی‌پس ممکن است روی این تصاویر کار نکنند و هیچ پشتیبانی کاربری ارائه نمی‌شود. با این حال، آن‌ها همچنان برای آزمایش در دسترس هستند.

این دستور همچنین با ارائه یک فیلتر، از جستجو در میان تصاویر موجود پشتیبانی می‌کند.
این فیلتر می‌تواند موارد زیر باشد:
- نام یا نام مستعار تصویر،
- شماره نسخه اصلی (major version) آن،
- پیشوندی از نام آن یا یکی از نام‌های مستعار آن.

تطابق به صورت حساس به بزرگ و کوچک بودن حروف (case-insensitively) انجام نمی‌شود.

برای مثال:

```{code-block} text
$ multipass images res
Image             Aliases                     Version          Description
26.04             resolute,lts,ubuntu         20260927         Ubuntu 26.04 LTS

$ multipass images Lts --all
Remote              Image             Aliases                     Version          Description
(default)           26.04             resolute,lts,ubuntu         20260927         Ubuntu 26.04 LTS
daily               26.04             resolute,lts                20260927         Ubuntu 26.04 LTS
snapcraft           26.04             resolute,lts,core26         20260802         Ubuntu 26.04 LTS

$ multipass images 22 --show-unsupported
Image             Aliases                     Version          Description
22.04             jammy                       20261004         Ubuntu 22.04 LTS
22.10             kinetic                     20230716         Ubuntu 22.10
```

برای جستجوی تصاویر در یک ریموت خاص، می‌توان `<remote>:` را به عنوان پارامتر ارسال کرد.
برای نمونه، `multipass images daily:` این خروجی را برمی‌گرداند:

```{code-block} text
Image             Aliases                     Version          Description
22.04             jammy                       20261004         Ubuntu 22.04 LTS
24.04             noble                       20260926         Ubuntu 24.04 LTS
26.04             resolute,lts                20260927         Ubuntu 26.04 LTS
26.10             stonking,devel              20261006         Ubuntu 26.10
```

اگر کاربر فراموش کند دو نقطه (colon) اجباری را پس از نام ریموت قرار دهد، یک راهنمایی به او پیشنهاد می‌کند که دستور خود را با دو نقطه گمشده دوباره امتحان کند.

```{code-block} text
$ multipass images core
No images found. To search a specific remote, use ‘multipass images core:’
Run ‘multipass images --remotes’ to see all available remotes.
```

برای فهرست کردن تمام ریموت‌های موجود، از `multipass images --remotes` استفاده کنید:

```{code-block} text
Remote
core
daily
release
snapcraft
```

مشابه [`list`](/reference/command-line-interface/list)، دستور `images` از گزینه `--format` برای دریافت خروجی قابل خواندن توسط ماشین (`json`، `csv` یا `yaml`) پشتیبانی می‌کند.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های ثبت وقایع (log messages) به عنوان متن ساده به جریان خطای استاندارد چاپ می‌شوند و شکست‌ها با یک وضعیت خروجی غیرصفر اعلام می‌شوند.
```

---

خروجی کامل `multipass help images` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass images [options] [<remote>:][<filter>]
Lists available images matching <filter> for creating instances from.
With no query parameter, lists all images available from default remotes.

Options:
  -h, --help          Displays help on commandline options
  -v, --verbose       Increase logging verbosity. Repeat the 'v' in the short
                      option for more detail. Maximum verbosity is obtained with
                      4 (or more) v's, i.e. -vvvv.
  --remotes           List all available remotes.
  --all               Show images from all remotes.
  --show-unsupported  Show unsupported cloud images as well
  --format <format>   Output list in the requested format.
                      Valid formats are: table (default), json, csv and yaml.
                      The json, csv and yaml formats cover regular output only.
                      Errors and log messages are printed to the standard error
                      stream as plain text, with failures signaled by a non-zero
                      exit status.
  --force-update      Force the image information to update from the network

Arguments:
  query               An optional value to search for in [<remote>:][<filter>]
                      format, where <remote> is one of the available remotes. If
                      <remote> is omitted, the default remotes will be searched.
                      <filter> can be a codename, an alias, a major version, or
                      an alias prefix.
```
