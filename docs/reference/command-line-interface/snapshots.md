(reference-command-line-interface-snapshots)=
# snapshots

```{caution}
اسنپ‌شات‌ها روی درایور چارچوب مجازی‌سازی اپل (Apple Virtualization framework) پشتیبانی نمی‌شوند، بنابراین این دستور هیچ اسنپ‌شاتی را روی آن درایور پیدا نمی‌کند. {ref}`driver-feature-disparities` را ببینید.
```

دستور `multipass snapshots` اسنپ‌شات‌های موجود را فهرست می‌کند. در اینجا یک نمونه خروجی آورده شده است:

```{terminal}
:prompt: ">"

multipass snapshots

Instance        Snapshot    Parent      Comment
calm-squirrel   snapshot1   --          --
calm-squirrel   snapshot3   snapshot1   Before restoring snapshot2
```

دستور `multipass snapshots` توضیحات طولانی اسنپ‌شات و همچنین آنهایی را که حاوی نویسه‌های خط جدید (newlines) هستند، کوتاه می‌کند. می‌توانید از [`info`](reference-command-line-interface-info) برای مشاهده کامل آن‌ها استفاده کنید.

همچنین می‌توانید از گزینه `--format` برای دریافت خروجی قابل‌خواندن توسط ماشین (CSV، JSON یا YAML) استفاده کنید. برای مثال، `multipass snapshots --format yaml`:

```{terminal}
:prompt: ">"

multipass snapshots --format yaml

calm-squirrel:
  - snapshot: snapshot1
      - parent: ~
        comment: ~
  - snapshot: snapshot3
      - parent: snapshot1
        comment: Before restoring snapshot2
```

---
خروجی کامل `multipass help snapshots` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass snapshots [options]
List all snapshots which have been created.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --format <format>  Output list in the requested format.
                     Valid formats are: table (default), json, csv and yaml
```

```{seealso}
{ref}`اسنپ‌شات <explanation-snapshot>`, [`snapshot`](reference-command-line-interface-snapshot), [`restore`](reference-command-line-interface-restore), [`info`](reference-command-line-interface-info), [`delete`](reference-command-line-interface-delete)
```
