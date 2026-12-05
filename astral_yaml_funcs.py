"""مولّد تلقائياً — مكتبة astral_yaml لـ APL.

مكتبة astral_yaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astral_yaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTRAL_YAML_FUNCS = {
    "استرال_يامل_YAML_خطأ": "astral_yaml.YAMLError",
    "استرال_يامل_استرال_يامل_حمّل": "astral_yaml.astral_yaml.load",
    "استرال_يامل_استرال_يامل_حمّل_كل": "astral_yaml.astral_yaml.load_all",
    "استرال_يامل_استرال_يامل_دومبس": "astral_yaml.astral_yaml.dumps",
    "استرال_يامل_استرال_يامل_فرّغ": "astral_yaml.astral_yaml.dump",
    "استرال_يامل_استرال_يامل_لودس": "astral_yaml.astral_yaml.loads",
    "استرال_يامل_استرال_يامل_لودس_كل": "astral_yaml.astral_yaml.loads_all",
    "استرال_يامل_سيرياليزاتيون_بوليسي": "astral_yaml.SerializationPolicy",
}

ASTRAL_YAML_CONSTS = {
}

IMPORT_MODULES = ['astral_yaml', 'astral_yaml.astral_yaml']
IMPORT_CHECK = r"(?<![\w.])(?:astral_yaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTRAL_YAML_HELP = [
    "# astral_yaml - مكتبة astral_yaml للغة APL",
]

_ASTRAL_YAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astral_yaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTRAL_YAML_CONSTS:
        return ASTRAL_YAML_CONSTS[word]
    if word in ASTRAL_YAML_FUNCS:
        return ASTRAL_YAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTRAL_YAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTRAL_YAML_TOKEN.sub(_astral_yaml_replace, text)
