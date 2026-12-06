# مكتبة pykalman للغة APL

مكتبة build_tools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `build_tools`.

## التثبيت

```
عمار مكتبة تحميل pykalman
```

أو من داخل مشروعك:

```apl
استورد build_tools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `build_tools`، فلازم تكون متسطبة:

```
pip install pykalman
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 8، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بويلد_تولس_تشانجيلوج_اسيجن_برس` | `build_tools.changelog.assign_prs` | دالة |
| `بويلد_تولس_تشانجيلوج_جيثوب_كومبار_تاجس` | `build_tools.changelog.github_compare_tags` | دالة |
| `بويلد_تولس_تشانجيلوج_ريندير_تشانجيلوج` | `build_tools.changelog.render_changelog` | دالة |
| `بويلد_تولس_تشانجيلوج_ريندير_رو` | `build_tools.changelog.render_row` | دالة |
| `بويلد_تولس_تشانجيلوج_ريندير_كونتريبوتورس` | `build_tools.changelog.render_contributors` | دالة |
| `بويلد_تولس_تشانجيلوج_فيتش_بول_ريكويستس_سينك_آخر_ريليس` | `build_tools.changelog.fetch_pull_requests_since_last_release` | دالة |
| `بويلد_تولس_تشانجيلوج_فيتش_لاتيست_ريليس` | `build_tools.changelog.fetch_latest_release` | دالة |
| `بويلد_تولس_تشانجيلوج_فيتش_ميرجيد_بول_ريكويستس` | `build_tools.changelog.fetch_merged_pull_requests` | دالة |
| `بويلد_تولس_تشانجيلوج_OWNER` | `build_tools.changelog.OWNER` | ثابت |
| `بويلد_تولس_تشانجيلوج_REPO` | `build_tools.changelog.REPO` | ثابت |
| `بويلد_تولس_تشانجيلوج_جيثوب_REPOS` | `build_tools.changelog.GITHUB_REPOS` | ثابت |
