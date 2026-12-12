(reference-settings-local-instance-name-snapshot-name-name)=
# local.\<instance-name\>.\<snapshot-name\>.name

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`snapshot`](/reference/command-line-interface/snapshot)، [نمونه](/explanation/instance)

## کلید

`local.<instance-name>.<snapshot-name>.name`

که در آن `<instance-name>` نام یک نمونه (Instance) از مولتی‌پاس و `<snapshot-name>` نام فعلی یکی از ذخیره‌گرفت‌ها (Snapshot)ی آن است.

## توضیحات

نامی که ذخیره‌گرفت را در محدوده نمونه‌اش شناسایی می‌کند. نام‌های ذخیره‌گرفت نمی‌توانند تکراری باشند.

## مقادیر ممکن

هر نامی که از قوانین مشابه [نام‌های نمونه](/reference/instance-name-format) پیروی کند و در حال حاضر توسط ذخیره‌گرفت دیگری استفاده نشده باشد.

## مثال‌ها

`multipass set local.relative-lion.snaphot2.name=primed`

## مقدار پیش‌فرض

نامی که هنگام گرفته شدن ذخیره‌گرفت به آن اختصاص داده شده بود.
