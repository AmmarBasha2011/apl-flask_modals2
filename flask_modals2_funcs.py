"""مولّد تلقائياً — مكتبة flask_modals2 لـ APL.

مكتبة flask_modals2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_modals2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_MODALS2_FUNCS = {
    "فلاسك_مودالس_2_بارتيال_جلب_بارتيال": "flask_modals2.partial.get_partial",
    "فلاسك_مودالس_2_مودال_ريسبونس": "flask_modals2.modal.response",
    "فلاسك_مودالس_2_مودال_ريندير_تيمبلات_مودال": "flask_modals2.modal.render_template_modal",
    "فلاسك_مودالس_2_مودال_كان_تدفق": "flask_modals2.modal.can_stream",
    "فلاسك_مودالس_2_مودال_مودال": "flask_modals2.modal.Modal",
    "فلاسك_مودالس_2_مودال_مودال_حمّل": "flask_modals2.modal.Modal.load",
    "فلاسك_مودالس_2_مودال_مودال_ريجيستير_بلويبرينت": "flask_modals2.modal.Modal.register_blueprint",
    "فلاسك_مودالس_2_مودال_مودال_شو_فلاشيد_ميساجيس": "flask_modals2.modal.Modal.show_flashed_messages",
    "فلاسك_مودالس_2_مودال_مودال_ميساجيس": "flask_modals2.modal.modal_messages",
    "فلاسك_مودالس_2_مودال_مودال_ينيت_اب": "flask_modals2.modal.Modal.init_app",
}

FLASK_MODALS2_CONSTS = {
}

IMPORT_MODULES = ['flask_modals2', 'flask_modals2.modal', 'flask_modals2.partial']
IMPORT_CHECK = r"(?<![\w.])(?:flask_modals2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_MODALS2_HELP = [
    "# flask_modals2 - مكتبة flask_modals2 للغة APL",
]

_FLASK_MODALS2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_modals2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_MODALS2_CONSTS:
        return FLASK_MODALS2_CONSTS[word]
    if word in FLASK_MODALS2_FUNCS:
        return FLASK_MODALS2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_MODALS2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_MODALS2_TOKEN.sub(_flask_modals2_replace, text)
