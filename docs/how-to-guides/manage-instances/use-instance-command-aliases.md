(how-to-guides-manage-instances-use-instance-command-aliases)=
# استفاده از نام‌های مستعار دستورهای نمونه

> همچنین ببینید: [نمونه](explanation-instance).

این راهنما نحوه ایجاد، فهرست‌کردن، اجرا و حذف نام‌های مستعار (alias) برای دستورهایی که در یک نمونه اجرا می‌شوند را نشان می‌دهد.

## ایجاد یک نام مستعار

> همچنین ببینید: [`alias`](reference-command-line-interface-alias)

برای ایجاد یک نام مستعار که دستوری را روی یک نمونه مشخص اجرا می‌کند، از دستور [`alias`](reference-command-line-interface-alias) استفاده کنید. کد زیر از این دستور برای ایجاد نام مستعار `lscc` استفاده می‌کند که دستور `ls` را در داخل نمونه `crazy-cat` اجرا خواهد کرد:

```{code-block} text
multipass alias crazy-cat:ls lscc
```

پس از اجرای این دستور، نام مستعار `lscc` به گونه‌ای تعریف می‌شود که دستور `ls` را روی نمونه `crazy-cat` اجرا کند. اگر نام مستعار `lscc` ذکر نشود، نام مستعار به‌طور پیش‌فرض همان نام دستوری خواهد شد که باید اجرا شود (در اینجا `ls`).

### نگاشت دایرکتوری کاری

به‌طور پیش‌فرض، اگر پوشه میزبانی که نام مستعار را روی آن اجرا می‌کنید در نمونه متصل (mount) شده باشد، دایرکتوری کاری در نمونه به دایرکتوری متصل‌شده تغییر می‌کند. برای جلوگیری از این رفتار، هنگام تعریف نام مستعار از گزینه `--no-map-working-directory` استفاده کنید؛ برای مثال:

```{code-block} text
multipass alias crazy-cat:pwd pwdcc --no-map-working-directory
```

### زمینه‌های نام مستعار (Alias contexts)

> همچنین ببینید: [`prefer`](reference-command-line-interface-prefer)

```{caution}
تغییر زمینه و دستور `prefer` منسوخ شده‌اند. فقط زمینه `default` فعال باقی می‌ماند. زمینه‌های غیرپیش‌فرض موجود غیرفعال هستند، حتی اگر یکی از آن‌ها قبل از ارتقا انتخاب شده باشد.
```

زمینه‌ها مجموعه‌ای از نام‌های مستعار هستند. Multipass زمینه‌های غیرپیش‌فرض موجود و تعاریف آن‌ها را حفظ می‌کند تا بتوانید نام‌های مستعار را بررسی و بازآفرینی کنید، اما آن نام‌های مستعار نمی‌توانند اجرا شوند. این موضوع هم برای `multipass <alias>` و هم برای اسکریپت‌های نام مستعار روی `PATH` شما، از جمله نام‌های واجد شرایطِ زمینه، اعمال می‌شود.

برای انتقال یک نام مستعار غیرفعال، از `multipass aliases` برای یافتن نمونه، دستور و تنظیمات دایرکتوری کاری آن استفاده کنید. برای مثال، نام مستعار `secondary.lscc` را که `ls` را روی `cozy-canary` اجرا می‌کند، با یک نام یکتا بازآفرینی کنید:

```{code-block} text
multipass alias cozy-canary:ls ls-secondary
```

نام مستعار جدید متعلق به `default` است و می‌تواند با `multipass ls-secondary` اجرا شود. اگر تنظیمات دایرکتوری کاری اصلی `default` است، هنگام بازآفرینی آن `--no-map-working-directory` را بگنجانید.

تعریف غیرفعال تا زمانی که آن را حذف نکنید (مثلاً با `multipass unalias secondary.lscc`) در دسترس می‌ماند. `multipass prefer` یک خطا گزارش می‌کند و نمی‌تواند زمینه‌ها را دوباره فعال کند.

## فهرست‌کردن نام‌های مستعار موجود

> همچنین ببینید: [`aliases`](reference-command-line-interface-aliases)

برای مشاهده فهرست نام‌های مستعار تعریف‌شده تا این لحظه، از دستور `multipass aliases` استفاده کنید.

خروجی چیزی مشابه زیر خواهد بود:

```{code-block} text
Alias   Instance      Command   Context     Working directory   Context status
lscc    crazy-cat     ls        default*    map                 active
pwdcc   crazy-cat     pwd       default*    default             active
lscc    cozy-canary   ls        secondary   map                 inactive
```

زمینه فعال `default` با یک ستاره مشخص شده است. ستون `Context status` نام‌های مستعار قابل‌استفاده در `default` را از تعاریف حفظ‌شده در زمینه‌های غیرفعال متمایز می‌کند.

ستون `Working directory` به ما می‌گوید که نام مستعار روی کدام دایرکتوری میزبان اجرا خواهد شد. مقدار `default` به این معناست که نام مستعار در دایرکتوری کاری پیش‌فرض نمونه (معمولاً `/home/ubuntu`) اجرا خواهد شد. مقدار `map` به این معناست که اگر دایرکتوری میزبانی که کاربر نام مستعار را از آن فراخوانی می‌کند روی نمونه متصل شده باشد، نام مستعار روی دایرکتوری متصل‌شده در نمونه اجرا خواهد شد. مقدار تنها در صورتی `default` خواهد بود که آرگومان `--no-map-working-directory` در هنگام ایجاد نام مستعار حضور داشته باشد.

## اجرای یک نام مستعار

دو روش برای اجرای یک نام مستعار وجود دارد:
* `multipass <alias>`
* `<alias>`

### `multipass <alias>`

اولین روش اجرای یک نام مستعار، فراخوانی آن با `multipass <alias>` است، برای مثال:

```{code-block} text
multipass lscc
```

این دستور یک شل (shell) به درون نمونه `crazy-cat` باز می‌کند، `ls` را اجرا می‌کند و به خط فرمان میزبان بازمی‌گردد، درست مانند اینکه یک دستور `exec` باشد. نام مستعار موجود در `default` اجرا می‌شود؛ تعریف با همان نام در زمینه غیرفعال `secondary` نمی‌تواند اجرا شود.

همچنین می‌توانید از نام کامل (fully-qualified) یک نام مستعار در `default` استفاده کنید:

```{code-block} text
multipass default.lscc
```

آرگومان‌ها نیز پشتیبانی می‌شوند، به شرطی که هرگونه گزینه را با `--` جدا کنید:

```{code-block} text
multipass lscc -- -l
```

یا:

```{code-block} text
multipass default.lscc -- -l
```

### `<alias>`

روش دوم اجرای یک نام مستعار یک فرآیند دو مرحله‌ای است:

1. افزودن پوشه اسکریپت نام مستعار Multipass به مسیر سیستم (system path).
2. اجرای نام مستعار.

#### افزودن پوشه اسکریپت نام مستعار Multipass به مسیر سیستم

دستورالعمل‌های افزودن پوشه اسکریپت نام مستعار Multipass به مسیر سیستم، اولین باری که یک نام مستعار ایجاد می‌کنید نمایش داده می‌شوند و برای هر پلتفرم متفاوت هستند. برای مثال، وقتی دستور زیر را اجرا می‌کنید:

```{code-block} text
multipass alias crazy-cat:ls lscc
```

خروجی زیر نمایش داده می‌شود:

```{code-block} text
You'll need to add this to your shell configuration (.bashrc, .zshrc or so) for
aliases to work without prefixing with `multipass`:

PATH="$PATH:/home/user/snap/multipass/common/bin"
```

`````{tab-set}

````{tab-item} لینوکس (Linux)

در لینوکس، باید فایل پیکربندی شل را ویرایش کنید. در بیشتر توزیع‌های لینوکس، شل پیش‌فرض `bash` است. می‌توانید این گزینه را با ویرایش فایل `.bashrc` در دایرکتوری خانگی (home) کاربر با استفاده از یک ویرایشگر متن پیکربندی کنید؛ برای مثال:

```{code-block} text
nano ~/.bashrc
```

می‌توانید مسیر را با افزودن یک خط به فایل `.bashrc` اصلاح کنید، مانند:

```{code-block} text
export PATH="$PATH:/home/user/snap/multipass/common/bin"
```

```{note}
به یاد داشته باشید که پوشه صحیح را، همان‌طور که در خروجی دستور Multipass در بالا نشان داده شده است، جایگزین کنید و پس از اتمام کار، شل را مجدداً راه‌اندازی کنید.

اگر شل شما `zsh` است و نه `bash`, فایلی که باید تغییر کند `.zshrc` به جای `.bashrc` است. رویه کار یکسان است.
```

````

````{tab-item} مک‌اوس (macOS)

در مک‌اوس، باید فایل پیکربندی شل را ویرایش کنید. شل پیش‌فرض `zsh` است. می‌توانید این گزینه را با ویرایش فایل `.zshrc` در دایرکتوری خانگی کاربر با استفاده از یک ویرایشگر متن پیکربندی کنید.

می‌توانید مسیر را با افزودن یک خط به فایل `.zshrc` اصلاح کنید، مانند:


```{code-block} text
export PATH="$PATH:/Users/<username>/Library/Application Support/multipass/bin"
```

```{note}
به یاد داشته باشید که پوشه صحیح را، همان‌طور که در خروجی دستور Multipass در بالا نشان داده شده است، جایگزین کنید و پس از اتمام کار، شل را مجدداً راه‌اندازی کنید.
```

````

````{tab-item} ویندوز (Windows)

در ویندوز، برای دائمی کردن تغییر، از PowerShell برای ذخیره مسیر سیستم قدیمی، افزودن پوشه نام مستعار به آن و ذخیره مسیر جدید استفاده کنید:

```{code-block} text
$old_path = (Get-ItemProperty -Path 'Registry::HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Environment' -Name PATH).path
$new_path = “$old_path;C:\Users\<user>\AppData\Local\Multipass\bin”
Set-ItemProperty -Path 'Registry::HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Environment' -Name PATH -Value $new_path
```

فراموش نکنید ترمینال خود را مجدداً راه‌اندازی کنید. اکنون این پوشه به‌طور دائم به مسیر شما اضافه شده است و Multipass می‌تواند نام‌های مستعار را صرفاً با فراخوانی نام آن‌ها اجرا کند.

````

`````

#### اجرای نام مستعار

هنگامی که پوشه نام مستعار را به مسیر سیستم اضافه کردید، می‌توانید آن را مستقیماً از خط فرمان و بدون نیاز به ذکر نام `multipass` اجرا کنید؛ برای مثال:

```{code-block} text
lscc
```

یا:

```{code-block} text
default.lscc
```

از آنجا که مسیر به مسیر سیستم اضافه شده است، این دستور معادل `multipass lscc` است. آرگومان‌ها نیز پشتیبانی می‌شوند، بدون نیاز به `--`:

```{code-block} text
lscc -l
```

## حذف یک نام مستعار

> همچنین ببینید: [`unalias`](reference-command-line-interface-unalias)

در نهایت، برای حذف نام مستعار `lscc`، دستور زیر را اجرا کنید:

```{code-block} text
multipass unalias lscc
```

یا:

```{code-block} text
multipass unalias default.lscc
```

دستور `unalias` آرگومان‌های زیادی را می‌پذیرد و به شما اجازه می‌دهد بیش از یک نام مستعار را برای حذف مشخص کنید. برای مثال، می‌توانید هر دو نام مستعار `lscc` و `pwdcc` را همزمان حذف کنید:

```{code-block} text
multipass unalias lscc pwdcc
```

همچنین می‌توانید از گزینه `--all` برای حذف یکجای تمام نام‌های مستعار تعریف‌شده، از جمله موارد موجود در زمینه‌های غیرفعال، استفاده کنید:

```{code-block} text
multipass unalias --all
```

```{note}
نام‌های مستعار همچنین زمانی که نمونه‌ای که برای آن تعریف شده‌اند حذف می‌شود، پاک می‌شوند. این یعنی `multipass delete crazy-cat` نام‌های مستعار `lscc` و `pwdcc` را نیز حذف خواهد کرد.
```

<!-- Discourse contributors
<small>**Contributors:** @luisp , @saviq , @tmihoc , @andreitoterman , @itecompro , @ricab , @gzanchi , @sharder996</small>
-->
