"""مولّد تلقائياً — مكتبة typeid_python لـ APL.

مكتبة typeid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typeid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPEID_PYTHON_FUNCS = {
    "تيبيد_كوديكس_أساس_32_ديكود": "typeid.codecs.base32.decode",
    "تيبيد_كوديكس_أساس_32_ينكود": "typeid.codecs.base32.encode",
    "تيبيد_كور_بارسينج_جلب_بريفيكس_اند_سوفيكس": "typeid.core.parsing.get_prefix_and_suffix",
    "تيبيد_كور_تيبيد_فروم_نص": "typeid.core.typeid.from_string",
    "تيبيد_كور_تيبيد_فروم_ويد": "typeid.core.typeid.from_uuid",
    "تيبيد_كور_تيبيد_نوع_ID": "typeid.core.typeid.TypeID",
    "تيبيد_كور_تيبيد_نوع_ID_فروم_نص": "typeid.core.typeid.TypeID.from_string",
    "تيبيد_كور_تيبيد_نوع_ID_فروم_ويد": "typeid.core.typeid.TypeID.from_uuid",
    "تيبيد_كور_فاكتوري_تيبيد_فاكتوري": "typeid.core.factory.typeid_factory",
    "تيبيد_كور_فاكتوري_نوع_ID_فاكتوري": "typeid.core.factory.TypeIDFactory",
    "تيبيد_كور_فاليداتيون_فاليدات_بريفيكس": "typeid.core.validation.validate_prefix",
    "تيبيد_كور_فاليداتيون_فاليدات_سوفيكس_اند_ديكود": "typeid.core.validation.validate_suffix_and_decode",
    "تيبيد_كور_يرورس_بريفيكس_فاليداتيون_استثناء": "typeid.core.errors.PrefixValidationException",
    "تيبيد_كور_يرورس_سوفيكس_فاليداتيون_استثناء": "typeid.core.errors.SuffixValidationException",
    "تيبيد_كور_يرورس_نوع_ID_استثناء": "typeid.core.errors.TypeIDException",
    "تيبيد_كور_يرورس_ينفاليد_نوع_ID_نص_استثناء": "typeid.core.errors.InvalidTypeIDStringException",
    "تيبيد_يكسبلين_ديسكوفيري_تكرار_افتراضي_كانديدات_باثس": "typeid.explain.discovery.iter_default_candidate_paths",
    "تيبيد_يكسبلين_ديسكوفيري_ديسكوفير_ستشيما_مسار": "typeid.explain.discovery.discover_schema_path",
    "تيبيد_يكسبلين_ديسكوفيري_ديسكوفيري_نتيجة": "typeid.explain.discovery.DiscoveryResult",
    "تيبيد_يكسبلين_ريجيستري_حمّل_ريجيستري": "typeid.explain.registry.load_registry",
    "تيبيد_يكسبلين_ريجيستري_ريجيستري_حمّل_خطأ": "typeid.explain.registry.RegistryLoadError",
    "تيبيد_يكسبلين_ريجيستري_ريجيستري_حمّل_نتيجة": "typeid.explain.registry.RegistryLoadResult",
    "تيبيد_يكسبلين_ريجيستري_ستشيما_ريجيستري": "typeid.explain.registry.SchemaRegistry",
    "تيبيد_يكسبلين_ريجيستري_ستشيما_ريجيستري_جلب": "typeid.explain.registry.SchemaRegistry.get",
    "تيبيد_يكسبلين_ريجيستري_ماك_لوكوب": "typeid.explain.registry.make_lookup",
    "تيبيد_يكسبلين_فورماتيرس_ريندير_تيمبلات": "typeid.explain.formatters.render_template",
    "تيبيد_يكسبلين_فورماتيرس_ساف_فورمات_قاموس": "typeid.explain.formatters.SafeFormatDict",
    "تيبيد_يكسبلين_فورماتيرس_فورمات_يكسبلاناتيون_بريتي": "typeid.explain.formatters.format_explanation_pretty",
    "تيبيد_يكسبلين_فورماتيرس_فورمات_يكسبلاناتيون_جسون": "typeid.explain.formatters.format_explanation_json",
    "تيبيد_يكسبلين_موديل_بارس_خطأ": "typeid.explain.model.ParseError",
    "تيبيد_يكسبلين_موديل_بارسيد_نوع_ID": "typeid.explain.model.ParsedTypeID",
    "تيبيد_يكسبلين_موديل_بروفينانك": "typeid.explain.model.Provenance",
    "تيبيد_يكسبلين_موديل_نوع_ستشيما": "typeid.explain.model.TypeSchema",
    "تيبيد_يكسبلين_موديل_يكسبلاناتيون": "typeid.explain.model.Explanation",
    "تيبيد_يكسبلين_موديل_يكسبلاناتيون_إلى_قاموس": "typeid.explain.model.Explanation.to_dict",
    "تيبيد_يكسبلين_يكسبلين": "typeid.explain.explain",
    "تيبيد_يكسبلين_ينجين_يكسبلين": "typeid.explain.engine.explain",
    "تيبيد_ينتيجراتيونس_بيدانتيك_ف_2_نوع_ID_فيلد": "typeid.integrations.pydantic.v2.TypeIDField",
}

TYPEID_PYTHON_CONSTS = {
    "تيبيد_كور_فاليداتيون_الفابيت": "typeid.core.validation.ALPHABET",
    "تيبيد_كور_فاليداتيون_سوفيكس_LEN": "typeid.core.validation.SUFFIX_LEN",
    "تيبيد_كور_كونستانتس_الفابيت": "typeid.core.constants.ALPHABET",
    "تيبيد_كور_كونستانتس_بريفيكس_MAX_LEN": "typeid.core.constants.PREFIX_MAX_LEN",
    "تيبيد_كور_كونستانتس_سوفيكس_LEN": "typeid.core.constants.SUFFIX_LEN",
    "تيبيد_كونستانتس_الفابيت": "typeid.constants.ALPHABET",
    "تيبيد_كونستانتس_بريفيكس_MAX_LEN": "typeid.constants.PREFIX_MAX_LEN",
    "تيبيد_كونستانتس_سوفيكس_LEN": "typeid.constants.SUFFIX_LEN",
    "تيبيد_يكسبلين_موديل_بروفينانك_ديريفيد_FROM_ID": "typeid.explain.model.Provenance.DERIVED_FROM_ID",
    "تيبيد_يكسبلين_موديل_بروفينانك_ستشيما": "typeid.explain.model.Provenance.SCHEMA",
    "تيبيد_يكسبلين_موديل_بروفينانك_ونكنون": "typeid.explain.model.Provenance.UNKNOWN",
    "تيبيد_يكسبلين_موديل_بروفينانك_يكستيرنال": "typeid.explain.model.Provenance.EXTERNAL",
}

IMPORT_MODULES = ['typeid', 'typeid.codecs.base32', 'typeid.constants', 'typeid.core.constants', 'typeid.core.errors', 'typeid.core.factory', 'typeid.core.parsing', 'typeid.core.typeid', 'typeid.core.validation', 'typeid.explain', 'typeid.explain.discovery', 'typeid.explain.engine', 'typeid.explain.formatters', 'typeid.explain.model', 'typeid.explain.registry', 'typeid.integrations.pydantic.v2']
IMPORT_CHECK = r"(?<![\w.])(?:typeid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPEID_PYTHON_HELP = [
    "# typeid_python - مكتبة typeid للغة APL",
]

_TYPEID_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typeid_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPEID_PYTHON_CONSTS:
        return TYPEID_PYTHON_CONSTS[word]
    if word in TYPEID_PYTHON_FUNCS:
        return TYPEID_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPEID_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPEID_PYTHON_TOKEN.sub(_typeid_python_replace, text)
