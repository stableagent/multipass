(how-to-guides-manage-instances-add-a-network-to-an-existing-instance)=
# افزودن شبکه به یک نمونه موجود

```{seealso}
[`networks`](reference-command-line-interface-networks)، [`get`](reference-command-line-interface-get)، [`set`](reference-command-line-interface-set)، [`local.<instance-name>.bridged`](reference-settings-local-instance-name-bridged)
````

این راهنما توضیح می‌دهد که چگونه می‌توان یک نمونه (instance) موجود در مولتی‌پس (Multipass) را با شبکه‌های موجود پل‌زدایی (bridge) کرد.

```{caution}
این ویژگی از نسخه ۱.۱۴ به بعد مولتی‌پس در دسترس است.
```

ابتدا، باید یک شبکه ترجیحی سراسری در مولتی‌پس برای پل‌زدایی انتخاب کنید (همیشه می‌توانید بعداً آن را تغییر دهید). برای این کار، تمام شبکه‌های موجود را با استفاده از دستور [`multipass networks`](reference-command-line-interface-networks) فهرست کنید. خروجی چیزی شبیه به زیر خواهد بود:

```{code-block} text
Name      Type       Description
br-eth0   bridge     Network bridge with eth0
br-eth1   bridge     Network bridge with eth1
eth0      ethernet   Ethernet device
eth1      ethernet   Ethernet device
mpbr0     bridge     Network bridge for Multipass
virbr0    bridge     Network bridge
```

شبکه ترجیحی (برای مثال، `eth0`) را با استفاده از دستور [`set`](reference-command-line-interface-set) تنظیم کنید:

```{code-block} text
multipass set local.bridged-network=eth0
```

پیش از پل‌زدایی شبکه، باید نمونه خود را (که در مثال ما `ultimate-grosbeak` نام دارد) با استفاده از دستور [`stop`](reference-command-line-interface-stop) متوقف کنید:

```{code-block} text
multipass stop ultimate-grosbeak
```

اکنون می‌توانید با استفاده از تنظیم [`local.<instance-name>.bridged`](reference-settings-local-instance-name-bridged) از مولتی‌پس بخواهید شبکه ترجیحی شما را پل‌زدایی کند:

```{code-block} text
multipass set local.ultimate-grosbeak.bridged=true
```

برای افزودن شبکه‌های بیشتر، پل ترجیحی را به‌روزرسانی کرده و مراحل را تکرار کنید:

```{code-block} text
multipass set local.bridged-network=eth1
multipass set local.ultimate-grosbeak.bridged=true
```

از دستور [`get`](reference-command-line-interface-get) برای بررسی این موضوع استفاده کنید که آیا یک نمونه به شبکه ترجیحی پیکربندی‌شده فعلی متصل (پل) شده است یا خیر:

```{code-block} text
multipass get local.ultimate-grosbeak.bridged
```

پس از اجرای دستورورالعمل بالا، نتیجه باید `true` باشد.

اکنون، نمونه را [`start`](reference-command-line-interface-start) (راه‌اندازی) کنید.

```{code-block} text
multipass start ultimate-grosbeak
```
