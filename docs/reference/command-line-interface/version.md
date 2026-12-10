(reference-command-line-interface-version)=
# نسخه (version)

دستور `multipass version` بدون هیچ آرگومانی، نسخه‌های کلاینت و دیمن Multipass را نمایش می‌دهد؛ برای مثال:

```{code-block} text
multipass  1.0.0
multipassd 1.0.0
```

اگر به‌روزرسانی جدیدی برای Multipass موجود باشد، علاوه بر خروجی استاندارد، چاپ خواهد شد؛ برای مثال:

```{code-block} text
multipass  1.0.0
multipassd 1.0.0

########################################################################################
Multipass 1.0.1 release
Bugfix release to address a crash

Go here for more information: https://github.com/canonical/multipass/releases/tag/v1.0.1
########################################################################################
```

همانند [`list`](/reference/command-line-interface/list)، دستور `version` از گزینه `--format` برای دریافت خروجی قابل‌خواندن توسط ماشین (`json`، `csv` یا `yaml`) پشتیبانی می‌کند.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های لاگ به عنوان متن ساده در جریان خطای استاندارد (stderr) چاپ می‌شوند و شکست‌ها با یک وضعیت خروج غیرصفر اعلام می‌گردند.
```

---

خروجی کامل دستور `multipass help version` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass version [options]
Display version information about the multipass command
and daemon.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --format <format>  Output version information in the requested format.
                     Valid formats are: table (default), json, csv and yaml. The
                     json, csv and yaml formats cover regular output only.
                     Errors and log messages are printed to the standard error
                     stream as plain text, with failures signaled by a non-zero
                     exit status.
```
