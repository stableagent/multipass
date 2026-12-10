(how-to-guides-customise-multipass-use-a-different-terminal-from-the-system-icon)=
# استفاده از یک ترمینال متفاوت برای آیکون سیستم

> همچنین نگاه کنید به: [نحوه نصب مالتی‌پس](how-to-guides-install-multipass)، [`shell`](reference-command-line-interface-shell).

در صورت تمایل، می‌توانید برنامه ترمینال مورد استفاده توسط آیکون منوی سیستم مالتی‌پس را تغییر دهید.

```{note}
در حال حاضر فقط برای macOS موجود است
```

برای این کار، باید به macOS بگویید که از چه ترمینالی برای نوع فایل `.command` استفاده کند. این سند دو روش برای انجام این کار را ارائه می‌دهد.

## استفاده از `duti`

[`duti`](https://github.com/moretension/duti/) یک برنامه کمکی کوچک است که می‌تواند تنظیمات برگزیده برنامه پیش‌فرض را تغییر دهد. این ابزار همچنین [از طریق `brew` در دسترس است](https://formulae.brew.sh/formula/duti).

شناسه بسته (bundle identifier) ترمینال دلخواه خود را با استفاده از `mdls` پیدا کنید:

```console
mdls /Applications/iTerm.app/ | grep BundleIdentifier
kMDItemCFBundleIdentifier              = "com.googlecode.iterm2"
```

و آن را با استفاده از `duti` به عنوان پیش‌فرض برای فایل‌های اسکریپت قرار دهید:

```console
duti -s com.googlecode.iTerm2 com.apple.terminal.shell-script shell
```

## استفاده از Finder

یک فایل خالی با پسوند `.command` ایجاد کنید و آن را در Finder پیدا کنید. فایل را انتخاب کرده و کلیدهای `⌘I` را فشار دهید. باید یک پنجره اطلاعات مانند این را مشاهده کنید:

```{figure} /images/multipass-file-command-info.png
   :width: 289px
   :alt: اطلاعات file.command
```

<!-- Original image on the Asset Manager
![file.command info|289x366](https://assets.ubuntu.com/v1/1ce425a9-multipass-file-command-info.png)
-->

بخش «Open with:» را باز کنید، برنامه ترمینال دلخواه خود را انتخاب کنید و روی «Change All...» کلیک کنید.
