(explanation-multipass-exec-and-shells)=
# دستور `exec` و پوسته‌های (Shells) در مولتی‌پاس

> همچنین ببینید: [`exec`](/reference/command-line-interface/exec)

## نحوه تجزیه دستورات توسط `exec`

هنگامی که دستور `multipass exec` را از درون یک پوسته (shell) فراخوانی می‌کنید، دستور ابتدا توسط همان پوسته‌ای که در آن هستید تجزیه (parse) می‌شود. نتیجه این تجزیه همان چیزی است که کلاینت مولتی‌پاس در فهرست آرگومان‌های خود (`argv`) مشاهده می‌کند.

برای مثال، وقتی دستور `multipass exec primary -- ls ~` در یک پوسته لینوکس وارد می‌شود، علامت تیلد (`~`) پیش از ارسال دستور به مولتی‌پاس، به دایرکتوری خانگی محلی کاربر فراخواننده تبدیل می‌شود. اما این موضوع در PowerShell ویندوز صادق نیست، زیرا «~» در آنجا معنای مشابهی ندارد.

### نقل‌قول‌گذاری (Quoting)

نقل‌قول‌گذاری نیز به پوسته‌ی فراخواننده بستگی دارد. در بیشتر پوسته‌های لینوکس و مک‌او‌اس، تک‌کوتیشن‌ها رشته‌ای را مشخص می‌کنند که پوسته آن را به‌صورت کلمه به کلمه (Verbatim) به برنامه منتقل می‌کند.

PowerShell ویندوز با تک‌کوتیشن‌ها به این شکل رفتار نمی‌کند. برنامه‌ای که با `'abc def'` در آنجا فراخوانی شود، دو آرگومان دریافت خواهد کرد: `'abc` و `def'`. در عوض می‌توان از دابل‌کوتیشن استفاده کرد: `"abc def"`، اما رشته‌ای که آن‌ها محصور می‌کنند مشمول انساپشن یا گسترش پوسته (shell expansion) می‌شود. برای مثال:

```{code-block} text
set USER=me
multipass exec -n rich-zorilla -- bash -c "echo %USER%"
```

خروجی به این صورت خواهد بود: `me`.

با مولتی‌پاس، این موضوع به ندرت مشکل‌ساز می‌شود، زیرا گسترش‌ها در لینوکس از سینتکس متفاوتی استفاده می‌کنند:

```{code-block} text
multipass exec -n rich-zorilla -- bash -c "echo $USER"
```

خروجی در این حالت برابر است با: `ubuntu`.

## نحوه تجزیه دستورات توسط SSH

مولتی‌پاس دستور پس از `--` را در نمونه (instance) مورد نظر به گونه‌ای اجرا می‌کند که گویی هیچ پوسته‌ی دیگری در میانجی وجود ندارد (این یک ساده‌سازی است، زیرا واقعیت کمی پیچیده‌تر است).

این روش کمی با چیزی که شخص با SSH به دست می‌آورد متفاوت است. دستور زیر را در یک پوسته `bash` در نظر بگیرید:

```{code-block} text
multipass exec mp-builder -- python3 -c 'import sys; print(sys.argv)' foo bar
```

که خروجی آن عبارت است از: `['-c', 'foo', 'bar']`.

هنگام استفاده از SSH، کل دستور باید درون کوتیشن‌ها قرار گیرد:

```{code-block} text
ssh -i /var/root/Library/Application\ Support/multipassd/ssh-keys/id_rsa ubuntu@192.168.66.34 python -c 'import sys; print(sys.argv)' foo bar
```

نمونه خروجی:

```{code-block} text
bash: -c: line 1: syntax error near unexpected token `sys.argv'
bash: -c: line 1: `python -c import sys; print(sys.argv) foo bar'
```

## استفاده از یک پوسته برای تجزیه دستورات

برای غلبه بر مشکل ذکر شده در بالا با `multipass exec`، همچنان می‌توان از یک پوسته دیگر برای تجزیه دستور درون نمونه با استفاده از `multipass exec` بهره برد؛ تنها کافی است که آن را به‌صورت صریح فراخوانی کنید. برای مثال:

```{code-block} text
multipass exec calm-woodcock -- sh -c 'ls -a ~'
```

نمونه خروجی:

```{code-block} text
.  ..  .bash_logout  .bashrc  .cache  .profile  .ssh
```

به همین ترتیب، در خط فرمان ویندوز (Command Prompt):

```{code-block} text
multipass exec calm-woodcock -- sh -c "ls -a ~"
```

به شرطی که نقل‌قول‌گذاری مناسب برای پوسته‌ی فراخواننده را رعایت کنیم، این دستور صرف‌نظر از پلتفرم میزبان به همین شکل عمل می‌کند. بدون `sh -c`، این دستور روی تمام پلتفرم‌ها با خطا مواجه می‌شود (اگرچه ممکن است بسته به اینکه دستور تو در تو داخل کوتیشن قرار داشته باشد یا خیر، به اشکال مختلفی رخ دهد). ترفند پوسته‌ی داخلی تجربه سازگارتری را در سطح پلتفرم‌های مختلف فراهم می‌کند.

## هدایت ورودی/خروجی (Input/output redirection)

دستور `multipass exec` را می‌توان همراه با پایپ‌لاین‌ها (piping) برای هدایت ورودی/خروجی بین دستورات اجرا شده روی میزبان و نمونه استفاده کرد. برای مثال، این دستور محتویات دایرکتوری فعلی روی میزبان را در فایلی به نام `save` درون نمونه‌ی `rich-zorilla` می‌نویسد:

```{code-block} text
ls -la | multipass exec -n rich-zorilla -- bash -c "cat > save"
```

برعکس، این دستور محتویات دایرکتوری خانگی درون `rich-zorilla` را در فایلی روی میزبان ذخیره می‌کند:

```{code-block} text
multipass exec -n rich-zorilla -- bash -c "ls -la" | cat > save
```

## سایر ترفندهای پوسته

سایر قابلیت‌های پوسته را می‌توان برای دستیابی به نتایج مختلف با `multipass exec` ترکیب کرد. در اینجا نمونه‌ای با استفاده از رشته‌های here-strings در بش (bash) آورده شده است:

```{code-block} text
multipass exec -n primary -- bash << EOF
> hostname
> whoami
> EOF
```

نمونه خروجی:

```{code-block} text
primary
ubuntu
```

و نمونه‌ای دیگر با استفاده از جایگزینی دستور (command substitution):

```{code-block} text
ping $(multipass exec rich-zorilla -- hostname -I)
```

نمونه خروجی:

```{code-block} text
PING 10.239.73.39 (10.239.73.39) 56(84) bytes of data.
64 bytes from 10.239.73.39: icmp_seq=1 ttl=64 time=0.371 ms
64 bytes from 10.239.73.39: icmp_seq=2 ttl=64 time=0.304 ms
64 bytes from 10.239.73.39: icmp_seq=3 ttl=64 time=0.439 ms
^C
--- 10.239.73.39 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2054ms
rtt min/avg/max/mdev = 0.304/0.371/0.439/0.055 ms
```
