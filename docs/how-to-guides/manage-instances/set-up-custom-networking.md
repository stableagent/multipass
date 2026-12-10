(how-to-guides-manage-instances-set-up-custom-networking)=
# راه‌اندازی شبکه سفارشی

> همچنین ببینید: [`launch`](reference-command-line-interface-launch)، [مواجهه با نمونه‌ها](explanation-instance)

این سند روش‌های مختلفی را برای ایجاد یک نمونه در مالتی‌پس (Multipass) با رابط‌های شبکه اضافی نشان می‌دهد.

(create-an-instance-with-multiple-network-interfaces)=
## ایجاد یک نمونه با یک شبکه پل‌زده (Bridged) یا سفارشی

> همچنین ببینید: [`launch --network`](reference-command-line-interface-launch)

مالتی‌پس می‌تواند با استفاده از دستور `multipass launch` همراه با گزینه `--network`، نمونه‌هایی با رابط‌های شبکه اضافی ایجاد کند. این کار با دستور [`networks`](reference-command-line-interface-networks) تکمیل می‌شود که می‌توانید از آن برای یافتن شبکه‌های میزبان موجود جهت پل‌زدن استفاده کنید.

این ویژگی فقط برای تصاویری پشتیبانی می‌شود که دارای [`cloud-init` پشتیبانی از پیکربندی شبکه نسخه ۲](https://cloudinit.readthedocs.io/en/latest/topics/network-config-format-v2.html) باشند، که این امر به نوبه خود مستلزم نصب [netplan](https://netplan.io/) است؛ به این معنی که شما به اوبونتو ۱۷.۱۰ و اوبونتو کور ۱۶ (به‌جز `snapcraft:core16`) یا نسخه‌های جدیدتر نیاز خواهید داشت.

گزینه `--network` را می‌توان چندین بار برای درخواست چندین رابط شبکه فراتر از رابط پیش‌فرض (که همیشه موجود است) استفاده کرد. هر بار که گزینه `--network` را اضافه می‌کنید، باید یک آرگومان نیز ارائه دهید که ویژگی‌های رابط مورد نظر را مشخص کند:

- `name` - این تنها مقدار الزامی است که برای شناسایی شبکه میزبان جهت اتصال دستگاه نمونه استفاده می‌شود (مقادیر ممکن را در [`networks`](reference-command-line-interface-networks) ببینید).
- `mode` - یا `auto` (پیش‌فرض) یا `manual`؛ در حالت `auto`، نمونه تلاش می‌کند شبکه را به‌طور خودکار پیکربندی کند.
- `mac` - آدرس مک سفارشی برای استفاده در دستگاه.

این ویژگی‌ها را می‌توان در قالب `<key>=<value>` مشخص کرد، اما یک فرم ساده‌تر تنها با `<name>` نیز برای رایج‌ترین حالت استفاده در دسترس است. در اینجا یک نمونه آورده شده است:

```{code-block} text
multipass launch --network en0 --network name=bridge0,mode=manual
```

می‌توانید با استفاده از دستور زیر، آدرس‌های IP تخصیص‌یافته به رابط‌های شبکه نمونه جدید "upbeat-whipsnake" را در سیستم بررسی کنید:

```{code-block} text
multipass exec upbeat-whipsnake -- ip -br address show scope global
```

نمونه خروجی:

```{code-block} text
enp0s3           UP             10.0.2.15/24
enp0s8           UP             192.168.1.146/24
enp0s9           DOWN
```

در نهایت، می‌توانید دستور `ping -c1 192.168.1.146` را از همان شبکه اجرا کنید تا مطمئن شوید که IP قابل دسترس است:

```{code-block} text
PING 192.168.1.146 (192.168.1.146): 56 data bytes
64 bytes from 192.168.1.146: icmp_seq=0 ttl=64 time=0.378 ms
...
```

در مثال بالا، ما رابط‌های زیر را در داخل نمونه دریافت کردیم:
- `enp0s3` - رابط پیش‌فرضی که نمونه می‌تواند از آن برای دسترسی به دنیای خارج استفاده کند و مالتی‌پس از آن برای ارتباط با نمونه استفاده می‌کند.
- `enp0s8` - رابطی که به `en0` روی میزبان متصل است و به‌طور خودکار پیکربندی می‌شود.
- `enp0s9` - رابطی که به `bridge0` روی میزبان متصل است و برای پیکربندی دستی آماده است.

### مسیریابی (Routing)

رابط‌های اضافی با متریک بالاتری (۲۰۰) نسبت به رابط پیش‌فرض (۱۰۰) پیکربندی می‌شوند. بنابراین، به‌طور پیش‌فرض نمونه فقط در صورتی از طریق آن‌ها مسیریابی می‌کند که تطابق بهتری با IP مقصد داشته باشند (به [ویکی‌پدیا | تطابق طولانی‌ترین پسوند](https://en.wikipedia.org/wiki/Longest_prefix_match) مراجعه کنید).

برای مثال، اگر دستور `multipass exec upbeat-whipsnake -- ip route` جدول مسیریابی زیر را برگرداند:

```{code-block} text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
default via 192.168.1.1 dev enp0s8 proto dhcp src 192.168.1.146 metric 200
10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15
10.0.2.2 dev enp0s3 proto dhcp scope link src 10.0.2.15 metric 100
192.168.1.0/24 dev enp0s8 proto kernel scope link src 192.168.1.146
192.168.1.1 dev enp0s8 proto dhcp scope link src 192.168.1.146 metric 200
```

سپس می‌توانید نحوه مسیریابی IPهای خاص را بررسی کنید:

```{code-block} text
multipass exec upbeat-whipsnake -- ip route get 91.189.88.181
```

در این مورد، برای مثال:
```{code-block} text
91.189.88.181 via 10.0.2.2 dev enp0s3 src 10.0.2.15 uid 1000
    cache
```

### پل‌زدن (Bridging)

در لینوکس، هنگام تلاش برای اتصال شبکه یک نمونه به یک دستگاه اترنت روی میزبان، مالتی‌پس ایجاد پل مورد نیاز را پیشنهاد می‌کند.

ابتدا دستور `multipass networks` را اجرا کنید؛ برای مثال:

```{code-block} text
Name             Type      Description
eth0             ethernet  Ethernet device
mpbr0            bridge    Network bridge for Multipass
virbr0           bridge    Network bridge
```

سپس، یک دستگاه اترنت را انتخاب کرده و یک نمونه جدید را با درخواست اتصال به آن راهanاندازی کنید، برای مثال از طریق `multipass launch --network eth0`. خروجی به شکل زیر خواهد بود:

```{code-block} text
Multipass needs to create a bridge to connect to eth0.
This will temporarily disrupt connectivity on that interface.

Do you want to continue? [y/N]:
```
مالتی‌پس برای انجام این کار به [NetworkManager](https://www.networkmanager.dev/) نیاز دارد. همچنین می‌توانید از رابط خط فرمان NetworkManager برای حذف پل استفاده کنید:
`nmcli connection delete br-eth0 br-eth0-child`.
برای به‌دست آوردن نام‌های واقعی اتصال از `nmcli connection show` استفاده کنید.

در نصب‌هایی که `NetworkManager` روی آن‌ها نصب نشده است (مانند اوبونتو سرور)، کاربر همچنان می‌تواند با روش‌های دیگر یک پل ایجاد کرده و آن را به مالتی‌پس منتقل کند. برای نمونه، این قطعه‌کد پیکربندی این کار را با Netplan انجام می‌دهد:

```{code-block} yaml
network:
  bridges:
    mybridge:
      dhcp4: true
      interfaces:
        - eth0
```

این کد در جایی از `/etc/netplan/` قرار می‌گیرد (مثلاً `/etc/netplan/50-custom.yaml`). پس از اجرای موفقیت‌آمیز `netplan try` یا `netplan apply`، مالتی‌پس پل جدید را با دستور `networks` نشان خواهد داد و نمونه‌ها می‌توانند به آن متصل شوند:

```{code-block} text
multipass launch --network mybridge
```

گزینه دیگر نصب `NetworkManager` است، اما سایر کنترل‌کننده‌های شبکه باید غیرفعال شوند تا از تداخل جلوگیری شده و پل‌های جدید دائمی شوند.

## ایجاد یک نمونه با DNS سفارشی

در برخی سناریوها، استفاده پیش‌فرض از DNS ارائه‌شده توسط سیستم کافی نخواهد بود. در این صورت، می‌توانید از گزینه `--cloud-init` در دستور [`launch`](reference-command-line-interface-launch) استفاده کنید یا پیکربندی شبکه را پس از راه‌اندازی نمونه تغییر دهید.

### رویکرد `--cloud-init`

> همچنین ببینید: [`launch --cloud-init`](reference-command-line-interface-launch)

برای استفاده از یک DNS سفارشی در نمونه‌های خود، می‌توانید از این قطعه‌کد `cloud-init` استفاده کنید:

```{code-block} yaml
#cloud-config
bootcmd:
- printf "[Resolve]\nDNS=8.8.8.8" > /etc/systemd/resolved.conf
- [systemctl, restart, systemd-resolved]
```

مقدار `8.8.8.8` را با سرور DNS دلخواه خود جایگزین کنید. سپس می‌توانید با استفاده از دستور زیر نمونه را راه‌اندازی کنید:

```{code-block} text
multipass launch --cloud-init systemd-resolved.yaml
```

### رویکرد Netplan

پس از بالا آمدن نمونه، می‌توانید فایل `/etc/netplan/50-cloud-init.yaml` را ویرایش کرده و ورودی `nameservers` را اضافه کنید:

```{code-block} yaml
network:
  ethernets:
    ens3:
      dhcp4: true
      match:
        macaddress: 52:54:00:fe:52:ee
      set-name: ens3
      nameservers:
        search: [mydomain]
        addresses: [8.8.8.8]
```

سپس می‌توانید آن را با دستور `sudo netplan try` تست کنید:

```{code-block} text
Do you want to keep these settings?

Press ENTER before the timeout to accept the new configuration

Changes will revert in 120 seconds
...
```
