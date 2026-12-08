# مكتبة indo_normalizer للغة APL

مكتبة indo_normalizer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `indo_normalizer`.

## التثبيت

```
عمار مكتبة تحميل indo_normalizer
```

أو من داخل مشروعك:

```apl
استورد indo_normalizer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `indo_normalizer`، فلازم تكون متسطبة:

```
pip install indo-normalizer
```

## الكلمات اللي بتضيفها

**7 عنصراً عربياً** (الدوال: 7، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يندو_نورماليزير_فونكتيونس_توكينيز_نص` | `indo_normalizer.functions.tokenize_text` | دالة |
| `يندو_نورماليزير_فونكتيونس_سلانج_إلى_فورمال` | `indo_normalizer.functions.slang_to_formal` | دالة |
| `يندو_نورماليزير_فونكتيونس_نورماليز_ريبيتيتيونس` | `indo_normalizer.functions.normalize_repetitions` | دالة |
| `يندو_نورماليزير_فونكتيونس_نورماليز_فورسيد_ليت` | `indo_normalizer.functions.normalize_forced_leet` | دالة |
| `يندو_نورماليزير_فونكتيونس_نورماليز_ليت` | `indo_normalizer.functions.normalize_leet` | دالة |
| `يندو_نورماليزير_فونكتيونس_هل_ابريفياتيون` | `indo_normalizer.functions.is_abbreviation` | دالة |
| `يندو_نورماليزير_فونكتيونس_هل_تيبو` | `indo_normalizer.functions.is_typo` | دالة |
