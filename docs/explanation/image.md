(explanation-image)=
# تصویر

> همچنین ببینید: [`images`](/reference/command-line-interface/images)، [`launch`](/reference/command-line-interface/launch)

مولی‌پاس از **تصاویر** (کوتاه‌شده‌ی [تصاویر دیسک](https://en.wikipedia.org/wiki/Disk_image) یا [تصاویر سیستم](https://en.wikipedia.org/wiki/System_image)) که برای استفاده در ابر بهینه‌سازی شده‌اند، برای راه‌اندازی ماشین‌های مجازی استفاده می‌کند.

می‌توانید از دستور `multipass images` برای مشاهده‌ی فهرست تصاویر موجود استفاده کنید. این تصاویر از منابع مختلفی دریافت می‌شوند، از جمله:
* تصاویر ابری اوبونتو: https://cloud-images.ubuntu.com/
* تصاویر سی‌دی اوبونتو: https://cdimages.ubuntu.com/

و موارد دیگر.

همچنین می‌توانید تصاویر را از یک فایل یا نشانی وب (URL) راه‌اندازی کنید، به شرطی که ابزارهای مورد نیاز برای استقرار ابری را فراهم کنند. الزامات کلیدی عبارتند از:
* cloud-init
* SSH

برای اطلاعات بیشتر درباره‌ی الزامات سیستم برای یک تصویر خاص، به مستندات رسمی مراجعه کنید (برای مثال: [الزامات سیستم اوبونتو کور](https://ubuntu.com/core/docs/system-requirements)).
