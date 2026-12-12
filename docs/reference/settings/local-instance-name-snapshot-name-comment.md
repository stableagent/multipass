(reference-settings-local-instance-name-snapshot-name-comment)=
# local.\<نام-نمونه\>.\<نام-نقطه-بازگشتی\>.comment

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`snapshot`](/reference/command-line-interface/snapshot)

## کلید

`local.<instance-name>.<snapshot-name>.comment`

که در آن `<instance-name>` نام یک نمونه (instance) از ماتی‌پس و `<snapshot-name>` نام فعلی یکی از نقاط بازگشتی (snapshot) آن است.

## توضیحات

یک متن اختیاری و آزاد که با نقطه بازگشتی مرتبط است. این ویژگی می‌تواند برای توصیف نقطه بازگشتی، تشخیص نقش آن، یا هر هدف دیگری استفاده شود.

## مقادیر ممکن

هر رشته‌ای که ترمینال شما بتواند آن را رمزگذاری کند.

## مثال‌ها

`multipass set local.relative-lion.snaphot2.comment="Got it! 😏"`

## مقدار پیش‌فرض

نظری که هنگام تهیه نقطه بازگشتی به آن اختصاص داده شده بود.
