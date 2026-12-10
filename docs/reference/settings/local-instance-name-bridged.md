(reference-settings-local-instance-name-bridged)=
# local.\<instance-name\>.bridged

> همچنین ببینید: [`get`](/reference/command-line-interface/get)، [`set`](/reference/command-line-interface/set)، [`local.bridged-network`](/reference/settings/local-bridged-network)، [نحوه افزودن شبکه‌ها به نمونه‌های موجود](/how-to-guides/manage-instances/add-a-network-to-an-existing-instance)

## کلید

`local.<instance-name>.bridged`

که در آن `<instance-name>` نام یک نمونه (Instance) از مولتی‌پاس است.

## توضیحات

اینکه آیا ماشین مجازی به پل (Bridge) ترجیح‌داده‌شده‌ای که در حال حاضر توسط `local.<instance-name>.bridged` تعریف شده است متصل هست یا خیر.

تنظیم کردن این مقدار روی `true` باعث می‌شود نمونه به آن رابط شبکه میزبان متصل (Bridged) شود.

حذف کردن یک شبکه پل‌زده (Bridged) از یک نمونه در حال حاضر پشتیبانی نمی‌شود.

## مقادیر ممکن

این تنظیم می‌تواند یک مقدار بولین (`true` یا `false`) داشته باشد. با این حال، در حال حاضر، فقط می‌توان آن را به‌صورت دستی روی `true` تنظیم کرد و نمی‌توان آن را روی `false` قرار داد.

مقدار این تنظیم به مقدار [`local.bridged-network`](/reference/settings/local-bridged-network) بستگی دارد؛ یعنی با توجه به شبکه ترجیح‌داده‌شده‌ی پیکربندی‌شده و شبکه‌هایی که تاکنون به نمونه اضافه شده‌اند، به‌صورت پویا تغییر می‌کند.

## مثال‌ها

`multipass set local.ultimate-grosbeak.bridged=true`

اگر نمونه `ultimate-grosbeak` با دستور `multipass launch --network eth0` راه‌اندازی شده باشد، تا زمانی که مقدار `local.bridged-network` برابر با `eth0` باشد، نتیجه‌ی دستور `multipass get local.ultimate-grosbeak.bridged` برابر با `true` خواهد بود.

اگر دستور `multipass set local.bridged-network=eth1` را اجرا کنید، نتیجه‌ی دستور `multipass get local.ultimate-grosbeak.bridged` به `false` تبدیل خواهد شد. در آن نقطه، می‌توانید دستور `multipass set local.ultimate-grosbeak.bridged=true` را اجرا کنید تا نمونه `ultimate-grosbeak` با `eth1` پل‌زده شود.

### اتصال پل‌زده (Bridged) به یک رابط شبکه فیزیکی

در برخی پلتفرم‌ها/بک‌اندها، مولتی‌پاس نمی‌تواند نمونه‌ها را مستقیماً به کنترل‌کننده‌های رابط شبکه (NIC) فیزیکی متصل کند. در این صورت، مولتی‌پاس پیشنهاد می‌کند که یک پل/سوئیچ روی میزبان متصل به آن NIC ایجاد شود. سپس نمونه به آن پل/سوئیچ متصل می‌شود و همان اثری را به دست می‌آورد که گویی مستقیماً به NIC فیزیکی متصل شده است. نمونه‌ای که به این شکل به‌صورت غیرمستقیم با یک NIC فیزیکی متصل شده است نیز از نظر مولتی‌پاس به عنوان پل‌زده‌شده با آن NIC در نظر گرفته می‌شود.

برای مثال، اگر شبکه ترجیح‌داده‌شده `eth1` باشد و نمونه `ultimate-grosbeak` با یک پل `br-eth1` که به `eth1` لینک شده است متصل باشد، آنگاه `multipass get local.ultimate-grosbeak.bridged` مقدار `true` را برمی‌گرداند.

## مقدار پیش‌فرض

اگر نمونه با شبکه ترجیح‌داده‌شده پل‌زده شده باشد `true`، در غیر این صورت `false`.
