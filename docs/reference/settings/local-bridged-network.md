(reference-settings-local-bridged-network)=
# local.bridged-network

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`launch`](/reference/command-line-interface/launch)، [`networks`](/reference/command-line-interface/networks)، {ref}`create-an-instance-with-multiple-network-interfaces`، [افزودن یک شبکه به یک نمونه موجود](/how-to-guides/manage-instances/add-a-network-to-an-existing-instance)، [`local.<instance-name>.bridged`](/reference/settings/local-instance-name-bridged)

## کلید

`local.bridged-network`

## توضیحات

نام اینترفیسی که هنگام اجرای میانبر `launch --bridged`، نمونه به آن متصل می‌شود.

## مقادیر ممکن

هر نامی که از خروجی [`multipass networks`](/reference/command-line-interface/networks) به دست بیاید.

اعتبار‌سنجی به دستور [`launch`](/reference/command-line-interface/launch) موکول می‌شود.

## مثال‌ها

`multipass set local.bridged-network=en0`

## مقدار پیش‌فرض

`<empty>` (`""`).
