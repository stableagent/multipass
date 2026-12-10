---
myst:
  html_meta:
    description: نحوه انتخاب و راه‌اندازی درایور مولتی‌پس (Multipass) در لینوکس، مک‌اواس و ویندوز، از جمله QEMU، چارچوب مجازی‌سازی اپل (AppleVZ) و Hyper-V.
---

(how-to-guides-customise-multipass-set-up-the-driver)=
# نحوه راه‌اندازی درایور

> هم چنین ببینید: {ref}`explanation-driver`، {ref}`reference-settings-local-driver`

این سند نحوه انتخاب، راه‌اندازی و مدیریت درایورهای پشتیبان مولتی‌پس (Multipass) را نشان می‌دهد. مولتی‌پس از پیش‌فرض‌های منطقی برخوردار است، بنابراین این یک گام اختیاری است.

## درایور پیش‌فرض

`````{tab-set}

````{tab-item} لینوکس (Linux)
:sync: Linux

به طور پیش‌فرض، مولتی‌پس روی لینوکس از درایور `qemu` استفاده می‌کند.

````

````{tab-item} مک‌اواس (macOS)
:sync: macOS

به طور پیش‌فرض، مولتی‌پس روی مک‌اواس از درایور `qemu` استفاده می‌کند.

````

````{tab-item} ویندوز (Windows)
:sync: Windows

به طور پیش‌فرض، مولتی‌پس روی ویندوز از درایور `hcs` استفاده می‌کند.

````

`````

## نصب یک درایور جایگزین

`````{tab-set}

````{tab-item} لینوکس (Linux)
:sync: Linux

روی لینوکس، فقط درایور `qemu` پشتیبانی می‌شود، بنابراین تغییر `local.driver` امکان‌پذیر نیست.

````

````{tab-item} مک‌اواس (macOS)
:sync: macOS

یک گزینه جایگزین، استفاده از چارچوب مجازی‌سازی اپل (Apple Virtualization framework) است.

برای تغییر درایور مولتی‌پس به چارچوب مجازی‌سازی اپل، این دستور را اجرا کنید:

```{code-block} text
multipass set local.driver=applevz
```

از این به بعد، تمام نمونه‌های (instances) راه‌اندازی شده با `multipass launch` در پس‌زمینه از چارچوب مجازی‌سازی اپل استفاده خواهند کرد.

````

````{tab-item} ویندوز (Windows)
:sync: Windows

شما می‌توانید هایپروایزری را که مولتی‌پس استفاده می‌کند به Hyper-V تغییر دهید.

```{note}
درایور Hyper-V از نسخه 1.17 مولتی‌پس منسوخ شده است (ببینید [مهاجرت از Hyper-V به درایور HCS در ویندوز](/how-to-guides/customise-multipass/migrate-from-hyperv-to-hcs-on-windows)).
```

برای تغییر درایور مولتی‌پس به Hyper-V، این دستور را اجرا کنید:

```{code-block} powershell
multipass set local.driver=hyperv
```

از آن پس، تمام نمونه‌های (instances) راه‌اندازی شده با multipass launch در پس‌زمینه از Hyper-V استفاده خواهند کرد.

````

`````

## بازگشت به درایور پیش‌فرض

> هم چنین ببینید: {ref}`reference-command-line-interface-stop`، {ref}`reference-settings-local-driver`

`````{tab-set}

````{tab-item} لینوکس (Linux)
:sync: Linux

روی لینوکس، تنها یک درایور وجود دارد و تغییر آن امکان‌پذیر نیست.

````

````{tab-item} مک‌اواس (macOS)
:sync: macOS

اگر می‌خواهید به درایور پیش‌فرض بازگردید، اجرا کنید:

```{code-block} text
multipass set local.driver=qemu
```

نمونه‌ها به درایوری که با آن ایجاد شده‌اند گره خورده‌اند؛ پس از تغییر، تا زمانی که به درایور قبلی بازنگردید، قابل مشاهده نخواهند بود.

````

````{tab-item} ویندوز (Windows)
:sync: Windows

اگر می‌خواهید به درایور پیش‌فرض بازگردید:

```{code-block} powershell
multipass set local.driver=hcs
```

نمونه‌ها به درایوری که با آن ایجاد شده‌اند گره خورده‌اند؛ پس از تغییر، تا زمانی که به درایور قبلی بازنگردید، قابل مشاهده نخواهند بود.

````

`````
