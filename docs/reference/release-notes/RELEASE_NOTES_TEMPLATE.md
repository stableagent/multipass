---
orphan: true
---

({{VERSION_ANCHOR}})=
# {{VERSION}}

{{BRIEF_DESCRIPTION}}

{{#BREAKING_CHANGES}}
## تغییرات ناسازگار (Breaking Changes)

{{#breaking_changes.items}}
- [{{category}}] {{subject}}
{{/breaking_changes.items}}

{{/BREAKING_CHANGES}}
## قابلیت‌ها

{{#features.by_category}}
{{#items}}
- [{{category}}] {{subject}}
{{/items}}

{{/features.by_category}}

## رفع باگ‌ها

{{#fixes.by_category}}
{{#items}}
- [{{category}}] {{subject}} ([#{{pr_number}}](https://github.com/canonical/multipass/pull/{{pr_number}}))
{{/items}}

{{/fixes.by_category}}

{{#DEPRECATIONS}}
## منسوخ‌سازی‌ها

{{#deprecations}}
- {{.}}
{{/deprecations}}

{{/DEPRECATIONS}}
{{#DOCS}}
## مستندات

{{#docs.items}}
- {{subject}} ([#{{pr_number}}](https://github.com/canonical/multipass/pull/{{pr_number}}))
{{/docs.items}}

{{/DOCS}}
## مشارکت‌کنندگان جدید

تشکر ویژه از مشارکت‌کنندگان جدیدمان:

{{#new_authors.items}}
- [@{{login}}](https://github.com/{{login}})، با اولین مشارکت در پول ریکوئست ([#{{first_pr}}](https://github.com/canonical/multipass/pull/{{first_pr}}))
{{/new_authors.items}}

## تغییرات

همچنین می‌توانید تفاوت کامل (Diff) را در [`{{PREVIOUS_TAG}}...{{TARGET_TAG}}`](https://github.com/canonical/multipass/compare/{{PREVIOUS_TAG}}...{{TARGET_TAG}}) مشاهده کنید.

## بازخورد

لطفاً برای مشکلات و درخواست قابلیت‌ها، در [گیت‌هاب مولی‌پاس](https://github.com/canonical/multipass/issues/new/choose) یک مسئله (Issue) ثبت کنید، یا برای گفتگو به [انجمن دیسکورس مولی‌پاس](https://discourse.ubuntu.com/c/project/multipass) بپیوندید. همچنین می‌توانید ما را در [اتاق مولی‌پاس در ماتریکس](https://matrix.to/#/#multipass:ubuntu.com) پیدا کنید.
