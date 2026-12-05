"""مولّد تلقائياً — مكتبة multiset لـ APL.

مكتبة multiset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTISET_FUNCS = {
    "مولتيسيت_أساس_مولتيسيت": "multiset.BaseMultiset",
    "مولتيسيت_أساس_مولتيسيت_اتحاد": "multiset.BaseMultiset.union",
    "مولتيسيت_أساس_مولتيسيت_انسخ": "multiset.BaseMultiset.copy",
    "مولتيسيت_أساس_مولتيسيت_تقاطع": "multiset.BaseMultiset.intersection",
    "مولتيسيت_أساس_مولتيسيت_تيميس": "multiset.BaseMultiset.times",
    "مولتيسيت_أساس_مولتيسيت_جزئية": "multiset.BaseMultiset.issubset",
    "مولتيسيت_أساس_مولتيسيت_جلب": "multiset.BaseMultiset.get",
    "مولتيسيت_أساس_مولتيسيت_شاملة": "multiset.BaseMultiset.issuperset",
    "مولتيسيت_أساس_مولتيسيت_عناصر": "multiset.BaseMultiset.items",
    "مولتيسيت_أساس_مولتيسيت_فرق": "multiset.BaseMultiset.difference",
    "مولتيسيت_أساس_مولتيسيت_فروم_يليمينتس": "multiset.BaseMultiset.from_elements",
    "مولتيسيت_أساس_مولتيسيت_قيم": "multiset.BaseMultiset.values",
    "مولتيسيت_أساس_مولتيسيت_كومبين": "multiset.BaseMultiset.combine",
    "مولتيسيت_أساس_مولتيسيت_متماثل_فرق": "multiset.BaseMultiset.symmetric_difference",
    "مولتيسيت_أساس_مولتيسيت_مميز_يليمينتس": "multiset.BaseMultiset.distinct_elements",
    "مولتيسيت_أساس_مولتيسيت_مولتيبليسيتيس": "multiset.BaseMultiset.multiplicities",
    "مولتيسيت_أساس_مولتيسيت_يسديسجوينت": "multiset.BaseMultiset.isdisjoint",
    "مولتيسيت_فروزين_مولتيسيت": "multiset.FrozenMultiset",
    "مولتيسيت_مولتيسيت": "multiset.Multiset",
    "مولتيسيت_مولتيسيت_أضف": "multiset.Multiset.add",
    "مولتيسيت_مولتيسيت_اتحاد_حدّث": "multiset.Multiset.union_update",
    "مولتيسيت_مولتيسيت_احذف": "multiset.Multiset.remove",
    "مولتيسيت_مولتيسيت_اسحب": "multiset.Multiset.pop",
    "مولتيسيت_مولتيسيت_امسح": "multiset.Multiset.clear",
    "مولتيسيت_مولتيسيت_تجاهل": "multiset.Multiset.discard",
    "مولتيسيت_مولتيسيت_تقاطع_حدّث": "multiset.Multiset.intersection_update",
    "مولتيسيت_مولتيسيت_تيميس_حدّث": "multiset.Multiset.times_update",
    "مولتيسيت_مولتيسيت_حدّث": "multiset.Multiset.update",
    "مولتيسيت_مولتيسيت_ضبط_افتراضي": "multiset.Multiset.setdefault",
    "مولتيسيت_مولتيسيت_فرق_حدّث": "multiset.Multiset.difference_update",
    "مولتيسيت_مولتيسيت_متماثل_فرق_حدّث": "multiset.Multiset.symmetric_difference_update",
}

MULTISET_CONSTS = {
}

IMPORT_MODULES = ['multiset']
IMPORT_CHECK = r"(?<![\w.])(?:multiset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTISET_HELP = [
    "# multiset - مكتبة multiset للغة APL",
]

_MULTISET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTISET_CONSTS:
        return MULTISET_CONSTS[word]
    if word in MULTISET_FUNCS:
        return MULTISET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTISET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTISET_TOKEN.sub(_multiset_replace, text)
