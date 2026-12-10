(reference-command-line-interface-launch)=
# راه‌اندازی (launch)

دستور `multipass launch` بدون هیچ آرگومانی، یک نمونه جدید بر اساس تصویر پیش‌فرض و با استفاده از نامی که به طور تصادفی تولید شده است، ایجاد و راه‌اندازی می‌کند؛ برای مثال:

```{terminal}
:prompt: ">"

multipass launch

Launched: relishing-lionfish in zone1
```

سپس می‌توانید با استفاده از نام نمونه، به آن از طریق پوسته (shell) متصل شوید:

```{code-block} text
multipass shell relishing-lionfish
```

## تصویر و منابع

تنها آرگومان موقعیتی (optional positional argument) اختیاری، تصویری است که نمونه از روی آن راه‌اندازی می‌شود. برای اطلاع از نحوه یافتن اطلاعات درباره تصاویر موجود، به {ref}`تصاویر <reference-command-line-interface-images>` مراجعه کنید.

همچنین امکان ارائه یک نشانی وب (URL) کامل به تصویر وجود دارد (برای تصویری که روی میزبانِ اجراکننده‌ی `multipassd` در دسترس است، از `file://` استفاده کنید).

با ارسال گزینه‌های `--cpus`، `--disk` یا `--memory` می‌توانید به ترتیب با تغییر هسته‌های پردازنده (CPU) تخصیص‌یافته، فضای دیسک یا حافظه رم (RAM)، منابع در دسترسِ نمونه را تغییر دهید.

اگر می‌خواهید نمونه شما نام دلخواه خود را داشته باشد، از گزینه `--name` استفاده کنید. نام نمونه باید یکتا باشد و با {ref}`فرمت نام نمونه <reference-instance-name-format>` خاصی مطابقت داشته باشد.

## سفارشی‌سازی و شبکه

با ارسال یک نام فایل یا نشانی وب به `--cloud-init`، می‌توانید داده‌های کاربری را به [`cloud-init`](https://cloud-init.io/) ارائه دهید تا نمونه را در اولین بوت سفارشی‌سازی کنید. برای نمونه‌ها به [مستندات cloud-init](https://cloudinit.readthedocs.io/en/latest/topics/examples.html) مراجعه کنید.

برای {ref}`ایجاد یک نمونه با چندین رابط شبکه <create-an-instance-with-multiple-network-interfaces>` از گزینه `--network` استفاده کنید.

ارسال `--bridged` و `--network bridged` میانبرهایی برای `--network <name>` هستند که در آن `<name>` از طریق دستور `multipass set local.bridged-interface` پیکربندی می‌شود.

به طور پیش‌فرض، Multipass یک {ref}`منطقه دسترسی <explanation-availability-zone>` را به طور خودکار برای نمونه انتخاب می‌کند و در میان مناطق موجود می‌چرخد. برای راه‌اندازی نمونه در یک منطقه خاص، از گزینه `--zone` استفاده کنید. برای مشاهده فهرستی از مناطق شناخته‌شده برای Multipass و دسترسی آن‌ها، به [`multipass zones`](reference-command-line-interface-zones) مراجعه کنید.

## اتصالات (Mounts)

همچنین می‌توانید پس از راه‌اندازی نمونه، با استفاده از گزینه `--mount` پوشه‌ها را درون آن متصل کنید. این گزینه را می‌توان چندین بار با مسیرهای اتصال مختلف مشخص کرد. برای آشنایی با سینتکس و نمونه‌ها، به {ref}`نحوه اشتراک‌گذاری داده با یک نمونه <how-to-guides-manage-instances-share-data-with-an-instance>` مراجعه کنید.

## مهلت زمانی (Timeout)

برای تغییر مدت زمانی که Multipass منتظر بوت شدن و مقداردهی اولیه دستگاه می‌ماند، از گزینه `--timeout` استفاده کنید.

اگر مهلت زمانی به پایان برسد، دستور با وضعیت `75` خارج می‌شود. ممکن است راه‌اندازی نمونه در پس‌زمینه ادامه یابد. برای یافتن نمونه و بررسی وضعیت آن، `multipass list` را اجرا کنید. اگر زمان Multipass در حین انتظار برای مقداردهی اولیه نمونه به پایان رسید، cloud-init را با دستور زیر بررسی کنید:

```{code-block} text
multipass exec <vm-name> -- cloud-init status
```

اتصالات درخواستی با `--mount` تنها پس از راه‌اندازی و مقداردهی اولیه نمونه اعمال می‌شوند. اگر پیام مهلت زمانی گزارش داد که اتصالات انجام نشده‌اند، آن‌ها را به صورت دستی با `multipass mount` اعمال کنید.

---

خروجی کامل دستور `multipass help launch` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass launch [options] [[<remote>:]<image> | <url>]
Create and start a new instance.

Options:
  -h, --help                   Displays help on commandline options
  -v, --verbose                Increase logging verbosity. Repeat the 'v' in
                               the short option for more detail. Maximum
                               verbosity is obtained with 4 (or more) v's, i.e.
                               -vvvv.
  -c, --cpus <cpus>            Number of CPUs to allocate.
                               Minimum: 1, default: 1.
  -d, --disk <disk>            Disk space to allocate. Positive integers, in
                               bytes, or decimals, with K, M, G suffix.
                               Minimum: 1G, default: 5G.
  -m, --memory <memory>        Amount of memory to allocate. Positive integers,
                               in bytes, or decimals, with K, M, G suffix.
                               Minimum: 512M, default: 1G.
  -n, --name <name>            Name for the instance. If it is 'primary' (the
                               configured primary instance name), the user's
                               home directory is mounted inside the newly
                               launched instance, in 'Home'.
                               Valid names must consist of letters, numbers, or
                               hyphens, must start with a letter, and must end
                               with an alphanumeric character.
  --cloud-init <file> | <url>  Path or URL to a user-data cloud-init
                               configuration, or '-' for stdin.
  --network <spec>             Add a network interface to the instance, where
                               <spec> is in the "key=value,key=value" format,
                               with the following keys available:
                                name: the network to connect to (required), use
                               the networks command for a list of possible
                               values, or use 'bridged' to use the interface
                               configured via `multipass set
                               local.bridged-network`.
                                mode: auto|manual (default: auto)
                                mac: hardware address (default: random).
                               You can also use a shortcut of "<name>" to mean
                               "name=<name>".
  --bridged                    Adds one `--network bridged` network.
  --zone <zone>                The zone in which to launch the instance.
  --mount <source>:<target>    Mount a local directory inside the instance. If
                               <target> is omitted, the mount point will be
                               under /home/ubuntu/<source-dir>, where
                               <source-dir> is the name of the <source>
                               directory.
  --timeout <timeout>          Maximum time, in seconds, to wait for the
                               command to complete. Note that some background
                               operations may continue beyond that. By default,
                               instance startup and initialization is limited to
                               5 minutes each.

Arguments:
  image                        Optional image to launch. If omitted, then the
                               latest Ubuntu LTS will be used.
                               <remote> can be any of the available remotes
                               returned by ‘multipass images --remotes’. If
                               <remote> is omitted, image will be searched for
                               in one of the default remotes.
                               <image> can be a codename, an alias, a major
                               version, or an alias prefix.
                               <url> is a custom image URL that is in http://,
                               https://, or file:// format.
```

```{seealso}
{ref}`نحوه ایجاد یک نمونه <how-to-guides-manage-instances-create-an-instance>`، {ref}`منطقه دسترسی <explanation-availability-zone>`، {ref}`مناطق <reference-command-line-interface-zones>`
```
