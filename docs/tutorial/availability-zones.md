(tutorial-availability-zones)=
# مناطق در دسترسی چندپاس با یک وب‌سرویس دارای توازن بار

در این آموزش، ما از مناطق در دسترسی (availability zones) چندپاس برای ساخت یک وب‌سرویس ساده و با دسترسی بالا استفاده خواهیم کرد. ما سه وب‌سرویس Nginx، هرکدام در یک منطقه در دسترسی، و یک نمونه (instance) چهارم به‌عنوان متوازن‌کننده بار (load balancer) برای توزیع ترافیک بین آن‌ها را مستقر خواهیم کرد.

در دنیای واقعی، مناطق در دسترسی خوشه‌هایی از مراکز داده در یک منطقه خاص هستند. چندپاس شبیه‌سازی محلی مناطق در دسترسی را برای اهداف توسعه فراهم می‌کند.

برای تکمیل این آموزش، به چندپاس نسخه ۱.۱۷ یا بالاتر نصب‌شده روی هاست خود نیاز دارید.

## بررسی مناطق موجود

چندپاس با مجموعه ثابتی از مناطق در دسترسی عرضه می‌شود. پیش از شروع، آن‌ها را به همراه وضعیت‌شان فهرست کنید:

```bash
multipass zones
```

نمونه خروجی:

```text
Name    State       Subnet
zone1   Available   192.168.252.0/24
zone2   Available   192.168.253.0/24
zone3   Available   192.168.254.0/24
```

```{note}
چندپاس به هر منطقه زیرشبکه (subnet) خاص خود را اختصاص می‌دهد و جداسازی شبکه بین مناطق در دسترسی دنیای واقعی را شبیه‌سازی می‌کند.
```

ما وب‌سرویس‌های خود را در `zone1`، `zone2` و `zone3` پخش خواهیم کرد.

## راه‌اندازی وب‌سرویس‌ها

ابتدا، بیایید یک وب‌سرویس را در هر منطقه در دسترسی راه‌اندازی کنیم. ما صفحات فرود (landing pages) آن‌ها را سفارشی‌سازی می‌کنیم تا به راحتی ببینیم کدام منطقه پاسخ می‌دهد.

### راه‌اندازی و پیکربندی سرور اول (zone1)

```bash
multipass launch --name web-a --zone zone1
multipass exec web-a -- sudo apt-get update
multipass exec web-a -- sudo apt-get install -y nginx
```

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
multipass exec web-a -- bash -c 'echo "<h1>Welcome to web-a in zone1</h1>" | sudo tee /var/www/html/index.html'
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
multipass exec web-a -- bash -c "echo '<h1>Welcome to web-a in zone1</h1>' | sudo tee /var/www/html/index.html"
```

````

`````

### راه‌اندازی و پیکربندی سرور دوم (zone2)

```bash
multipass launch --name web-b --zone zone2
multipass exec web-b -- sudo apt-get update
multipass exec web-b -- sudo apt-get install -y nginx
```

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
multipass exec web-b -- bash -c 'echo "<h1>Welcome to web-b in zone2</h1>" | sudo tee /var/www/html/index.html'
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
multipass exec web-b -- bash -c "echo '<h1>Welcome to web-b in zone2</h1>' | sudo tee /var/www/html/index.html"
```

````

`````

### راه‌اندازی و پیکربندی سرور سوم (zone3)

```bash
multipass launch --name web-c --zone zone3
multipass exec web-c -- sudo apt-get update
multipass exec web-c -- sudo apt-get install -y nginx
```

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
multipass exec web-c -- bash -c 'echo "<h1>Welcome to web-c in zone3</h1>" | sudo tee /var/www/html/index.html'
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
multipass exec web-c -- bash -c "echo '<h1>Welcome to web-c in zone3</h1>' | sudo tee /var/www/html/index.html"
```

````

`````

## راه‌اندازی متوازن‌کننده بار

اکنون یک نمونه چهارم را به‌عنوان متوازن‌کننده بار راه‌اندازی می‌کنیم. ما آن را به‌طور صریح در `zone3` قرار می‌دهیم تا دقیقا بدانیم کجا قرار دارد، و از HAProxy که یک متوازن‌کننده بار متن‌باز و محبوب است، برای توزیع ترافیک در هر سه منطقه استفاده می‌کنیم.

```bash
multipass launch --name load-balancer --zone zone3
multipass exec load-balancer -- sudo apt-get update
multipass exec load-balancer -- sudo apt-get install -y haproxy
```

### پیکربندی HAProxy

متوازن‌کننده بار برای ارسال درخواست‌های ورودی به وب‌سرویس‌ها، به آدرس IP هرکدام نیاز دارد. این آدرس‌ها را دریافت کنید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
WEB_A_IP=$(multipass info web-a --format csv | awk -F, 'NR>1 {print $5}')
WEB_B_IP=$(multipass info web-b --format csv | awk -F, 'NR>1 {print $5}')
WEB_C_IP=$(multipass info web-c --format csv | awk -F, 'NR>1 {print $5}')
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
$WEB_A_IP = (multipass info web-a --format csv | ConvertFrom-Csv).Ipv4
$WEB_B_IP = (multipass info web-b --format csv | ConvertFrom-Csv).Ipv4
$WEB_C_IP = (multipass info web-c --format csv | ConvertFrom-Csv).Ipv4
```

````

`````

یک فایل پیکربندی به‌صورت محلی ایجاد کرده و آن را به متوازن‌کننده بار منتقل کنید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
cat << EOF > haproxy.cfg

frontend http_front
    bind *:80
    default_backend http_back

backend http_back
    balance roundrobin
    server web-a $WEB_A_IP:80 check
    server web-b $WEB_B_IP:80 check
    server web-c $WEB_C_IP:80 check
EOF

multipass transfer haproxy.cfg load-balancer:
multipass exec load-balancer -- sudo mv /home/ubuntu/haproxy.cfg /etc/haproxy/haproxy.cfg
multipass exec load-balancer -- sudo systemctl restart haproxy
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
@"
frontend http_front
    bind *:80
    default_backend http_back

backend http_back
    balance roundrobin
    server web-a ${WEB_A_IP}:80 check
    server web-b ${WEB_B_IP}:80 check
    server web-c ${WEB_C_IP}:80 check
"@ | Set-Content -Encoding ascii haproxy.cfg

multipass transfer haproxy.cfg load-balancer:
multipass exec load-balancer -- sudo mv /home/ubuntu/haproxy.cfg /etc/haproxy/haproxy.cfg
multipass exec load-balancer -- sudo systemctl restart haproxy
```

````

`````

## تست دسترسی بالا

آدرس IP متوازن‌کننده بار خود را پیدا کنید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
LB_IP=$(multipass info load-balancer --format csv | awk -F, 'NR>1 {print $5}')
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
$LB_IP = (multipass info load-balancer --format csv | ConvertFrom-Csv).Ipv4
```

````

`````

از این به بعد، درخواست‌ها را فقط به متوازن‌کننده بار ارسال کنید. او تصمیم می‌گیرد که کدام سرور پشتیبان (backend) سالم پاسخ دهد. آن را یک بار پرس‌وجو (query) کنید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
curl http://$LB_IP
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
curl.exe "http://$LB_IP"
```

````

`````

*خروجی مورد انتظار:*

```text
<h1>Welcome to web-a in zone1</h1>
```

دستور را دوباره اجرا کنید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
curl http://$LB_IP
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
curl.exe "http://$LB_IP"
```

````

`````

این بار، پاسخ از وب‌سرویس بعدی در منطقه در دسترسی دیگری می‌آید:

```text
<h1>Welcome to web-b in zone2</h1>
```

### شبیه‌سازی خرابی یک منطقه

برای شبیه‌سازی قطعی یک منطقه در دسترسی کامل، `zone1` را غیرفعال کنید. چندپاس به زور تمام نمونه‌های موجود در آن منطقه را خاموش می‌کند و آن‌ها را تا زمانی که منطقه دوباره فعال شود خاموش نگه می‌دارد، که این آینه‌ای از از دست رفتن یک منطقه توسط ارائه‌دهنده ابری واقعی است:

```bash
multipass disable-zones zone1
```

پس از چند لحظه، آدرس همان متوازن‌کننده بار را سه بار پرس‌وجو کنید. HAProxy تشخیص می‌دهد که `web-a` در دسترس نیست و درخواست‌ها را به وب‌سرویس‌های زنده ارسال می‌کند:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
curl http://$LB_IP
curl http://$LB_IP
curl http://$LB_IP
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
curl.exe "http://$LB_IP"
curl.exe "http://$LB_IP"
curl.exe "http://$LB_IP"
```

````

`````

*خروجی مورد انتظار (ترتیب ممکن است متفاوت باشد):*

```text
<h1>Welcome to web-b in zone2</h1>
<h1>Welcome to web-c in zone3</h1>
<h1>Welcome to web-b in zone2</h1>
```

توجه کنید که هیچ‌یک از پاسخ‌ها از `web-a` در `zone1` نمی‌آیند.

### از کار انداختن منطقه دوم

اکنون `zone2` را نیز غیرفعال کنید، به‌طوری که فقط `zone3` سالم بماند:

```bash
multipass disable-zones zone2
```

دوباره متوازن‌کننده بار را پرس‌وجو کنید. با از کار افتادن دو منطقه، هر درخواست فقط می‌تواند از `web-c` در `zone3` بیاید:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
curl http://$LB_IP
curl http://$LB_IP
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
curl.exe "http://$LB_IP"
curl.exe "http://$LB_IP"
```

````

`````

*خروجی مورد انتظار:*

```text
<h1>Welcome to web-c in zone3</h1>
<h1>Welcome to web-c in zone3</h1>
```

## نتیجه‌گیری

شما یک وب‌سرویس با دسترسی بالا ساخته‌اید که هر سه منطقه در دسترسی را پوشش می‌دهد. حتی زمانی که یک منطقه کامل آفلاین می‌شود، کاربران شما همچنان می‌توانند از طریق مناطق سالم به برنامه دسترسی داشته باشند، که قدرت اضافه‌بار زیرساخت (infrastructure redundancy) را با چندپاس نشان می‌دهد.

## پاکسازی محیط

### بازیابی مناطق

هر دو منطقه را دوباره آنلاین کنید. نمونه‌هایی که هنگام غیرفعال شدن مناطق در حال اجرا بودند، به‌طور خودکار دوباره شروع به کار می‌کنند:

```bash
multipass enable-zones zone1 zone2
```

پس از چند لحظه، `web-a` و `web-b` دوباره به چرخه اضافه می‌شوند و متوازن‌کننده بار یک بار دیگر به هر سه منطقه خدمت‌رسانی می‌کند.

اکنون بیایید نمونه‌ها را حذف کنیم، منابع آن‌ها را روی ماشین میزبان خود آزاد کنیم و فایل پیکربندی محلی HAProxy را پاک کنیم:

`````{tab-set}

````{tab-item} Linux/macOS
:sync: Linux/macOS

```bash
multipass delete web-a web-b web-c load-balancer
rm haproxy.cfg
```

````

````{tab-item} Windows PowerShell
:sync: Windows PowerShell

```powershell
multipass delete web-a web-b web-c load-balancer
Remove-Item haproxy.cfg
```

````

`````