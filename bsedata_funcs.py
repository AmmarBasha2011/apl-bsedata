"""مولّد تلقائياً — مكتبة bsedata لـ APL.

مكتبة bsedata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bsedata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BSEDATA_FUNCS = {
    "مكتبة_بس_BSE": "bsedata.bse.BSE",
    "مكتبة_بس_BSE_توب_جينيرس": "bsedata.bse.BSE.topGainers",
    "مكتبة_بس_BSE_توب_لوسيرس": "bsedata.bse.BSE.topLosers",
    "مكتبة_بس_BSE_جلب_بهاف_انسخ_بيانات": "bsedata.bse.BSE.getBhavCopyData",
    "مكتبة_بس_BSE_جلب_سكريب_كوديس": "bsedata.bse.BSE.getScripCodes",
    "مكتبة_بس_BSE_جلب_كوت": "bsedata.bse.BSE.getQuote",
    "مكتبة_بس_BSE_جلب_ينديسيس": "bsedata.bse.BSE.getIndices",
    "مكتبة_بس_BSE_حدّث_سكريب_كوديس": "bsedata.bse.BSE.updateScripCodes",
    "مكتبة_بس_BSE_فيريفي_سكريب_كود": "bsedata.bse.BSE.verifyScripCode",
    "مكتبة_بهافكوبي_حمّل_بهاف_انسخ_بيانات": "bsedata.bhavcopy.loadBhavCopyData",
    "مكتبة_بهافكوبي_طبّق_بهاف_انسخ_رو_إلى_قاموس": "bsedata.bhavcopy.mapBhavCopyRowToDict",
    "مكتبة_جينيرس_جلب_جينيرس": "bsedata.gainers.getGainers",
    "مكتبة_كوت_كوت": "bsedata.quote.quote",
    "مكتبة_لوسيرس_جلب_لوسيرس": "bsedata.losers.getLosers",
    "مكتبة_يكسيبتيونس_بهاف_انسخ_نوت_فاوند": "bsedata.exceptions.BhavCopyNotFound",
    "مكتبة_يكسيبتيونس_ينفاليد_ستوك_استثناء": "bsedata.exceptions.InvalidStockException",
    "مكتبة_ينديسيس_ينديسيس": "bsedata.indices.indices",
}

BSEDATA_CONSTS = {
}

IMPORT_MODULES = ['bsedata', 'bsedata.bhavcopy', 'bsedata.bse', 'bsedata.exceptions', 'bsedata.gainers', 'bsedata.indices', 'bsedata.losers', 'bsedata.quote']
IMPORT_CHECK = r"(?<![\w.])(?:bsedata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BSEDATA_HELP = [
    "# bsedata - مكتبة bsedata للغة APL",
]

_BSEDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bsedata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BSEDATA_CONSTS:
        return BSEDATA_CONSTS[word]
    if word in BSEDATA_FUNCS:
        return BSEDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BSEDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BSEDATA_TOKEN.sub(_bsedata_replace, text)
