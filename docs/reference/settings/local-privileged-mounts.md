(reference-settings-local-privileged-mounts)=
# local.privileged-mounts

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`mount`](/reference/command-line-interface/mount)، [متصل کردن (Mount)](/explanation/mount)

## کلید

`local.privileged-mounts`

## توضیحات

کنترل می‌کند که آیا دستور [`mount`](/reference/command-line-interface/mount) مجاز است یا خیر.

## مقادیر ممکن

هر ترکیبی از حروف بزرگ و کوچک برای مقادیر `on`|`off`، `yes`|`no`، `1`|`0` یا `true`|`false`.

## مثال‌ها

`multipass set local.privileged-mounts=Yes`

## مقدار پیش‌فرض

 - `true` روی لینوکس و مک‌اواس (macOS)
 - `false` روی ویندوز
