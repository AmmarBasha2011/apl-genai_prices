"""مولّد تلقائياً — مكتبة genai_prices لـ APL.

مكتبة genai_prices للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية genai_prices، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENAI_PRICES_FUNCS = {
    "جيني_بريسيس_أنواع_اري_طابق": "genai_prices.types.ArrayMatch",
    "جيني_بريسيس_أنواع_اري_طابق_يكستراكت": "genai_prices.types.ArrayMatch.extract",
    "جيني_بريسيس_أنواع_بدء_تاريخ_كونسترينت": "genai_prices.types.StartDateConstraint",
    "جيني_بريسيس_أنواع_بدء_تاريخ_كونسترينت_اكتيف": "genai_prices.types.StartDateConstraint.active",
    "جيني_بريسيس_أنواع_بروفيدير": "genai_prices.types.Provider",
    "جيني_بريسيس_أنواع_بروفيدير_جد_موديل": "genai_prices.types.Provider.find_model",
    "جيني_بريسيس_أنواع_بروفيدير_سوماري": "genai_prices.types.Provider.summary",
    "جيني_بريسيس_أنواع_بروفيدير_يكستراكت_وساج": "genai_prices.types.Provider.extract_usage",
    "جيني_بريسيس_أنواع_بريك_فاريانت": "genai_prices.types.PriceVariant",
    "جيني_بريسيس_أنواع_بريك_كالكولاتيون": "genai_prices.types.PriceCalculation",
    "جيني_بريسيس_أنواع_تير": "genai_prices.types.Tier",
    "جيني_بريسيس_أنواع_تيريد_بريسيس": "genai_prices.types.TieredPrices",
    "جيني_بريسيس_أنواع_كالك_بريك": "genai_prices.types.CalcPrice",
    "جيني_بريسيس_أنواع_كالك_ونيت_بريك": "genai_prices.types.calc_unit_price",
    "جيني_بريسيس_أنواع_كلاوس_اند": "genai_prices.types.ClauseAnd",
    "جيني_بريسيس_أنواع_كلاوس_اند_هل_طابق": "genai_prices.types.ClauseAnd.is_match",
    "جيني_بريسيس_أنواع_كلاوس_ديسكريميناتور": "genai_prices.types.clause_discriminator",
    "جيني_بريسيس_أنواع_كلاوس_ريجيكس": "genai_prices.types.ClauseRegex",
    "جيني_بريسيس_أنواع_كلاوس_ريجيكس_هل_طابق": "genai_prices.types.ClauseRegex.is_match",
    "جيني_بريسيس_أنواع_كلاوس_ستارتس_ويث": "genai_prices.types.ClauseStartsWith",
    "جيني_بريسيس_أنواع_كلاوس_ستارتس_ويث_هل_طابق": "genai_prices.types.ClauseStartsWith.is_match",
    "جيني_بريسيس_أنواع_كلاوس_نهاية_ويث": "genai_prices.types.ClauseEndsWith",
    "جيني_بريسيس_أنواع_كلاوس_نهاية_ويث_هل_طابق": "genai_prices.types.ClauseEndsWith.is_match",
    "جيني_بريسيس_أنواع_كلاوس_ور": "genai_prices.types.ClauseOr",
    "جيني_بريسيس_أنواع_كلاوس_ور_هل_طابق": "genai_prices.types.ClauseOr.is_match",
    "جيني_بريسيس_أنواع_كلاوس_يحتوي": "genai_prices.types.ClauseContains",
    "جيني_بريسيس_أنواع_كلاوس_يحتوي_هل_طابق": "genai_prices.types.ClauseContains.is_match",
    "جيني_بريسيس_أنواع_كلاوس_يكوالس": "genai_prices.types.ClauseEquals",
    "جيني_بريسيس_أنواع_كلاوس_يكوالس_هل_طابق": "genai_prices.types.ClauseEquals.is_match",
    "جيني_بريسيس_أنواع_كونديتيونال_بريك": "genai_prices.types.ConditionalPrice",
    "جيني_بريسيس_أنواع_موديل_بريك": "genai_prices.types.ModelPrice",
    "جيني_بريسيس_أنواع_موديل_بريك_كالك_بريك": "genai_prices.types.ModelPrice.calc_price",
    "جيني_بريسيس_أنواع_موديل_معلومات": "genai_prices.types.ModelInfo",
    "جيني_بريسيس_أنواع_موديل_معلومات_جلب_بريسيس": "genai_prices.types.ModelInfo.get_prices",
    "جيني_بريسيس_أنواع_موديل_معلومات_سوماري": "genai_prices.types.ModelInfo.summary",
    "جيني_بريسيس_أنواع_موديل_معلومات_كالك_بريك": "genai_prices.types.ModelInfo.calc_price",
    "جيني_بريسيس_أنواع_موديل_معلومات_هل_طابق": "genai_prices.types.ModelInfo.is_match",
    "جيني_بريسيس_أنواع_وساج": "genai_prices.types.Usage",
    "جيني_بريسيس_أنواع_وساج_ريبورتيد_قيمة": "genai_prices.types.Usage.reported_value",
    "جيني_بريسيس_أنواع_وساج_فروم_راو": "genai_prices.types.Usage.from_raw",
    "جيني_بريسيس_أنواع_وساج_يكستراكتور": "genai_prices.types.UsageExtractor",
    "جيني_بريسيس_أنواع_وساج_يكستراكتور_مابينج": "genai_prices.types.UsageExtractorMapping",
    "جيني_بريسيس_أنواع_وساج_يكستراكتور_يكستراكت": "genai_prices.types.UsageExtractor.extract",
    "جيني_بريسيس_أنواع_وقت_من_تاريخ_كونسترينت": "genai_prices.types.TimeOfDateConstraint",
    "جيني_بريسيس_أنواع_وقت_من_تاريخ_كونسترينت_اكتيف": "genai_prices.types.TimeOfDateConstraint.active",
    "جيني_بريسيس_أنواع_يكستراكتيد_وساج": "genai_prices.types.ExtractedUsage",
    "جيني_بريسيس_أنواع_يكستراكتيد_وساج_كالك_بريك": "genai_prices.types.ExtractedUsage.calc_price",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت": "genai_prices.data_snapshot.DataSnapshot",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_اكتيف": "genai_prices.data_snapshot.DataSnapshot.active",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_جد_بروفيدير": "genai_prices.data_snapshot.DataSnapshot.find_provider",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_جد_بروفيدير_موديل": "genai_prices.data_snapshot.DataSnapshot.find_provider_model",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_كالك": "genai_prices.data_snapshot.DataSnapshot.calc",
    "جيني_بريسيس_بيانات_سنابشوت_بيانات_سنابشوت_يكستراكت_وساج": "genai_prices.data_snapshot.DataSnapshot.extract_usage",
    "جيني_بريسيس_بيانات_سنابشوت_جد_بروفيدير_حسب_يد": "genai_prices.data_snapshot.find_provider_by_id",
    "جيني_بريسيس_بيانات_سنابشوت_جلب_سنابشوت": "genai_prices.data_snapshot.get_snapshot",
    "جيني_بريسيس_بيانات_سنابشوت_ضبط_كوستوم_سنابشوت": "genai_prices.data_snapshot.set_custom_snapshot",
    "جيني_بريسيس_حدّث_بريسيس_انتظار_بريسيس_وبداتيد_اسينك": "genai_prices.update_prices.wait_prices_updated_async",
    "جيني_بريسيس_حدّث_بريسيس_انتظار_بريسيس_وبداتيد_تزامن": "genai_prices.update_prices.wait_prices_updated_sync",
    "جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس": "genai_prices.update_prices.UpdatePrices",
    "جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_إيقاف": "genai_prices.update_prices.UpdatePrices.stop",
    "جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_انتظار": "genai_prices.update_prices.UpdatePrices.wait",
    "جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_بدء": "genai_prices.update_prices.UpdatePrices.start",
    "جيني_بريسيس_حدّث_بريسيس_حدّث_بريسيس_فيتش": "genai_prices.update_prices.UpdatePrices.fetch",
    "جيني_بريسيس_ديكومبوس_كومبوت_ليف_قيم": "genai_prices.decompose.compute_leaf_values",
    "جيني_بريسيس_ديكومبوس_هل_ديسيندانت_ور_سيلف": "genai_prices.decompose.is_descendant_or_self",
    "جيني_بريسيس_فاليداتيون_فاليدات_اربط_كوفيراج": "genai_prices.validation.validate_join_coverage",
    "جيني_بريسيس_فاليداتيون_فاليدات_انسيستور_كوفيراج": "genai_prices.validation.validate_ancestor_coverage",
    "جيني_بريسيس_فاليداتيون_فاليدات_بريسيد_ونيتس": "genai_prices.validation.validate_priced_units",
    "جيني_بريسيس_فاليداتيون_فاليدات_بريك_مفاتيح": "genai_prices.validation.validate_price_keys",
    "جيني_بريسيس_فاليداتيون_فاليدات_موديل_بريك": "genai_prices.validation.validate_model_price",
    "جيني_بريسيس_فاليداتيون_فاليدات_يكستراكتور_ديستيناتيونس": "genai_prices.validation.validate_extractor_destinations",
    "جيني_بريسيس_فاليداتيون_فاليدات_يكستراكتور_ريسونينج_كوفيراج": "genai_prices.validation.validate_extractor_reasoning_coverage",
    "جيني_بريسيس_كالك_بريك": "genai_prices.calc_price",
    "جيني_بريسيس_ونيتس_ونيت_ديف": "genai_prices.units.UnitDef",
    "جيني_بريسيس_ونيتس_ونيت_ديف_هل_كومباتيبل_ويث": "genai_prices.units.UnitDef.is_compatible_with",
    "جيني_بريسيس_ونيتس_ونيت_ريجيستري": "genai_prices.units.UnitRegistry",
    "جيني_بريسيس_ونيتس_ونيت_ريجيستري_انسيستور_وساج_مفاتيح": "genai_prices.units.UnitRegistry.ancestor_usage_keys",
    "جيني_بريسيس_ونيتس_ونيت_ريجيستري_جد_اربط": "genai_prices.units.UnitRegistry.find_join",
    "جيني_بريسيس_ونيتس_ونيت_ريجيستري_ونيت_فور_بريك_مفتاح": "genai_prices.units.UnitRegistry.unit_for_price_key",
    "جيني_بريسيس_يكستراكت_وساج": "genai_prices.extract_usage",
}

GENAI_PRICES_CONSTS = {
    "جيني_بريسيس_أنواع_MAX_EMAX": "genai_prices.types.MAX_EMAX",
    "جيني_بريسيس_أنواع_MIN_EMIN": "genai_prices.types.MIN_EMIN",
    "جيني_بريسيس_أنواع_TYPE_تشيكينج": "genai_prices.types.TYPE_CHECKING",
    "جيني_بريسيس_حدّث_بريسيس_افتراضي_حدّث_URL": "genai_prices.update_prices.DEFAULT_UPDATE_URL",
}

IMPORT_MODULES = ['genai_prices', 'genai_prices.data_snapshot', 'genai_prices.decompose', 'genai_prices.types', 'genai_prices.units', 'genai_prices.update_prices', 'genai_prices.validation']
IMPORT_CHECK = r"(?<![\w.])(?:genai_prices)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENAI_PRICES_HELP = [
    "# genai_prices - مكتبة genai_prices للغة APL",
]

_GENAI_PRICES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _genai_prices_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENAI_PRICES_CONSTS:
        return GENAI_PRICES_CONSTS[word]
    if word in GENAI_PRICES_FUNCS:
        return GENAI_PRICES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENAI_PRICES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENAI_PRICES_TOKEN.sub(_genai_prices_replace, text)
