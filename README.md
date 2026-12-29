Last updated: 2026-12-04

# مكتبة typeid_python للغة APL

مكتبة typeid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typeid`.

## التثبيت

```
عمار مكتبة تحميل typeid_python
```

أو من داخل مشروعك:

```apl
استورد typeid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typeid`، فلازم تكون متسطبة:

```
pip install typeid-python
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 38، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيبيد_كوديكس_أساس_32_ديكود` | `typeid.codecs.base32.decode` | دالة |
| `تيبيد_كوديكس_أساس_32_ينكود` | `typeid.codecs.base32.encode` | دالة |
| `تيبيد_كور_بارسينج_جلب_بريفيكس_اند_سوفيكس` | `typeid.core.parsing.get_prefix_and_suffix` | دالة |
| `تيبيد_كور_تيبيد_فروم_نص` | `typeid.core.typeid.from_string` | دالة |
| `تيبيد_كور_تيبيد_فروم_ويد` | `typeid.core.typeid.from_uuid` | دالة |
| `تيبيد_كور_تيبيد_نوع_ID` | `typeid.core.typeid.TypeID` | دالة |
| `تيبيد_كور_تيبيد_نوع_ID_فروم_نص` | `typeid.core.typeid.TypeID.from_string` | دالة |
| `تيبيد_كور_تيبيد_نوع_ID_فروم_ويد` | `typeid.core.typeid.TypeID.from_uuid` | دالة |
| `تيبيد_كور_فاكتوري_تيبيد_فاكتوري` | `typeid.core.factory.typeid_factory` | دالة |
| `تيبيد_كور_فاكتوري_نوع_ID_فاكتوري` | `typeid.core.factory.TypeIDFactory` | دالة |
| `تيبيد_كور_فاليداتيون_فاليدات_بريفيكس` | `typeid.core.validation.validate_prefix` | دالة |
| `تيبيد_كور_فاليداتيون_فاليدات_سوفيكس_اند_ديكود` | `typeid.core.validation.validate_suffix_and_decode` | دالة |
| `تيبيد_كور_يرورس_بريفيكس_فاليداتيون_استثناء` | `typeid.core.errors.PrefixValidationException` | دالة |
| `تيبيد_كور_يرورس_سوفيكس_فاليداتيون_استثناء` | `typeid.core.errors.SuffixValidationException` | دالة |
| `تيبيد_كور_يرورس_نوع_ID_استثناء` | `typeid.core.errors.TypeIDException` | دالة |
| `تيبيد_كور_يرورس_ينفاليد_نوع_ID_نص_استثناء` | `typeid.core.errors.InvalidTypeIDStringException` | دالة |
| `تيبيد_يكسبلين_ديسكوفيري_تكرار_افتراضي_كانديدات_باثس` | `typeid.explain.discovery.iter_default_candidate_paths` | دالة |
| `تيبيد_يكسبلين_ديسكوفيري_ديسكوفير_ستشيما_مسار` | `typeid.explain.discovery.discover_schema_path` | دالة |
| `تيبيد_يكسبلين_ديسكوفيري_ديسكوفيري_نتيجة` | `typeid.explain.discovery.DiscoveryResult` | دالة |
| `تيبيد_يكسبلين_ريجيستري_حمّل_ريجيستري` | `typeid.explain.registry.load_registry` | دالة |
| `تيبيد_يكسبلين_ريجيستري_ريجيستري_حمّل_خطأ` | `typeid.explain.registry.RegistryLoadError` | دالة |
| `تيبيد_يكسبلين_ريجيستري_ريجيستري_حمّل_نتيجة` | `typeid.explain.registry.RegistryLoadResult` | دالة |
| `تيبيد_يكسبلين_ريجيستري_ستشيما_ريجيستري` | `typeid.explain.registry.SchemaRegistry` | دالة |
| `تيبيد_يكسبلين_ريجيستري_ستشيما_ريجيستري_جلب` | `typeid.explain.registry.SchemaRegistry.get` | دالة |
| `تيبيد_يكسبلين_ريجيستري_ماك_لوكوب` | `typeid.explain.registry.make_lookup` | دالة |
| `تيبيد_يكسبلين_فورماتيرس_ريندير_تيمبلات` | `typeid.explain.formatters.render_template` | دالة |
| `تيبيد_يكسبلين_فورماتيرس_ساف_فورمات_قاموس` | `typeid.explain.formatters.SafeFormatDict` | دالة |
| `تيبيد_يكسبلين_فورماتيرس_فورمات_يكسبلاناتيون_بريتي` | `typeid.explain.formatters.format_explanation_pretty` | دالة |
| `تيبيد_يكسبلين_فورماتيرس_فورمات_يكسبلاناتيون_جسون` | `typeid.explain.formatters.format_explanation_json` | دالة |
| `تيبيد_يكسبلين_موديل_بارس_خطأ` | `typeid.explain.model.ParseError` | دالة |
| `تيبيد_يكسبلين_موديل_بارسيد_نوع_ID` | `typeid.explain.model.ParsedTypeID` | دالة |
| `تيبيد_يكسبلين_موديل_بروفينانك` | `typeid.explain.model.Provenance` | دالة |
| `تيبيد_يكسبلين_موديل_نوع_ستشيما` | `typeid.explain.model.TypeSchema` | دالة |
| `تيبيد_يكسبلين_موديل_يكسبلاناتيون` | `typeid.explain.model.Explanation` | دالة |
| `تيبيد_يكسبلين_موديل_يكسبلاناتيون_إلى_قاموس` | `typeid.explain.model.Explanation.to_dict` | دالة |
| `تيبيد_يكسبلين_يكسبلين` | `typeid.explain.explain` | دالة |
| `تيبيد_يكسبلين_ينجين_يكسبلين` | `typeid.explain.engine.explain` | دالة |
| `تيبيد_ينتيجراتيونس_بيدانتيك_ف_2_نوع_ID_فيلد` | `typeid.integrations.pydantic.v2.TypeIDField` | دالة |
| `تيبيد_كور_فاليداتيون_الفابيت` | `typeid.core.validation.ALPHABET` | ثابت |
| `تيبيد_كور_فاليداتيون_سوفيكس_LEN` | `typeid.core.validation.SUFFIX_LEN` | ثابت |
| `تيبيد_كور_كونستانتس_الفابيت` | `typeid.core.constants.ALPHABET` | ثابت |
| `تيبيد_كور_كونستانتس_بريفيكس_MAX_LEN` | `typeid.core.constants.PREFIX_MAX_LEN` | ثابت |
| `تيبيد_كور_كونستانتس_سوفيكس_LEN` | `typeid.core.constants.SUFFIX_LEN` | ثابت |
| `تيبيد_كونستانتس_الفابيت` | `typeid.constants.ALPHABET` | ثابت |
| `تيبيد_كونستانتس_بريفيكس_MAX_LEN` | `typeid.constants.PREFIX_MAX_LEN` | ثابت |
| `تيبيد_كونستانتس_سوفيكس_LEN` | `typeid.constants.SUFFIX_LEN` | ثابت |
| `تيبيد_يكسبلين_موديل_بروفينانك_ديريفيد_FROM_ID` | `typeid.explain.model.Provenance.DERIVED_FROM_ID` | ثابت |
| `تيبيد_يكسبلين_موديل_بروفينانك_ستشيما` | `typeid.explain.model.Provenance.SCHEMA` | ثابت |
| `تيبيد_يكسبلين_موديل_بروفينانك_ونكنون` | `typeid.explain.model.Provenance.UNKNOWN` | ثابت |
| `تيبيد_يكسبلين_موديل_بروفينانك_يكستيرنال` | `typeid.explain.model.Provenance.EXTERNAL` | ثابت |
