"""مولّد تلقائياً — مكتبة composeready لـ APL.

مكتبة composeready للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية composeready، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPOSEREADY_FUNCS = {
    "كومبوسيريدي_تشيكس_بورتس_تشيك": "composeready.checks.ports.check",
    "كومبوسيريدي_تشيكس_بيند_ماونتس_تشيك": "composeready.checks.bind_mounts.check",
    "كومبوسيريدي_تشيكس_جبو_تشيك": "composeready.checks.gpu.check",
    "كومبوسيريدي_فيندينج_فيندينج": "composeready.finding.Finding",
    "كومبوسيريدي_فيندينج_فيندينج_فورمات": "composeready.finding.Finding.format",
    "كومبوسيريدي_كلي_بويلد_بارسير": "composeready.cli.build_parser",
    "كومبوسيريدي_كلي_شغّل": "composeready.cli.run",
    "كومبوسيريدي_كلي_مين": "composeready.cli.main",
    "كومبوسيريدي_كومبوس_بروجيكت_ينف": "composeready.compose.project_env",
    "كومبوسيريدي_كومبوس_تكرار_سيرفيسيس": "composeready.compose.iter_services",
    "كومبوسيريدي_كومبوس_جد_كومبوس_ملف": "composeready.compose.find_compose_file",
    "كومبوسيريدي_كومبوس_حمّل_دوتينف": "composeready.compose.load_dotenv",
    "كومبوسيريدي_كومبوس_حمّل_كومبوس": "composeready.compose.load_compose",
    "كومبوسيريدي_كومبوس_ريسولف_ينف": "composeready.compose.resolve_env",
}

COMPOSEREADY_CONSTS = {
}

IMPORT_MODULES = ['composeready', 'composeready.checks.bind_mounts', 'composeready.checks.gpu', 'composeready.checks.ports', 'composeready.cli', 'composeready.compose', 'composeready.finding']
IMPORT_CHECK = r"(?<![\w.])(?:composeready)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPOSEREADY_HELP = [
    "# composeready - مكتبة composeready للغة APL",
]

_COMPOSEREADY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _composeready_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPOSEREADY_CONSTS:
        return COMPOSEREADY_CONSTS[word]
    if word in COMPOSEREADY_FUNCS:
        return COMPOSEREADY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPOSEREADY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPOSEREADY_TOKEN.sub(_composeready_replace, text)
