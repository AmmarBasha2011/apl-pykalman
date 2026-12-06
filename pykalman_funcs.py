"""مولّد تلقائياً — مكتبة pykalman لـ APL.

مكتبة build_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية build_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYKALMAN_FUNCS = {
    "بويلد_تولس_تشانجيلوج_اسيجن_برس": "build_tools.changelog.assign_prs",
    "بويلد_تولس_تشانجيلوج_جيثوب_كومبار_تاجس": "build_tools.changelog.github_compare_tags",
    "بويلد_تولس_تشانجيلوج_ريندير_تشانجيلوج": "build_tools.changelog.render_changelog",
    "بويلد_تولس_تشانجيلوج_ريندير_رو": "build_tools.changelog.render_row",
    "بويلد_تولس_تشانجيلوج_ريندير_كونتريبوتورس": "build_tools.changelog.render_contributors",
    "بويلد_تولس_تشانجيلوج_فيتش_بول_ريكويستس_سينك_آخر_ريليس": "build_tools.changelog.fetch_pull_requests_since_last_release",
    "بويلد_تولس_تشانجيلوج_فيتش_لاتيست_ريليس": "build_tools.changelog.fetch_latest_release",
    "بويلد_تولس_تشانجيلوج_فيتش_ميرجيد_بول_ريكويستس": "build_tools.changelog.fetch_merged_pull_requests",
}

PYKALMAN_CONSTS = {
    "بويلد_تولس_تشانجيلوج_OWNER": "build_tools.changelog.OWNER",
    "بويلد_تولس_تشانجيلوج_REPO": "build_tools.changelog.REPO",
    "بويلد_تولس_تشانجيلوج_جيثوب_REPOS": "build_tools.changelog.GITHUB_REPOS",
}

IMPORT_MODULES = ['build_tools', 'build_tools.changelog']
IMPORT_CHECK = r"(?<![\w.])(?:build_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYKALMAN_HELP = [
    "# pykalman - مكتبة build_tools للغة APL",
]

_PYKALMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pykalman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYKALMAN_CONSTS:
        return PYKALMAN_CONSTS[word]
    if word in PYKALMAN_FUNCS:
        return PYKALMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYKALMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYKALMAN_TOKEN.sub(_pykalman_replace, text)
