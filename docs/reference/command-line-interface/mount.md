(reference-command-line-interface-mount)=
# mount

> همچنین ببینید: [چگونگی اشتراک‌گذاری داده‌ها با یک ابزارک](/how-to-guides/manage-instances/share-data-with-an-instance)، [مانت (Mount)](/explanation/mount)، [`unmount`](/reference/command-line-interface/unmount)

دستور `multipass mount` یک پوشه محلی را از میزبان (host) به یک ابزارک (instance) نگاشت می‌کند، با این امکان که نوع مانت (کلاسیک یا بومی) مشخص شود و [نگاشت‌های شناسه](/explanation/id-mapping) (ID mappings) گروه یا کاربر تعریف گردند.

برای نمونه، در ادامه سینتکس نگاشت یک پوشه محلی به ماشین مجازی با استفاده از مانت کلاسیک آورده شده است:

```{code-block} text
multipass mount --type=classic /host/path <instance name>:/instance/path
```

برای لغو این نگاشت از دستور `multipass unmount` استفاده کنید.

برای آگاهی بیشتر درباره تفاوت میان مانت‌های «کلاسیک» و «بومی»، [مانت (Mount)](/explanation/mount) را ببینید.

برای نمونه‌هایی از چگونگی استفاده از دستور `multipass mount` جهت اشتراک‌گذاری داده‌ها میان میزبان و ابزارک، [چگونگی اشتراک‌گذاری داده‌ها با یک ابزارک](/how-to-guides/manage-instances/share-data-with-an-instance) را ببینید.

---

خروجی کامل دستور `multipass help mount` گزینه‌های موجود را شرح می‌دهد:

```{code-block} text
Usage: multipass mount [options] <source> <target> [<target> ...]
Mount a local directory inside the instance. If the instance is
not currently running, the directory will be mounted
automatically on next boot.

Options:
  -h, --help                       Displays help on commandline options
  -v, --verbose                    Increase logging verbosity. Repeat the 'v'
                                   in the short option for more detail. Maximum
                                   verbosity is obtained with 4 (or more) v's,
                                   i.e. -vvvv.
  -g, --gid-map <host>:<instance>  A mapping of group IDs for use in the mount.
                                   File and folder ownership will be mapped from
                                   <host> to <instance> inside the instance. Can
                                   be used multiple times. Mappings can only be
                                   specified as a one-to-one relationship.
  -u, --uid-map <host>:<instance>  A mapping of user IDs for use in the mount.
                                   File and folder ownership will be mapped from
                                   <host> to <instance> inside the instance. Can
                                   be used multiple times. Mappings can only be
                                   specified as a one-to-one relationship.
  -t, --type <type>                Specify the type of mount to use.
                                   Classic mounts use technology built into
                                   Multipass.
                                   Native mounts use hypervisor and/or platform
                                   specific mounts.
                                   Valid types are: 'classic' (default) and
                                   'native'

Arguments:
  source                           Path of the local directory to mount
  target                           Target mount points, in <name>[:<path>]
                                   format, where <name> is an instance name,
                                   and optional <path> is the mount point.
                                   If omitted, the mount point will be under
                                   /home/ubuntu/<source-dir>, where <source-dir>
                                   is the name of the <source> directory.
```

<!-- Discourse contributors
<small>**Contributors:** @georgeliaojia, @sharder996, @davidekete, @gzanchi </small>
-->
