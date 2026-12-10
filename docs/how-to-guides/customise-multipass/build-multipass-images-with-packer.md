(how-to-guides-customise-multipass-build-multipass-images-with-packer)=
# ساخت ایمیج‌های ماوتی‌پَس با Packer

```{note}
ایمیج‌های سفارشی فقط روی لینوکس پشتیبانی می‌شوند.
```

[Packer](https://developer.hashicorp.com/packer) ابزاری است که به شما امکان می‌دهد ایمیج‌ها را برای اجرا در محیط‌های مختلف (دوباره) بسازید. ماوتی‌پَس نیز می‌تواند این ایمیج‌ها را اجرا کند، به شرطی که برخی الزامات رعایت شوند (یعنی ایمیج باید روی هایپروایزر در حال استفاده بوت شود و [cloud-init](https://cloudinit.readthedocs.io/en/latest/) در دسترس باشد).

## راه‌اندازی پوشه ساخت

ساده‌ترین راه این است که از یک [ایمیج ابری اوبونتو](https://cloud-images.ubuntu.com/) موجود شروع کنید. ساختار پایه پروژه به صورت زیر است (می‌توانید روی نام فایل‌ها کلیک کنید تا محتویات آن‌ها را ببینید، فایل `meta-data` به صورت عمده خالی است):

```{code-block} text
├── cloud-data
│   ├── meta-data
│   └── <a href="https://paste.ubuntu.com/p/6vbtNXttqZ/">user-data</a>
└── <a href="https://pastebin.ubuntu.com/p/nJsGtWk2N3/">template.json</a>

1 directory, 3 files
```

برای مشخص کردن یک ایمیج یا نوع ایمیج متفاوت، فیلدهای `iso_checksum` و `iso_url` را در فایل `template.json` تغییر دهید.

## ساخت ایمیج

شما باید QEMU و Packer را نصب کنید (مثلاً با دستور `sudo apt install qemu packer`)، و از آنجا می‌توانید دستورات زیر را اجرا کنید:

```{code-block} text
packer build template.json
multipass launch file://$PWD/output-qemu/packer-qemu --disk 5G
```

اکنون، وارد نمونه (instance) جدید ایجاد شده شوید، برای مثال:

```{code-block} text
multipass shell tolerant-hammerhead
```

## سفارشی‌سازی ایمیج

اکنون که مراحل بالا برای شما کار می‌کند، نمونه تستی را با دستور `multipass delete tolerant-hammerhead` حذف کنید و بخش زیر را در فایل `template.json` ویرایش نمایید:

```json
        {
            "type": "shell",
            "inline": ["echo Your steps go here."]
        },
```

هر کاری که اینجا انجام دهید در ایمیج نهایی منعکس خواهد شد. شما می‌توانید بسته‌ها را نصب کنید، سرویس‌ها را پیکربندی کنید، یا هر کار دیگری که روی یک سیستم در حال اجرا امکان‌پذیر است را انجام دهید. برای هر چیزی که نیاز به دسترسی‌های مدیریتی دارد به `sudo` (بدون نیاز به رمز عبور) احتیاج خواهید داشت، یا می‌توانید خط زیر را به پروویژنر بالا اضافه کنید تا کل اسکریپت با سطح دسترسی ممتاز اجرا شود:

```json
            "execute_command": "sudo sh -c '{{ .Vars }} {{ .Path }}'",
```

## گام‌های بعدی

برای کسب اطلاعات درباره سازنده QEMU، سایر پروویژنرها و پیکربندی‌های آن‌ها و همچنین هر چیز دیگری که ممکن است مفید باشد، به [مستندات Packer](https://developer.hashicorp.com/packer/docs) مراجعه کنید. همچنین می‌توانید `user-data` را با سایر [ماژول‌های](https://cloudinit.readthedocs.io/en/latest/reference/modules.html) `cloud-init` گسترش دهید تا ایمیج خود را پروویژن کنید.

به گفتگو در [انجمن ماوتی‌پَس](https://discourse.ubuntu.com/c/project/multipass/21/) بپیوندید و درباره ایمیج‌های خود به ما بگویید!
