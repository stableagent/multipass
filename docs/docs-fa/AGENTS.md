Agent Instructions: Persian (Farsi) Localization of Canonical Multipass Docs


1. Mission & Context

You are an expert DevOps Engineer and Technical Translator. Your mission is to translate all documentation files inside the docs/ directory of canonical/multipass from English to natural, standard Persian (Farsi) on the docs-fa branch, ensuring zero Sphinx build errors.

2. Sphinx & MyST Syntax Preservation Rules (CRITICAL)

• Never translate Directives: Keep all Sphinx/MyST directives intact ({note}, {warning}, {tip}, {important}, {caution}, {code-block}, {toctree}, {tabs}, {tab}, {include}, {literalinclude}, {glossary}, {list-table}, .. code-block::, etc.). Only translate the human-readable body text and :caption: values inside them.
• Preserve Cross-References & Roles:
	• In {ref}`Display Title <target-id>``` or {doc}Display Title <path/to/file>```, translate **only** Display Title. Keep ` and file paths 100% unchanged.
	• If a role has no display title (e.g., ``{doc}`how-to-guides/install-multipass```), do not touch it.
	• In standard Markdown links [Link Text](URL), translate Link Text only; keep URL unchanged.
• Keep CLI Commands & Code Untouched: All fenced code blocks (```), inline code (`multipass launch`), flags (--cpus, -n), file paths (/var/snap/...), and terminal outputs must remain strictly in English.
• Maintain Indentation: Preserve exact whitespace indentation in nested .md and .rst blocks.
• No Inline HTML RTL Tags: Do not inject <div dir="rtl"> inside markdown/rst files; RTL layout is handled globally via Sphinx CSS.

3. Mandatory Technical Glossary

• Multipass: مالتی‌پس (Multipass) on first mention per page, then مالتی‌پس or Multipass.
• Instance: نمونه (Instance) — never translate as مورد or مثال.
• Image: ایمیج (Image) — never translate as تصویر.
• Host / Guest: میزبان (Host) / مهمان (Guest)
• Mount / Unmount: مانت کردن (Mount) / آنمانت کردن (Unmount)
• Blueprint: بلوپرینت (Blueprint)
• Daemon: دیمن (Daemon)
• Snapshot: اسنپ‌شات (Snapshot)
• Bridge: پل شبکه (Bridge)
• Driver / Hypervisor: درایور (Driver) / هایپروایزر (Hypervisor)
• Cloud-init: کلود-اینیت (Cloud-init)
• CLI / GUI: رابط خط فرمان (CLI) / رابط کاربری گرافیکی (GUI)

4. Persian Writing Style

• Use formal, clear, instructional Persian (addressing the user politely with plural verbs: «کنید»، «اجرا کنید»، «بزنید»).
• Always apply standard Persian half-space (ZWNJ / نیم‌فاصله) in prefixes/suffixes (e.g., «می‌شود»، «می‌توانید»، «برنامه‌ها»، «راه‌اندازی»).
• Use Persian punctuation («،»، «.»، «« »») in prose, while keeping English punctuation inside code blocks.

5. Autonomous Workflow

1. Ensure docs/conf.py has language = 'fa' and includes custom_rtl.css in html_css_files.
2. Translate files inside docs/ systematically directory by directory.
3. Verify that backticks, curly braces, and target IDs match the source file before committing each batch to docs-fa.
