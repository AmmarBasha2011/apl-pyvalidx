"""مولّد تلقائياً — مكتبة pyvalidx لـ APL.

مكتبة pyvalidx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvalidx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVALIDX_FUNCS = {
    "بيفاليدكس_أنواع_هل_بولين": "pyvalidx.types.is_boolean",
    "بيفاليدكس_أنواع_هل_قائمة": "pyvalidx.types.is_list",
    "بيفاليدكس_أنواع_هل_قاموس": "pyvalidx.types.is_dict",
    "بيفاليدكس_أنواع_هل_ين": "pyvalidx.types.is_in",
    "بيفاليدكس_استثناء_فاليداتيون_استثناء": "pyvalidx.exception.ValidationException",
    "بيفاليدكس_استثناء_فاليداتيون_استثناء_إلى_جسون": "pyvalidx.exception.ValidationException.to_json",
    "بيفاليدكس_استثناء_فاليداتيون_استثناء_إلى_قاموس": "pyvalidx.exception.ValidationException.to_dict",
    "بيفاليدكس_تاريخ_هل_باست_تاريخ": "pyvalidx.date.is_past_date",
    "بيفاليدكس_تاريخ_هل_تاريخ": "pyvalidx.date.is_date",
    "بيفاليدكس_تاريخ_هل_تودي": "pyvalidx.date.is_today",
    "بيفاليدكس_تاريخ_هل_فوتور_تاريخ": "pyvalidx.date.is_future_date",
    "بيفاليدكس_فيلدس_فيلد_فاليداتيد": "pyvalidx.fields.field_validated",
    "بيفاليدكس_كور_أدنى_طول": "pyvalidx.core.min_length",
    "بيفاليدكس_كور_أقصى_طول": "pyvalidx.core.max_length",
    "بيفاليدكس_كور_ريكويريد_يف": "pyvalidx.core.required_if",
    "بيفاليدكس_كور_سام_اس": "pyvalidx.core.same_as",
    "بيفاليدكس_كور_كوستوم": "pyvalidx.core.custom",
    "بيفاليدكس_كور_هل_ريكويريد": "pyvalidx.core.is_required",
    "بيفاليدكس_كور_هل_نوت_يمبتي": "pyvalidx.core.is_not_empty",
    "بيفاليدكس_موديل_فاليداتيد_موديل": "pyvalidx.model.ValidatedModel",
    "بيفاليدكس_موديل_فاليداتيد_موديل_فاليدات": "pyvalidx.model.ValidatedModel.validate",
    "بيفاليدكس_موديل_فاليداتيد_موديل_فاليدات_بيانات": "pyvalidx.model.ValidatedModel.validate_data",
    "بيفاليدكس_نص_مطابقات_ريجيكس": "pyvalidx.string.matches_regex",
    "بيفاليدكس_نص_نو_وهيتيسباك": "pyvalidx.string.no_whitespace",
    "بيفاليدكس_نص_هل_سترونج_باسورد": "pyvalidx.string.is_strong_password",
    "بيفاليدكس_نص_هل_فون": "pyvalidx.string.is_phone",
    "بيفاليدكس_نص_هل_يميل": "pyvalidx.string.is_email",
    "بيفاليدكس_نص_يملك_نو_كومون_باسورد": "pyvalidx.string.has_no_common_password",
    "بيفاليدكس_نوميريك_أدنى_قيمة": "pyvalidx.numeric.min_value",
    "بيفاليدكس_نوميريك_أقصى_قيمة": "pyvalidx.numeric.max_value",
    "بيفاليدكس_نوميريك_هل_بوسيتيف": "pyvalidx.numeric.is_positive",
    "بيفاليدكس_نوميريك_هل_عشري": "pyvalidx.numeric.is_float",
    "بيفاليدكس_نوميريك_هل_ينتيجير": "pyvalidx.numeric.is_integer",
}

PYVALIDX_CONSTS = {
}

IMPORT_MODULES = ['pyvalidx', 'pyvalidx.core', 'pyvalidx.date', 'pyvalidx.exception', 'pyvalidx.fields', 'pyvalidx.model', 'pyvalidx.numeric', 'pyvalidx.string', 'pyvalidx.types']
IMPORT_CHECK = r"(?<![\w.])(?:pyvalidx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVALIDX_HELP = [
    "# pyvalidx - مكتبة pyvalidx للغة APL",
]

_PYVALIDX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvalidx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVALIDX_CONSTS:
        return PYVALIDX_CONSTS[word]
    if word in PYVALIDX_FUNCS:
        return PYVALIDX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVALIDX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVALIDX_TOKEN.sub(_pyvalidx_replace, text)
