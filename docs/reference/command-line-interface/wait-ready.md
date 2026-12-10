(reference-command-line-interface-wait-ready)=
# wait-ready

> همچنین ببینید: [`start`](reference-command-line-interface-start)، [`launch`](reference-command-line-interface-launch)

دستور `multipass wait-ready` اجرای برنامه را متوقف می‌کند تا زمانی که دیمن (daemon) مولتی‌پاس کاملاً مقداردهی اولیه شده و آماده‌ی پذیرش درخواست‌ها شود. این دستور به‌ویژه در عملیات دسته‌ای و محیط‌های خودکار مانند خطوط لوله CI/CD بسیار مفید است؛ جایی که اگر دیمن هنوز راه‌اندازی‌اش تمام نشده باشد، دستورات بعدی مولتی‌پاس ممکن است با خطا مواجه شوند.

با انتظار برای رسیدن دیمن به حالت آماده، اسکریپت‌ها و سرویس‌ها می‌توانند با خیال راحت عملیاتی مانند راه‌اندازی یا فهرست کردن نمونه‌ها (instances) را بدون برخورد با خطاهای موقتی «دیمن آماده نیست» انجام دهند.

از گزینه‌ی `--timeout` برای محدود کردن مدت زمانی که دستور برای آمادگی منتظر می‌ماند، قبل از خروج با کد وضعیت غیرصفر استفاده کنید.
برای مثال، برای انتظار تا ۳۰ ثانیه جهت آماده شدن دیمن:

```bash
multipass wait-ready --timeout 30
```

---

خروجی کامل دستور `multipass help wait-ready` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text

Usage: multipass wait-ready [options]
Wait for the Multipass daemon to be ready. This command will block until the
daemon has initialized, fetched up-to-date image information, and is ready to
accept requests. Its main use is to prevent failures caused by incomplete
initialization in batch operations. An optional timeout aborts the command if
reached.

Options:
  -h, --help           Displays help on commandline options
  -v, --verbose        Increase logging verbosity. Repeat the 'v' in the short
                       option for more detail. Maximum verbosity is obtained
                       with 4 (or more) v's, i.e. -vvvv.
  --timeout <timeout>  Maximum time, in seconds, to wait for the command to
                       complete. Note that some background operations may
                       continue beyond that. By default, instance startup and
                       initialization is limited to 5 minutes each.
```

## **مثال استفاده:**

```bash
multipass wait-ready && multipass launch
```

این دستور تضمین می‌کند که دیمن پیش از راه‌اندازی یک نمونه، آماده است.

## **نکات:**

- دستور `wait-ready` آماده بودن دیمن را از طریق یک پایانه (endpoint) gRPC بررسی می‌کند.
- اگر دیمن در حال اجرا نباشد، `wait-ready` تلاش برای اتصال را ادامه می‌دهد تا زمانی که دیمن در دسترس قرار گیرد یا زمان‌سنج (timeout) به پایان برسد.
- هنگامی که دیمن آماده باشد، دستور با وضعیت `0` خارج می‌شود و در غیر این صورت با وضعیت غیرصفر خارج خواهد شد.
