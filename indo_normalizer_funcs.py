"""مولّد تلقائياً — مكتبة indo_normalizer لـ APL.

مكتبة indo_normalizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indo_normalizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDO_NORMALIZER_FUNCS = {
    "يندو_نورماليزير_فونكتيونس_توكينيز_نص": "indo_normalizer.functions.tokenize_text",
    "يندو_نورماليزير_فونكتيونس_سلانج_إلى_فورمال": "indo_normalizer.functions.slang_to_formal",
    "يندو_نورماليزير_فونكتيونس_نورماليز_ريبيتيتيونس": "indo_normalizer.functions.normalize_repetitions",
    "يندو_نورماليزير_فونكتيونس_نورماليز_فورسيد_ليت": "indo_normalizer.functions.normalize_forced_leet",
    "يندو_نورماليزير_فونكتيونس_نورماليز_ليت": "indo_normalizer.functions.normalize_leet",
    "يندو_نورماليزير_فونكتيونس_هل_ابريفياتيون": "indo_normalizer.functions.is_abbreviation",
    "يندو_نورماليزير_فونكتيونس_هل_تيبو": "indo_normalizer.functions.is_typo",
}

INDO_NORMALIZER_CONSTS = {
}

IMPORT_MODULES = ['indo_normalizer', 'indo_normalizer.Normalizer', 'indo_normalizer.functions']
IMPORT_CHECK = r"(?<![\w.])(?:indo_normalizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDO_NORMALIZER_HELP = [
    "# indo_normalizer - مكتبة indo_normalizer للغة APL",
]

_INDO_NORMALIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indo_normalizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDO_NORMALIZER_CONSTS:
        return INDO_NORMALIZER_CONSTS[word]
    if word in INDO_NORMALIZER_FUNCS:
        return INDO_NORMALIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDO_NORMALIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDO_NORMALIZER_TOKEN.sub(_indo_normalizer_replace, text)
