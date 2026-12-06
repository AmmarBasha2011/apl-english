"""مولّد تلقائياً — مكتبة english لـ APL.

مكتبة english للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية english، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENGLISH_FUNCS = {
    "ينجليش_كاسينج_تكرار_كلمات": "english.casing.iter_words",
    "ينجليش_كاسينج_كلمات": "english.casing.Words",
    "ينجليش_كاسينج_كلمات_تيتل": "english.casing.Words.title",
    "ينجليش_كاسينج_كلمات_سناك": "english.casing.Words.snake",
    "ينجليش_كاسينج_كلمات_كاميل": "english.casing.Words.camel",
    "ينجليش_كاسينج_كلمات_لوير": "english.casing.Words.lower",
    "ينجليش_كاسينج_كلمات_وبير": "english.casing.Words.upper",
    "ينجليش_نص_أول_سينتينك": "english.text.first_sentence",
}

ENGLISH_CONSTS = {
}

IMPORT_MODULES = ['english', 'english.casing', 'english.text']
IMPORT_CHECK = r"(?<![\w.])(?:english)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENGLISH_HELP = [
    "# english - مكتبة english للغة APL",
]

_ENGLISH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _english_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENGLISH_CONSTS:
        return ENGLISH_CONSTS[word]
    if word in ENGLISH_FUNCS:
        return ENGLISH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENGLISH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENGLISH_TOKEN.sub(_english_replace, text)
