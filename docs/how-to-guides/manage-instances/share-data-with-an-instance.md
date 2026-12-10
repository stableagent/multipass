(how-to-guides-manage-instances-share-data-with-an-instance)=
# اشتراک‌گذاری داده‌ها با یک نمونه

``` {seealso}
[نمونه](explanation-instance)، [ماینت](explanation-mount)، [نگاشت شناسه](explanation-id-mapping)، [`launch`](reference-command-line-interface-launch)، [`mount`](reference-command-line-interface-mount)، [`unmount`](reference-command-line-interface-unmount)، [`transfer`](reference-command-line-interface-transfer)
```

این راهنما نحوه اشتراک‌گذاری داده‌ها بین میزبان و یک نمونه را توضیح می‌دهد. برای انجام این کار دو روش وجود دارد:
* دستور `mount` که یک پوشه محلی را به یک پوشه جدید یا موجود در سیستم‌فایل نمونه نگاشت (Mount) می‌کند.
* دستور `transfer` که فایل‌ها را به داخل و خارج از یک نمونه کپی می‌کند.

## استفاده از `mount`

می‌توانید از دستور [`mount`](reference-command-line-interface-mount) برای اشتراک‌گذاری داده‌ها بین میزبان و یک نمونه استفاده کنید؛ این کار با در دسترس قرار دادن پوشه‌های خاصی از سیستم‌فایل میزبان در سیستم‌فایل نمونه، با دسترسی‌های خواندن و نوشتن انجام می‌شود. مسیرهای ماینت‌شده ماندگار هستند، به این معنی که تا زمانی که به‌طور صریح از حالت ماینت خارج (Unmount) نشوند، در دسترس باقی خواهند ماند.

سینتکس پایه دستور `mount` به شکل زیر است:

```{code-block} text
multipass mount <local path> <instance name>
```

به عنوان مثال، برای نگاشت دایرکتوری خانگی محلی خود در یک سیستم لینوکسی (که با `$HOME` شناخته می‌شود) به نمونه `keen-yak`، این دستور را اجرا کنید:

```{code-block} text
multipass mount $HOME keen-yak
```

می‌توانید نتیجه را با اجرای `multipass info keen-yak` بررسی کنید:

```{code-block} text
...
Mounts:         /home/michal => /home/michal
```

از این به بعد، دایرکتوری خانگی محلی `/home/michal` در داخل نمونه در دسترس خواهد بود.

هنگامی که با دستور [`shell`](reference-command-line-interface-shell) وارد نمونه می‌شوید، نمونه نیز ماینت‌های خود را فهرست می‌کند (به {ref}`explanation-mount-in-instance` مراجعه کنید).

اگر می‌خواهید یک دایرکتوری محلی را به مسیر متفاوتی در نمونه خود ماینت کنید، می‌توانید مسیر مقصد را به صورت زیر مشخص کنید:

```{code-block} text
multipass mount $HOME keen-yak:/some/path
```

```{caution}
اگر دایرکتوری `/some/path` از قبل در سیستم‌فایل نمونه وجود داشته باشد، محتویات آن به طور موقت توسط دایرکتوری ماینت‌شده پنهان ("پوشانده") می‌شوند، اما بازنویسی نمی‌شوند. پوشه اصلی دست‌نخورده باقی می‌ماند و اگر آن را از حالت ماینت خارج کنید، دوباره نمایان خواهد شد.

به همین دلیل، امکان ماینت کردن مسیر یک پوشه خارجی روی دایرکتوری `$HOME` نمونه وجود ندارد، زیرا این دایرکتوری همچنین شامل کلیدهای SSH مورد نیاز برای دسترسی به نمونه است: با پنهان کردن آن‌ها، دیگر نمی‌توانید از طریق شل (Shell) به نمونه متصل شوید.
```

همچنین می‌توانید هنگام ایجاد یک نمونه، با استفاده از دستور [`launch`](reference-command-line-interface-launch) و گزینه `--mount`، ماینت‌ها را تعریف کنید:

```{code-block} text
multipass launch --mount /local/path:/instance/path
```

### خارج کردن دایرکتوری‌های اشتراکی از حالت ماینت (Unmounting)

برای خارج کردن مسیرهای ماینت‌شده قبلی از حالت ماینت، از دستور [`unmount`](reference-command-line-interface-unmount) استفاده کنید.

می‌توانید مسیر پوشه را برای لغو ماینت مشخص کنید:

```{code-block} text
multipass unmount keen-yak:/home/michal
```

یا اگر هیچ مسیری را مشخص نکنید، تمام پوشه‌های اشتراکی را به یکباره از حالت ماینت خارج کنید:

```{code-block} text
multipass unmount keen-yak
```

## استفاده از `transfer`

همچنین می‌توانید از دستور [`transfer`](reference-command-line-interface-transfer) برای کپی کردن فایل‌ها از سیستم‌فایل محلی خود به سیستم‌فایل نمونه و بالعکس استفاده کنید.

برای نشان دادن اینکه یک فایل در داخل یک نمونه قرار دارد، پیشوند `<instance name>:` را به مسیر آن اضافه کنید.

به عنوان مثال، برای کپی کردن فایل‌های `crontab` و `fstab` از دایرکتوری `/etc` در نمونه `keen-yak` به پوشه `/home/michal` در سیستم‌فایل میزبان:

```{code-block} text
multipass transfer keen-yak:/etc/crontab keen-yak:/etc/fstab /home/michal
```

فایل‌ها با نگاشت صحیح کاربر کپی خواهند شد، همانطور که با اجرای دستور `ls -l /home/michal` خواهید دید:

```{code-block} text
...
-rw-r--r-- 1 michal michal 722 Oct 18 12:13 /home/michal/crontab
-rw-r--r-- 1 michal michal  82 Oct 18 12:13 /home/michal/fstab
...
```

برعکس، اگر می‌خواهید این فایل‌ها را از سیستم‌فایل محلی خود به داخل نمونه کپی کنید، این دستور را اجرا کنید:

```{code-block} text
multipass transfer /etc/crontab /etc/fstab keen-yak:/home/michal
```

در این صورت، خروجی دستور `ls -l /home/michal` بر روی نمونه به شکل زیر خواهد بود:
```{code-block} text
...
-rw-rw-r-- 1 ubuntu ubuntu 722 Oct 18 12:14 crontab
-rw-rw-r-- 1 ubuntu ubuntu  82 Oct 18 12:14 fstab
...
```

برای اطلاعات بیشتر در مورد نحوه نگاشت شناسه‌های کاربر و گروه بین میزبان و نمونه توسط دستور mount، به [نگاشت شناسه](explanation-id-mapping) نیز مراجعه کنید.

<!-- Discourse contributors
<small>**Contributors:** @saviq, @nhart, @andreitoterman, @ricab, @gzanchi </small>
-->
