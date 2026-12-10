(reference-settings-local-driver)=
# local.driver

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [درایور](/explanation/driver)، [نحوه راه‌اندازی درایور](/how-to-guides/customise-multipass/set-up-the-driver)

## کلید

`local.driver`

## توضیحات

یک رشته متنی که زیرساخت مجازی‌ساز (هایپروایزر) در حال استفاده را مشخص می‌کند.

## مقادیر ممکن

  - `qemu` در لینوکس
  - `hcs` و `hyperv` (منسوخ‌شده) در ویندوز
  - `qemu` و `applevz` در مک‌اواس

## مقادیر پیش‌فرض

  - `qemu` در مک‌اواس و لینوکس
  - `hcs` در ویندوز

```{note}
از نسخه ۱.۱۷ مالتی‌پس به بعد، `hyperv` منسوخ شده است. به [مهاجرت از Hyper-V به درایور HCS در ویندوز](/how-to-guides/customise-multipass/migrate-from-hyperv-to-hcs-on-windows) مراجعه کنید.
```
