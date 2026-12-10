(how-to-guides-manage-instances-remove-an-instance)=
# حذف یک نمونه (Instance)

> همچنین ببینید: [نمونه (Instance)](explanation-instance)

این راهنما نحوه حذف دائم یک نمونه (Instance) را نشان می‌دهد.

## پاک کردن یک نمونه (Instance)

> همچنین ببینید: [`delete`](reference-command-line-interface-delete)

برای پاک کردن یک نمونه (Instance)، دستور زیر را اجرا کنید:

```{code-block} text
multipass delete keen-yak
```

مالتی‌پس (Multipass) از شما می‌خواهد که تأیید کنید. برای ادامه پاسخ `y` را وارد کنید؛ پاسخ پیش‌فرض خیر است، بنابراین فشردن کلید Enter عملیات را لغو می‌کند:

```{code-block} text
Instance 'keen-yak' will be deleted permanently. Would you like to proceed? [y/N]: y
keen-yak is deleted.
```

```{caution}
نمونه‌های (Instances) پاک‌شده قابل بازیابی نیستند.
```

می‌توانید با استفاده از گزینه `--all` تمام نمونه‌ها (Instances) را به‌طور یکجا پاک کنید:

```{code-block} text
multipass delete --all
```

برای رد شدن از مرحله تأیید، مثلاً در یک اسکریپت، گزینه `--force` را اضافه کنید:

```{code-block} text
multipass delete --force keen-yak
```

## حذف نمونه‌های (Instances) پاک‌شده توسط نسخه‌های قبلی

> همچنین ببینید: [`recover`](reference-command-line-interface-recover)، [`delete`](reference-command-line-interface-delete)

نسخه‌های قبلی مالتی‌پس (Multipass) نمونه‌ها (Instances) را فقط به عنوان `Deleted` علامت‌گذاری می‌کردند تا بعداً بتوان آن‌ها را بازیابی کرد. اگر هنوز نمونه‌هایی (Instances) در آن وضعیت دارید، می‌توانید آن‌ها را با `multipass recover` بازیابی کنید، یا با `multipass delete` برای همیشه حذفشان کنید:

```{code-block} text
multipass delete keen-yak
```
