(reference-settings-client-apps-windows-terminal-profiles)=
# client.apps.windows-terminal.profiles

> همچنین نگاه کنید به: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [نحوه یکپارچه‌سازی با ویندوز ترمینال](/how-to-guides/customise-multipass/integrate-with-windows-terminal)

## کلید

`client.apps.windows-terminal.profiles`

## توضیحات

کدام پروفایل‌ها باید در ویندوز ترمینال (Windows Terminal) فعال شوند.
<!-- TODO: نیاز به توضیح دارد -->

## مقادیر ممکن

مقادیر زیر پشتیبانی می‌شوند:

  - مقدار `primary` برای فعال کردن یک پروفایل برای {ref}`primary-instance`. توجه داشته باشید که این مقدار مستقل از نام اصلی (primary) پیکربندی‌شده است.
  - مقدار `none` برای غیرفعال کردن تمامی پروفایل‌ها.

## نمونه‌ها

- `multipass set client.apps.windows-terminal.profiles=none`

## مقدار پیش‌فرض

`primary` (یک پروفایل برای نمونه `primary` در صورت یافت شدن ویندوز ترمینال اضافه می‌شود)
