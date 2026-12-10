(reference-command-line-interface-unmount)=
# unmount

> همچنین ببینید: [`mount`](/reference/command-line-interface/mount)، [Mount](/explanation/mount)، [نحوه اشتراک‌گذاری داده با یک نمونه](/how-to-guides/manage-instances/share-data-with-an-instance).

دستور `unmount` بدون هیچ گزینه‌ای، تمام نگاشت‌های تعریف‌شده قبلی از پوشه‌های محلی هاست به یک نمونه را لغو اتصال (unmount) می‌کند.

همچنین می‌توانید با مشخص کردن مسیر مورد نظر، فقط یک اتصال خاص را لغو کنید.

---

خروجی کامل دستور `multipass help unmount` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass unmount [options] <mount> [<mount> ...]
Unmount a directory from an instance.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.

Arguments:
  mount          Mount points, in <name>[:<path>] format, where <name> are
                 instance names, and optional <path> are mount points. If
                 omitted, all mounts will be removed from the named instances.
```
