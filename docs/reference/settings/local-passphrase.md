(reference-settings-local-passphrase)=
# local.passphrase

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`authenticate`](/reference/command-line-interface/authenticate)

## کلید

`local.passphrase`

## توضیحات

عبارت عبور برای احراز هویت کاربران با سرویس مولتی‌پاس، از طریق دستور [`authenticate`](/reference/command-line-interface/authenticate).

عبارت عبور را می‌توان مستقیماً در خط فرمان وارد کرد؛ اگر از آن صرف‌نظر شود، از کاربر خواسته می‌شود تا آن را وارد کند.

<!-- TODO: این بخش از تنظیمات مربوط به درخواست‌ها احتمالاً باید به صورت جداگانه مستند شود -->

## مقادیر احتمالی

هر رشته‌ای

## مثال‌ها

`multipass set local.passphrase`

## مقدار پیش‌فرض

تنظیم نشده (که توسط دستور `multipass get` به شکل `false` نمایش داده می‌شود)
