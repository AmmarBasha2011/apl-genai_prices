Last updated: 2026-12-04

# مكتبة genai_prices للغة APL

مكتبة genai_prices للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `genai_prices`.

## التثبيت

```
عمار مكتبة تحميل genai_prices
```

أو من داخل مشروعك:

```apl
استورد genai_prices
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `genai_prices`، فلازم تكون متسطبة:

```
pip install genai-prices
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 80، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيني_بريسيس_أنواع_اري_طابق` | `genai_prices.types.ArrayMatch` | دالة |
| `جيني_بريسيس_أنواع_اري_طابق_يكستراكت` | `genai_prices.types.ArrayMatch.extract` | دالة |
| `جيني_بريسيس_أنواع_بدء_تاريخ_كونسترينت` | `genai_prices.types.StartDateConstraint` | دالة |
| `جيني_بريسيس_أنواع_بدء_تاريخ_كونسترينت_اكتيف` | `genai_prices.types.StartDateConstraint.active` | دالة |
| `جيني_بريسيس_أنواع_بروفيدير` | `genai_prices.types.Provider` | دالة |
| `جيني_بريسيس_أنواع_بروفيدير_جد_موديل` | `genai_prices.types.Provider.find_model` | دالة |
| `جيني_بريسيس_أنواع_بروفيدير_سوماري` | `genai_prices.types.Provider.summary` | دالة |
| `جيني_بريسيس_أنواع_بروفيدير_يكستراكت_وساج` | `genai_prices.types.Provider.extract_usage` | دالة |
| `جيني_بريسيس_أنواع_بريك_فاريانت` | `genai_prices.types.PriceVariant` | دالة |
| `جيني_بريسيس_أنواع_بريك_كالكولاتيون` | `genai_prices.types.PriceCalculation` | دالة |
| `جيني_بريسيس_أنواع_تير` | `genai_prices.types.Tier` | دالة |
| `جيني_بريسيس_أنواع_تيريد_بريسيس` | `genai_prices.types.TieredPrices` | دالة |
| `جيني_بريسيس_أنواع_كالك_بريك` | `genai_prices.types.CalcPrice` | دالة |
| `جيني_بريسيس_أنواع_كالك_ونيت_بريك` | `genai_prices.types.calc_unit_price` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_اند` | `genai_prices.types.ClauseAnd` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_اند_هل_طابق` | `genai_prices.types.ClauseAnd.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ديسكريميناتور` | `genai_prices.types.clause_discriminator` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ريجيكس` | `genai_prices.types.ClauseRegex` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ريجيكس_هل_طابق` | `genai_prices.types.ClauseRegex.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ستارتس_ويث` | `genai_prices.types.ClauseStartsWith` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ستارتس_ويث_هل_طابق` | `genai_prices.types.ClauseStartsWith.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_نهاية_ويث` | `genai_prices.types.ClauseEndsWith` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_نهاية_ويث_هل_طابق` | `genai_prices.types.ClauseEndsWith.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ور` | `genai_prices.types.ClauseOr` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_ور_هل_طابق` | `genai_prices.types.ClauseOr.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_يحتوي` | `genai_prices.types.ClauseContains` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_يحتوي_هل_طابق` | `genai_prices.types.ClauseContains.is_match` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_يكوالس` | `genai_prices.types.ClauseEquals` | دالة |
| `جيني_بريسيس_أنواع_كلاوس_يكوالس_هل_طابق` | `genai_prices.types.ClauseEquals.is_match` | دالة |
| `جيني_بريسيس_أنواع_كونديتيونال_بريك` | `genai_prices.types.ConditionalPrice` | دالة |
| `جيني_بريسيس_أنواع_موديل_بريك` | `genai_prices.types.ModelPrice` | دالة |
| `جيني_بريسيس_أنواع_موديل_بريك_كالك_بريك` | `genai_prices.types.ModelPrice.calc_price` | دالة |
| `جيني_بريسيس_أنواع_موديل_معلومات` | `genai_prices.types.ModelInfo` | دالة |
| `جيني_بريسيس_أنواع_موديل_معلومات_جلب_بريسيس` | `genai_prices.types.ModelInfo.get_prices` | دالة |
| `جيني_بريسيس_أنواع_موديل_معلومات_سوماري` | `genai_prices.types.ModelInfo.summary` | دالة |
| `جيني_بريسيس_أنواع_موديل_معلومات_كالك_بريك` | `genai_prices.types.ModelInfo.calc_price` | دالة |
| `جيني_بريسيس_أنواع_موديل_معلومات_هل_طابق` | `genai_prices.types.ModelInfo.is_match` | دالة |
| `جيني_بريسيس_أنواع_وساج` | `genai_prices.types.Usage` | دالة |
| `جيني_بريسيس_أنواع_وساج_ريبورتيد_قيمة` | `genai_prices.types.Usage.reported_value` | دالة |
| `جيني_بريسيس_أنواع_وساج_فروم_راو` | `genai_prices.types.Usage.from_raw` | دالة |
| `جيني_بريسيس_أنواع_وساج_يكستراكتور` | `genai_prices.types.UsageExtractor` | دالة |
| `جيني_بريسيس_أنواع_وساج_يكستراكتور_مابينج` | `genai_prices.types.UsageExtractorMapping` | دالة |
| `جيني_بريسيس_أنواع_وساج_يكستراكتور_يكستراكت` | `genai_prices.types.UsageExtractor.extract` | دالة |
| `جيني_بريسيس_أنواع_وقت_من_تاريخ_كونسترينت` | `genai_prices.types.TimeOfDateConstraint` | دالة |
| `جيني_بريسيس_أنواع_وقت_من_تاريخ_كونسترينت_اكتيف` | `genai_prices.types.TimeOfDateConstraint.active` | دالة |
| `جيني_بريسيس_أنواع_يكستراكتيد_وساج` | `genai_prices.types.ExtractedUsage` | دالة |
| `جيني_بريسيس_أنواع_يكستراكتيد_وساج_كالك_بريك` | `genai_prices.types.ExtractedUsage.calc_price` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت` | `genai_prices.data_snapshot.DataSnapshot` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_اكتيف` | `genai_prices.data_snapshot.DataSnapshot.active` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_جد_بروفيدير` | `genai_prices.data_snapshot.DataSnapshot.find_provider` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_جد_بروفيدير_موديل` | `genai_prices.data_snapshot.DataSnapshot.find_provider_model` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_كالك` | `genai_prices.data_snapshot.DataSnapshot.calc` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_يكستراكت_وساج` | `genai_prices.data_snapshot.DataSnapshot.extract_usage` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_جد_بروفيدير_حسب_يد` | `genai_prices.data_snapshot.find_provider_by_id` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_جلب_سنابشوت` | `genai_prices.data_snapshot.get_snapshot` | دالة |
| `جيني_بريسيس_بيانات_سنابشوت_ضبط_كوستوم_سنابشوت` | `genai_prices.data_snapshot.set_custom_snapshot` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_انتظار_بريسيس_وبداتيد_اسينك` | `genai_prices.update_prices.wait_prices_updated_async` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_انتظار_بريسيس_وبداتيد_تزامن` | `genai_prices.update_prices.wait_prices_updated_sync` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس` | `genai_prices.update_prices.UpdatePrices` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_إيقاف` | `genai_prices.update_prices.UpdatePrices.stop` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_انتظار` | `genai_prices.update_prices.UpdatePrices.wait` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_بدء` | `genai_prices.update_prices.UpdatePrices.start` | دالة |
| `جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_فيتش` | `genai_prices.update_prices.UpdatePrices.fetch` | دالة |
| `جيني_بريسيس_ديكومبوس_كومبوت_ليف_قيم` | `genai_prices.decompose.compute_leaf_values` | دالة |
| `جيني_بريسيس_ديكومبوس_هل_ديسيندانت_ور_سيلف` | `genai_prices.decompose.is_descendant_or_self` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_اربط_كوفيراج` | `genai_prices.validation.validate_join_coverage` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_انسيستور_كوفيراج` | `genai_prices.validation.validate_ancestor_coverage` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_بريسيد_ونيتس` | `genai_prices.validation.validate_priced_units` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_بريك_مفاتيح` | `genai_prices.validation.validate_price_keys` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_موديل_بريك` | `genai_prices.validation.validate_model_price` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_يكستراكتور_ديستيناتيونس` | `genai_prices.validation.validate_extractor_destinations` | دالة |
| `جيني_بريسيس_فاليداتيون_فاليدات_يكستراكتور_ريسونينج_كوفيراج` | `genai_prices.validation.validate_extractor_reasoning_coverage` | دالة |
| `جيني_بريسيس_كالك_بريك` | `genai_prices.calc_price` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ديف` | `genai_prices.units.UnitDef` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ديف_هل_كومباتيبل_ويث` | `genai_prices.units.UnitDef.is_compatible_with` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ريجيستري` | `genai_prices.units.UnitRegistry` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ريجيستري_انسيستور_وساج_مفاتيح` | `genai_prices.units.UnitRegistry.ancestor_usage_keys` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ريجيستري_جد_اربط` | `genai_prices.units.UnitRegistry.find_join` | دالة |
| `جيني_بريسيس_ونيتس_ونيت_ريجيستري_ونيت_فور_بريك_مفتاح` | `genai_prices.units.UnitRegistry.unit_for_price_key` | دالة |
| `جيني_بريسيس_يكستراكت_وساج` | `genai_prices.extract_usage` | دالة |
| `جيني_بريسيس_أنواع_MAX_EMAX` | `genai_prices.types.MAX_EMAX` | ثابت |
| `جيني_بريسيس_أنواع_MIN_EMIN` | `genai_prices.types.MIN_EMIN` | ثابت |
| `جيني_بريسيس_أنواع_TYPE_تشيكينج` | `genai_prices.types.TYPE_CHECKING` | ثابت |
| `جيني_بريسيس_حدّث_بريسيس_افتراضي_حدّث_URL` | `genai_prices.update_prices.DEFAULT_UPDATE_URL` | ثابت |
