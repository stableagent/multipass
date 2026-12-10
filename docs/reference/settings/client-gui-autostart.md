(reference-settings-client-gui-autostart)=
# client.gui.autostart

```{caution}
این تنظیم از نسخه ۱.۱۴ مااتی‌پس (Multipass) از رابط خط فرمان (CLI) حذف شده است.
اکنون این تنظیم فقط در [کلاینت رابط گرافیکی (GUI)](/reference/gui-client) در دسترس است.
```

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [کلاینت رابط گرافیکی](/reference/gui-client)

## کلید

`client.gui.autostart`

## توضیحات

اینکه آیا رابط گرافیکی (GUI) مالتی‌پاس باید هنگام راه‌اندازی سیستم به‌طور خودکار اجرا شود یا خیر.

## مقادیر احتمالی

هرگونه تغییر بزرگ و کوچک (Case-insensitive) در مقادیر `on`|`off`، `yes`|`no`، `1`|`0` یا `true`|`false`.

## مثال‌ها

`multipass set client.gui.autostart=true`

## مقدار پیش‌فرض

`true` (روی لینوکس و مک‌اواس این تنظیم تنها پس از اولین اجرای کلاینت (رابط خط فرمان یا رابط گرافیکی) اعمال می‌شود)
