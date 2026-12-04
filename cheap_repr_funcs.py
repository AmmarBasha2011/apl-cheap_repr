"""مولّد تلقائياً — مكتبة cheap_repr لـ APL.

مكتبة cheap_repr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cheap_repr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHEAP_REPR_FUNCS = {
    "تشيب_ريبر_باسيك_ريبر": "cheap_repr.basic_repr",
    "تشيب_ريبر_تري_ريجيستير_ريبر": "cheap_repr.try_register_repr",
    "تشيب_ريبر_تشيب_ريبر": "cheap_repr.cheap_repr",
    "تشيب_ريبر_جد_ريبر_فونكتيون": "cheap_repr.find_repr_function",
    "تشيب_ريبر_ريبر_اري": "cheap_repr.repr_array",
    "تشيب_ريبر_ريبر_بانداس_سيريس": "cheap_repr.repr_pandas_Series",
    "تشيب_ريبر_ريبر_بانداس_فهرس": "cheap_repr.repr_pandas_Index",
    "تشيب_ريبر_ريبر_بانداس_كاتيجوريكال_فهرس": "cheap_repr.repr_pandas_CategoricalIndex",
    "تشيب_ريبر_ريبر_بانداس_مدى_فهرس": "cheap_repr.repr_pandas_RangeIndex",
    "تشيب_ريبر_ريبر_بانداس_مولتي_فهرس": "cheap_repr.repr_pandas_MultiIndex",
    "تشيب_ريبر_ريبر_بانداس_ينتيرفال_فهرس": "cheap_repr.repr_pandas_IntervalIndex",
    "تشيب_ريبر_ريبر_باوند_ميثود": "cheap_repr.repr_bound_method",
    "تشيب_ريبر_ريبر_بايتات": "cheap_repr.repr_bytes",
    "تشيب_ريبر_ريبر_برينتير": "cheap_repr.repr_Printer",
    "تشيب_ريبر_ريبر_بيانات_فرام": "cheap_repr.repr_DataFrame",
    "تشيب_ريبر_ريبر_ديفاولتديكت": "cheap_repr.repr_defaultdict",
    "تشيب_ريبر_ريبر_ديكوي": "cheap_repr.repr_deque",
    "تشيب_ريبر_ريبر_سلسلة_طبّق": "cheap_repr.repr_ChainMap",
    "تشيب_ريبر_ريبر_سوبريسيد_وارنينج": "cheap_repr.ReprSuppressedWarning",
    "تشيب_ريبر_ريبر_صحيح": "cheap_repr.repr_int",
    "تشيب_ريبر_ريبر_صف": "cheap_repr.repr_tuple",
    "تشيب_ريبر_ريبر_ضبط": "cheap_repr.repr_Set",
    "تشيب_ريبر_ريبر_ضبط_2": "cheap_repr.repr_set",
    "تشيب_ريبر_ريبر_فروزينسيت": "cheap_repr.repr_frozenset",
    "تشيب_ريبر_ريبر_قائمة": "cheap_repr.repr_list",
    "تشيب_ريبر_ريبر_قاموس": "cheap_repr.repr_dict",
    "تشيب_ريبر_ريبر_قاموس_عناصر": "cheap_repr.repr_dict_items",
    "تشيب_ريبر_ريبر_قاموس_قيم": "cheap_repr.repr_dict_values",
    "تشيب_ريبر_ريبر_قاموس_مفاتيح": "cheap_repr.repr_dict_keys",
    "تشيب_ريبر_ريبر_كاونتير": "cheap_repr.repr_Counter",
    "تشيب_ريبر_ريبر_كويري_ضبط": "cheap_repr.repr_QuerySet",
    "تشيب_ريبر_ريبر_مابينج": "cheap_repr.repr_Mapping",
    "تشيب_ريبر_ريبر_نداري": "cheap_repr.repr_ndarray",
    "تشيب_ريبر_ريبر_نص": "cheap_repr.repr_str",
    "تشيب_ريبر_ريبر_هيلبير": "cheap_repr.ReprHelper",
    "تشيب_ريبر_ريبر_هيلبير_ترونكات": "cheap_repr.ReprHelper.truncate",
    "تشيب_ريبر_ريبر_هيلبير_ريبر_يتيرابل": "cheap_repr.ReprHelper.repr_iterable",
    "تشيب_ريبر_ريبر_وبجيكت": "cheap_repr.repr_object",
    "تشيب_ريبر_ريبر_ورديريد_قاموس": "cheap_repr.repr_OrderedDict",
    "تشيب_ريبر_ريجيستير_ريبر": "cheap_repr.register_repr",
    "تشيب_ريبر_ريس_يكسيبتيونس_فروم_افتراضي_ريبر": "cheap_repr.raise_exceptions_from_default_repr",
    "تشيب_ريبر_ماكسبارتس": "cheap_repr.maxparts",
    "تشيب_ريبر_نورمال_ريبر": "cheap_repr.normal_repr",
    "تشيب_ريبر_وتيلس_استثناء_نص": "cheap_repr.utils.exception_string",
    "تشيب_ريبر_وتيلس_ساف_كوالنام": "cheap_repr.utils.safe_qualname",
    "تشيب_ريبر_وتيلس_فيويتيمس": "cheap_repr.utils.viewitems",
    "تشيب_ريبر_وتيلس_كوالنام": "cheap_repr.utils.qualname",
    "تشيب_ريبر_وتيلس_نوع_اسم": "cheap_repr.utils.type_name",
}

CHEAP_REPR_CONSTS = {
    "تشيب_ريبر_PY2": "cheap_repr.PY2",
    "تشيب_ريبر_PY3": "cheap_repr.PY3",
    "تشيب_ريبر_وتيلس_PY2": "cheap_repr.utils.PY2",
    "تشيب_ريبر_وتيلس_PY3": "cheap_repr.utils.PY3",
}

IMPORT_MODULES = ['cheap_repr', 'cheap_repr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cheap_repr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHEAP_REPR_HELP = [
    "# cheap_repr - مكتبة cheap_repr للغة APL",
]

_CHEAP_REPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cheap_repr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHEAP_REPR_CONSTS:
        return CHEAP_REPR_CONSTS[word]
    if word in CHEAP_REPR_FUNCS:
        return CHEAP_REPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHEAP_REPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHEAP_REPR_TOKEN.sub(_cheap_repr_replace, text)
