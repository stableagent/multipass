(how-to-guides-customise-multipass-authenticate-users-with-the-multipass-service)=
# احراز هویت کاربران با سرویس مولتی‌پاس

> همچنین ببینید: [`authenticate`](reference-command-line-interface-authenticate)، [local.passphrase](reference-settings-local-passphrase)، [سرویس](explanation-service)

مولتی‌پاس برای اجازه دادن به تکمیل دستورات، نیازمند این است که کاربران با سرویس احراز هویت شوند. کاربر نصب‌کننده به‌طور خودکار احراز هویت می‌شود.

## تنظیم عبارت عبور (Passphrase)

مدیر سیستم باید یک عبارت عبور برای احراز هویت کاربران با سرویس مولتی‌پاس تنظیم کند. کاربری که عبارت عبور را تنظیم می‌کند باید از قبل احراز هویت شده باشد.

دو راه برای ادامه وجود دارد:

* تنظیم عبارت عبور با ورود تعاملی بدون بازتاب (echoless)، که در آن عبارت عبور از دید پنهان است:

   ```{code-block} text
   multipass set local.passphrase
   ```

   سپس سیستم از شما می‌خواهد که یک عبارت عبور وارد کنید:

   ```{code-block} text
   Please enter passphrase:
   Please re-enter passphrase:
   ```

* تنظیم عبارت عبور در خط فرمان، که در آن عبارت عبور قابل مشاهده است:

   ```{code-block} text
   multipass set local.passphrase=foo
   ```

## احراز هویت کاربر

کاربری که مجاز به اتصال به سرویس مولتی‌پاس نباشد، هنگام اجرای دستورات `multipass` با خطا مواجه خواهد شد. با وقوع این امر، خطایی نمایش داده می‌شود.

برای مثال، اگر سعی کنید دستور `multipass list` را اجرا کنید:

```{code-block} text
list failed: The user is not authenticated with the Multipass service.

Please authenticate before proceeding (e.g. via 'multipass authenticate'). Note that you first need an authenticated user to set and provide you with a trusted passphrase (e.g. via 'multipass set local.passphrase').
```

در این زمان، کاربر باید عبارت عبور تنظیم‌شده قبلی را ارائه دهد. این کار به دو روش قابل انجام است:

* احراز هویت با ورود تعاملی بدون بازتاب، که در آن عبارت عبور از دید پنهان است:

    ```{code-block} text
    multipass authenticate
    ```

    سیستم از شما می‌خواهد که عبارت عبور را وارد کنید:

     ```{code-block} text
    Please enter passphrase:
    ```

* احراز هویت در خط فرمان، که در آن عبارت عبور قابل مشاهده است:

   ```{code-block} text
   multipass authenticate foo
   ```

## عیب‌یابی

در اینجا می‌توانید راه‌حل‌ها و روش‌های جایگزین را برای مشکلات رایجی که ممکن است پیش بیاید، پیدا کنید.

### کاربر نمی‌تواند مجاز شود و عبارت عبور قابل تنظیم نیست

این احتمال وجود دارد که کاربر دیگری که دسترسی ممتازی برای اتصال به سوکت مولتی‌پاس دارد، ابتدا متصل شود و تنظیم `local.passphrase` و همچنین `authorize` (مجاز کردن) کاربر با سرویس را ظاهراً غیرممکن سازد. این اتفاق معمولاً زمانی رخ می‌دهد که مولتی‌پاس به عنوان `root/admin` نصب شده باشد اما کاربر به عنوان کاربر دیگری اجرا شود، یا برعکس.

اگر چنین باشد، هنگام اجرا چیزی شبیه به موارد زیر را خواهید دید:

* `multipass list`

  ```{code-block} text
  list failed: The user is not authenticated with the Multipass service.

  Please authenticate before proceeding (e.g. via 'multipass authenticate'). Note that you first need an authenticated user to set and provide you with a trusted passphrase (e.g. via 'multipass set local.passphrase').
  ```

* `multipass authenticate`

  ```{code-block} text
  Please enter passphrase:
  authenticate failed: No passphrase is set.

  Please ask an authenticated user to set one and provide it to you. They can achieve so with 'multipass set local.passphrase'. Note that only the user who installs Multipass is automatically authenticated.
  ```

* `multipass set local.passphrase`

  ```{code-block} text
  Please enter passphrase:
  Please re-enter passphrase:
  set failed: The user is not authenticated with the Multipass service.

  Please authenticate before proceeding (e.g. via 'multipass authenticate'). Note that you first need an authenticated user to set and provide you with a trusted passphrase (e.g. via 'multipass set local.passphrase').
  ```

حتی ممکن است هنگام استفاده از `sudo` نیز این کار پاسخگو نباشد.

روش جایگزین زیر باید به خروج از این وضعیت کمک کند:

```bash
cat ~/snap/multipass/current/data/multipass-client-certificate/multipass_cert.pem | sudo tee -a /var/snap/multipass/common/data/multipassd/authenticated-certs/multipass_client_certs.pem > /dev/null

snap restart multipass
```

ممکن است در آخرین دستور به `sudo` نیاز داشته باشید: `sudo snap restart multipass`.

در این مرحله، کاربر شما باید با سرویس مولتی‌پاس احراز هویت شده باشد.
