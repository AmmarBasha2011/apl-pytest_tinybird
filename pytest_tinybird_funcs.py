"""مولّد تلقائياً — مكتبة pytest_tinybird لـ APL.

مكتبة pytest_tinybird للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_tinybird، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_TINYBIRD_FUNCS = {
    "بيتيست_تينيبيرد_بلوجين_بيتيست_ادوبتيون": "pytest_tinybird.plugin.pytest_addoption",
    "بيتيست_تينيبيرد_بلوجين_بيتيست_كونفيجور": "pytest_tinybird.plugin.pytest_configure",
    "بيتيست_تينيبيرد_بلوجين_بيتيست_ونكونفيجور": "pytest_tinybird.plugin.pytest_unconfigure",
    "بيتيست_تينيبيرد_تينيبيرد_تينيبيرد_ريبورت": "pytest_tinybird.tinybird.TinybirdReport",
    "بيتيست_تينيبيرد_تينيبيرد_تينيبيرد_ريبورت_بيتيست_تيرمينال_سوماري": "pytest_tinybird.tinybird.TinybirdReport.pytest_terminal_summary",
    "بيتيست_تينيبيرد_تينيبيرد_تينيبيرد_ريبورت_بيتيست_سيسيونفينيش": "pytest_tinybird.tinybird.TinybirdReport.pytest_sessionfinish",
    "بيتيست_تينيبيرد_تينيبيرد_تينيبيرد_ريبورت_ريبورت": "pytest_tinybird.tinybird.TinybirdReport.report",
}

PYTEST_TINYBIRD_CONSTS = {
    "بيتيست_تينيبيرد_تينيبيرد_ريكويست_مهلة": "pytest_tinybird.tinybird.REQUEST_TIMEOUT",
}

IMPORT_MODULES = ['pytest_tinybird', 'pytest_tinybird.plugin', 'pytest_tinybird.tinybird']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_tinybird)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_TINYBIRD_HELP = [
    "# pytest_tinybird - مكتبة pytest_tinybird للغة APL",
]

_PYTEST_TINYBIRD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_tinybird_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_TINYBIRD_CONSTS:
        return PYTEST_TINYBIRD_CONSTS[word]
    if word in PYTEST_TINYBIRD_FUNCS:
        return PYTEST_TINYBIRD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_TINYBIRD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_TINYBIRD_TOKEN.sub(_pytest_tinybird_replace, text)
