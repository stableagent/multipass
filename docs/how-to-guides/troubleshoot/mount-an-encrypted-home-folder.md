(how-to-guides-troubleshoot-mount-an-encrypted-home-folder)=
# اتصال یک پوشهٔ خانگی رمزگذاری‌شده

<!-- split from https://discourse.ubuntu.com/t/tutorial/27140 -->
<!-- see also https://github.com/canonical/multipass/issues/3537 -->

> همچنین ببینید: [`mount`](/reference/command-line-interface/mount)، [نمونه](/explanation/instance)

هنگامی که {ref}`primary-instance` را با استفاده از `multipass start` یا `multipass shell` بدون آرگومان‌های اضافی ایجاد می‌کنید، مولتی‌پاس (Multipass) به‌طور خودکار دایرکتوری خانگی شما را درون آن متصل (mount) می‌کند.

در لینوکس، اگر پوشهٔ خانگی محلی شما با استفاده از `fscrypt` رمزگذاری شده باشد، [حبس اسنپ (snap confinement)](https://snapcraft.io/docs/snap-confinement) به دلیل ساختار پوشهٔ خاص آن (`/home/.ecryptfs/<user>/.Private/`) مانع از دسترسی شما به محتویات آن از طریق اتصال مولتی‌پاس می‌شود. این موضوع برای نمونهٔ اصلی (primary instance) که پوشهٔ خانگی در آن به‌طور خودکار متصل می‌شود نیز صدق می‌کند.

یک راه‌حل موقت، اتصال کل پوشهٔ `/home` به درون نمونه با استفاده از دستور زیر است:

```{code-block} text
multipass mount /home primary
```

با انجام این کار، محتویات پوشهٔ خانگی به‌درستی متصل خواهند شد.

<!-- Discourse contributors
<small>**Contributors:** @ricab, @gzanchi </small>
-->
