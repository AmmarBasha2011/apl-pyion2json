"""مولّد تلقائياً — مكتبة pyion2json لـ APL.

مكتبة pyion2json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyion2json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYION2JSON_FUNCS = {
    "بيون_2_جسون_بيون_2_جسون_يون_إلى_جسون": "pyion2json.pyion2json.ion_to_json",
    "بيون_2_جسون_بيون_2_جسون_يون_كورسور_إلى_جسون": "pyion2json.pyion2json.ion_cursor_to_json",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون": "pyion2json.test_pyion2json.TestPyIonToJson",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_بلوب": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_blob",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_تيميستامب": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_timestamp",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_ديسيمال": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_decimal",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_ستروكت": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_struct",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_سيكسب": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_sexp",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_سيمبول": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_symbol",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_صحيح": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_int",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_قائمة": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_list",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_كلوب": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_clob",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_منطقي": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_bool",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_نص": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_string",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_تيست_يون_نول": "pyion2json.test_pyion2json.TestPyIonToJson.test_ion_null",
    "بيون_2_جسون_تيست_بيون_2_جسون_تيست_بي_يون_إلى_جسون_ضبط_وب_كلاس": "pyion2json.test_pyion2json.TestPyIonToJson.setUpClass",
}

PYION2JSON_CONSTS = {
}

IMPORT_MODULES = ['pyion2json', 'pyion2json.pyion2json', 'pyion2json.test_pyion2json']
IMPORT_CHECK = r"(?<![\w.])(?:pyion2json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYION2JSON_HELP = [
    "# pyion2json - مكتبة pyion2json للغة APL",
]

_PYION2JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyion2json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYION2JSON_CONSTS:
        return PYION2JSON_CONSTS[word]
    if word in PYION2JSON_FUNCS:
        return PYION2JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYION2JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYION2JSON_TOKEN.sub(_pyion2json_replace, text)
