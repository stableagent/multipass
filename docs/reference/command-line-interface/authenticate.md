(reference-command-line-interface-authenticate)=
# authenticate

> همچنین ببینید: [احراز هویت](/explanation/authentication)، [نحوه احراز هویت کاربران با سرویس ماتی‌پاس](how-to-guides-customise-multipass-authenticate-users-with-the-multipass-service)، [`local.passhprase`](/reference/settings/local-passphrase)

دستور `authenticate` برای احراز هویت یک کاربر در سرویس ماتی‌پاس استفاده می‌شود. پس از احراز هویت، کاربر می‌تواند دستوراتی مانند `list`، `launch` و غیره را اجرا کند.

برای کاهش میزان تایپ دستور `authenticate`، می‌توانید از `multipass auth` به عنوان یک نام مستعار (alias) استفاده کنید:

```{code-block} text
multipass auth foo
```

اگر هیچ عبارت عبوری (passphrase) در خط فرمان `multipass authenticate` مشخص نشده باشد، از شما خواسته می‌شود که آن را وارد کنید.

---

خروجی کامل دستور `multipass help authenticate` گزینه‌های موجود را توضیح می‌دهد:

```{code-block} text
Usage: multipass authenticate [options] [<passphrase>]
Authenticate with the Multipass service.
A system administrator should provide you with a passphrase
to allow use of the Multipass service.

Options:
  -h, --help     Displays help on commandline options
  -v, --verbose  Increase logging verbosity. Repeat the 'v' in the short option
                 for more detail. Maximum verbosity is obtained with 4 (or more)
                 v's, i.e. -vvvv.

Arguments:
  passphrase     Passphrase to register with the Multipass service. If omitted,
                 a prompt will be displayed for entering the passphrase.
```
