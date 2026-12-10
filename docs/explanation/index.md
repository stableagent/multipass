---
myst:
  html_meta:
    description: "توضیح مفاهیم کلیدی مالتی‌پاس: معماری مرجع، سرویس و درایور، نمونه‌های ماشین مجازی، تصاویر، نماهای لحظه‌ای، اتصال پوشه‌ها و امنیت."
---

(explanation-index)=
# توضیحات

راهنماهای زیر زمینه مفهومی و شفاف‌سازی را در مورد موضوعات کلیدی مربوط به استفاده و پیکربندی مالتی‌پاس ارائه می‌دهند.

## معماری

این موضوعات پایه‌های نحوه عملکرد مالتی‌پاس روی ماشین شما را پوشش می‌دهند و یک نمای کلی از ساختار و اجزای آن ارائه می‌کنند.

- [معماری مرجع](explanation-reference-architecture): یک نمای کلی از نحوه ساختاردهی مالتی‌پاس، از جمله کلاینت‌ها، دیمون، فضای ذخیره‌سازی، نمونه‌ها و شبکه‌سازی.
- [میزبان (Host)](explanation-host)
- [پلتفرم](explanation-platform)
- [سرویس](explanation-service)
- [درایور](explanation-driver)



## نمونه‌ها

این راهنماها چرخه عمر، هویت و منابع ماشین‌های مجازی که ایجاد می‌کنید را توضیح می‌دهند.

- [نمونه (Instance)](explanation-instance)
- {ref}`منطقه دسترسی (Availability zone) <explanation-availability-zone>`
- [تصویر (Image)](explanation-image)
- [کلیدها و مقادیر تنظیمات](explanation-settings-keys-values)

## استفاده از مالتی‌پاس

مفاهیم مربوط به تعامل و گسترش قابلیت‌های نمونه‌های شما.

- [اجرای فرمان و پوسته‌ها در مالتی‌پاس](explanation-multipass-exec-and-shells)
- [اتصال پوشه (Mount)](explanation-mount)
- [نام مستعار (Alias)](explanation-alias)
- [نمای لحظه‌ای (Snapshot)](explanation-snapshot)

در مالتی‌پاس، یک **نام مستعار (alias)** میانبری برای فرمانی است که در داخل یک نمونه مشخص اجرا می‌شود.

## امنیت و کارایی

پیشینه فنی در مورد محافظت از محیط خود و اطمینان از اجرای کارآمد آن.

- [امنیت](explanation-security-index)
- [احراز هویت](explanation-authentication)
- [نگاشت شناسه‌ها (ID mapping)](explanation-id-mapping)
- [درباره کارایی](explanation-about-performance)

---

## واژه‌نامه

(explanation-alias)=
### نام مستعار (Alias)

``` {seealso}
همچنین ببینید: [`alias`](/reference/command-line-interface/alias)، [نحوه استفاده از نام‌های مستعار فرمان](/how-to-guides/manage-instances/use-instance-command-aliases).
```
در مالتی‌پاس، یک **نام مستعار (alias)** میانبری برای فرمانی است که در داخل یک نمونه مشخص اجرا می‌شود.


(explanation-host)=
### میزبان (Host)

در مالتی‌پاس، **میزبان (host)** به ماشین فیزیکی واقعی اشاره دارد که مالتی‌پاس روی آن در حال اجراست.


```{toctree}
:titlesonly:
:maxdepth: 2
:hidden:

reference-architecture
platform
service
driver
instance
availability-zone
image
settings-keys-values
multipass-exec-and-shells
mount
snapshot
security/index
authentication
id-mapping
about-performance
```
