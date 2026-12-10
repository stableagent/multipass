(reference-command-line-interface-networks)=
# شبکه‌ها (networks)

دستور `multipass networks` رابط‌های شبکه‌ای را که مولتی‌پاس (Multipass) می‌تواند نمونه‌ها را به آن‌ها متصل کند، فهرست می‌کند. نتیجه هم به پلتفرم و هم به درایور در حال استفاده بستگی دارد.

برای مثال، در سیستم‌عامل ویندوز با Hyper-V، دستور `multipass networks` خروجی زیر را برمی‌گرداند:

```{terminal}
:prompt: ">"

multipass networks

Name            Type    Description
Default Switch  switch  Virtual Switch with internal networking
ExternalSwitch  switch  Virtual Switch with external networking via "Red Hat VirtIO Ethernet Adapter"
InternalSwitch  switch  Virtual Switch with internal networking
PrivSwitch      switch  Private virtual switch
```

مشابه دستور [`list`](reference-command-line-interface-list)، دستور `networks` نیز از گزینه `--format` پشتیبانی می‌کند.

```{note}
فرمت‌های `json`، `csv` و `yaml` فقط خروجی معمولی را پوشش می‌دهند. خطاها و پیام‌های لاگ به صورت متن ساده در جریان خطای استاندارد (standard error) چاپ می‌شوند و شکست‌ها با یک وضعیت خروجی غیرصفر اعلام می‌گردند.
```

برای دستورالعمل‌های نحوه استفاده از آن‌ها، به [`launch`](reference-command-line-interface-launch) و {ref}`create-an-instance-with-multiple-network-interfaces` مراجعه کنید.

---

دستور `multipass help networks` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass networks [options]
List host network devices (physical interfaces, virtual switches, bridges)
available to integrate with using the `--network` switch to the `launch`
command.

Options:
  -h, --help         Displays help on commandline options
  -v, --verbose      Increase logging verbosity. Repeat the 'v' in the short
                     option for more detail. Maximum verbosity is obtained with
                     4 (or more) v's, i.e. -vvvv.
  --format <format>  Output list in the requested format.
                     Valid formats are: table (default), json, csv and yaml. The
                     json, csv and yaml formats cover regular output only.
                     Errors and log messages are printed to the standard error
                     stream as plain text, with failures signaled by a non-zero
                     exit status.
```

```{seealso}
{ref}`نحوه راه‌اندازی درایور <how-to-guides-customise-multipass-set-up-the-driver>`، {ref}`درایور (بک‌اند) <explanation-driver>`
```
