"""مولّد تلقائياً — مكتبة jenchad_guard لـ APL.

مكتبة vibe_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vibe_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JENCHAD_GUARD_FUNCS = {
    "فيب_تولس_برومبتجيت_تشيك_ريبو": "vibe_tools.promptgit.check_repo",
    "فيب_تولس_برومبتجيت_ريسولف_ريف": "vibe_tools.promptgit.resolve_ref",
    "فيب_تولس_برومبتجيت_ساف_جسون": "vibe_tools.promptgit.save_json",
    "فيب_تولس_برومبتجيت_ساف_حمّل_جسون": "vibe_tools.promptgit.safe_load_json",
    "فيب_تولس_برومبتجيت_شورت_هاش": "vibe_tools.promptgit.short_hash",
    "فيب_تولس_برومبتجيت_نو_تس": "vibe_tools.promptgit.now_ts",
    "فيب_تولس_فيبيتشيك_حمّل_إعداد": "vibe_tools.vibecheck.load_config",
    "فيب_تولس_فيبيتشيك_سكان_إعداد": "vibe_tools.vibecheck.ScanConfig",
    "فيب_تولس_فيبيتشيك_سكان_دوبليكات_فونكتيونس": "vibe_tools.vibecheck.scan_duplicate_functions",
    "فيب_تولس_فيبيتشيك_شغّل_تشيك": "vibe_tools.vibecheck.run_check",
    "فيب_تولس_فيبيتشيك_ماك_كونسول": "vibe_tools.vibecheck.make_console",
    "فيب_تولس_كلي_برومبتجيت_ينتري": "vibe_tools.cli.promptgit_entry",
    "فيب_تولس_كلي_فيبيتشيك_ينتري": "vibe_tools.cli.vibecheck_entry",
    "فيب_تولس_هوك_افتراضي_هوكس_دير": "vibe_tools.hook.default_hooks_dir",
    "فيب_تولس_هوك_جلب_جلوبال_هوكس_دير": "vibe_tools.hook.get_global_hooks_dir",
    "فيب_تولس_هوك_ضبط_جلوبال_هوكس_دير": "vibe_tools.hook.set_global_hooks_dir",
    "فيب_تولس_هوك_ونسيت_جلوبال_هوكس_دير": "vibe_tools.hook.unset_global_hooks_dir",
}

JENCHAD_GUARD_CONSTS = {
    "فيب_تولس_فيبيتشيك_IS_TTY": "vibe_tools.vibecheck.IS_TTY",
    "فيب_تولس_كلي_APP_NAME": "vibe_tools.cli.APP_NAME",
    "فيب_تولس_كلي_APP_فيرسيون": "vibe_tools.cli.APP_VERSION",
    "فيب_تولس_كلي_CLI_NAME": "vibe_tools.cli.CLI_NAME",
    "فيب_تولس_هوك_HOOK_تيمبلات": "vibe_tools.hook.HOOK_TEMPLATE",
    "فيب_تولس_هوك_HOOK_ماركير": "vibe_tools.hook.HOOK_MARKER",
}

IMPORT_MODULES = ['vibe_tools', 'vibe_tools.cli', 'vibe_tools.hook', 'vibe_tools.promptgit', 'vibe_tools.vibecheck']
IMPORT_CHECK = r"(?<![\w.])(?:vibe_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JENCHAD_GUARD_HELP = [
    "# jenchad_guard - مكتبة vibe_tools للغة APL",
]

_JENCHAD_GUARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jenchad_guard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JENCHAD_GUARD_CONSTS:
        return JENCHAD_GUARD_CONSTS[word]
    if word in JENCHAD_GUARD_FUNCS:
        return JENCHAD_GUARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JENCHAD_GUARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JENCHAD_GUARD_TOKEN.sub(_jenchad_guard_replace, text)
