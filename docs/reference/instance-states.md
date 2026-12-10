(reference-instance-states)=
# وضعیت‌های نمونه

> همچنین ببینید: {ref}`رابط خط فرمان <reference-command-line-interface-index>`، {ref}`منطقه دسترسی‌پذیری <explanation-availability-zone>`

نمونه‌ها در مولتی‌پاس (Multipass) می‌توانند در وضعیت‌های مختلفی قرار داشته باشند:

| وضعیت | توضیحات |
|---|---|
| **Running (در حال اجرا)** | نمونه در حال حاضر در حال اجرا است و آماده استفاده می‌باشد. |
| **Stopped (متوقف‌شده)** | نمونه به‌صورت عمدی متوقف شده است و در حال حاضر منبعی مصرف نمی‌کند. هر زمان که نیاز باشد می‌توان آن را راه‌اندازی کرد. |
| **Deleted (حذف‌شده)** | این نمونه توسط نسخه‌ای قدیمی‌تر از مولتی‌پاس برای حذف علامت‌گذاری شده است. می‌توان آن را با دستور `multipass recover` بازیابی کرد یا با دستور `multipass delete` به‌طور دائم پاک نمود. |
| **Starting (در حال راه‌اندازی)** | نمونه در فرآیند راه‌اندازی و مقداردهی اولیه است. پس از راه‌اندازی کامل، به وضعیت *Running* منتقل خواهد شد. |
| **Restarting (در حال راه‌اندازی مجدد)** | نمونه در حال راه‌اندازی مجدد است. این فرآیند شامل متوقف کردن نمونه و سپس راه‌اندازی مجدد آن می‌شود. |
| **Delayed shutdown (خاموش شدن با تأخیر)** | سیگنال خاموشی به نمونه ارسال شده است و پس از یک تأخیر مشخص متوقف خواهد شد. این امکان را فراهم می‌کند تا فرآیندهای در حال اجرا قبل از خاموشی تکمیل شوند. |
| **Suspending (در حال معلق‌سازی)** | این نمونه در فرآیند معلق شدن است. وضعیت و حافظه نمونه ذخیره خواهد شد تا بتوان آن را از همان جایی که متوقف شده است ادامه داد. |
| **Suspended (معلق‌شده)** | نمونه معلق شده است، به این معنی که وضعیت و حافظه آن ذخیره شده است. برای ادامه فعالیت می‌توان آن را از این وضعیت خارج کرد. |
| **Unavailable (غیرقابل دسترس)** | {ref}`منطقه دسترسی‌پذیری <explanation-availability-zone>` نمونه با استفاده از دستور [`multipass disable-zones`](reference-command-line-interface-disable-zones) غیرفعال شده است، بنابراین نمونه به‌اجبار خاموش شده است. به محض فعال‌سازی مجدد منطقه با دستور [`multipass enable-zones`](reference-command-line-interface-enable-zones)، نمونه به‌طور خودکار دوباره شروع به کار خواهد کرد. |
| **Unknown (نامشخص)** | وضعیت نمونه قابل تشخیص یا بازیابی نیست. این ممکن است به دلیل خطاهای غیرمنتظره یا مشکلاتی در مولتی‌پاس رخ دهد. |

<!--
- `Running`: The instance is currently running and is ready to be used.
- `Stopped`: The instance has been intentionally stopped and is not currently consuming resources. It can be started when needed.
- `Deleted`: The instance was marked for deletion by an earlier version of Multipass. It can be recovered with `multipass recover` or removed permanently with `multipass delete`.
- `Starting`: The instance is in the process of being started up and initialised. It will transition to the `Running` state once fully started.
- `Restarting`: The instance is undergoing a restart. This involves stopping the instance and then starting it again.
- `Delayed Shutdown`: The instance has been sent a shutdown signal and will be stopped after a specified delay. This allows for any ongoing processes to be completed before shutdown.
- `Suspending`: This instance is in the process of being suspended. The instance's state and memory will be saved, allowing it to be resumed from where it left off.
- `Suspended`: The instance has been suspended, meaning its state and memory have been saved. It can be resumed from this state to continue its operation.
- `Unavailable`: The instance's availability zone has been disabled, so the instance has been forcefully switched off. It will start again automatically once its zone is re-enabled.
- `Unknown`: The state of the instance cannot be determined or retrieved. This might occur due to unexpected errors or issues with Multipass.
-->

این وضعیت‌های نمونه، مراحل مختلفی را که یک نمونه می‌تواند هنگام استفاده از مولتی‌پاس در آن قرار داشته باشد، نشان می‌دهند. نمونه‌ها در وضعیت‌های مختلف می‌توانند دستورات متفاوتی را بپذیرند. برای کسب اطلاعات بیشتر در مورد اینکه چه دستوراتی و چه زمانی قابل استفاده هستند، به [رابط خط فرمان](/reference/command-line-interface/index) مراجعه کنید.
