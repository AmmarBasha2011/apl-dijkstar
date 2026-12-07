"""مولّد تلقائياً — مكتبة dijkstar لـ APL.

مكتبة dijkstar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dijkstar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIJKSTAR_FUNCS = {
    "ديجكستار_الجوريثم_جد_مسار": "dijkstar.algorithm.find_path",
    "ديجكستار_الجوريثم_ديبوج_معلومات": "dijkstar.algorithm.DebugInfo",
    "ديجكستار_الجوريثم_ديجكستار_خطأ": "dijkstar.algorithm.DijkstarError",
    "ديجكستار_الجوريثم_سينجل_ساورك_الأقصر_باثس": "dijkstar.algorithm.single_source_shortest_paths",
    "ديجكستار_الجوريثم_مسار_معلومات": "dijkstar.algorithm.PathInfo",
    "ديجكستار_الجوريثم_نو_مسار_خطأ": "dijkstar.algorithm.NoPathError",
    "ديجكستار_الجوريثم_يكستراكت_الأقصر_مسار_فروم_بريديسيسور_قائمة": "dijkstar.algorithm.extract_shortest_path_from_predecessor_list",
    "ديجكستار_جراف_جراف": "dijkstar.graph.Graph",
    "ديجكستار_جراف_جراف_أضف_نود": "dijkstar.graph.Graph.add_node",
    "ديجكستار_جراف_جراف_أضف_يدج": "dijkstar.graph.Graph.add_edge",
    "ديجكستار_جراف_جراف_احذف_نود": "dijkstar.graph.Graph.remove_node",
    "ديجكستار_جراف_جراف_احذف_يدج": "dijkstar.graph.Graph.remove_edge",
    "ديجكستار_جراف_جراف_جلب_بيانات": "dijkstar.graph.Graph.get_data",
    "ديجكستار_جراف_جراف_جلب_نود": "dijkstar.graph.Graph.get_node",
    "ديجكستار_جراف_جراف_جلب_يدج": "dijkstar.graph.Graph.get_edge",
    "ديجكستار_جراف_جراف_جلب_ينكومينج": "dijkstar.graph.Graph.get_incoming",
    "ديجكستار_جراف_جراف_جويس_حمّل": "dijkstar.graph.Graph.guess_load",
    "ديجكستار_جراف_جراف_حمّل": "dijkstar.graph.Graph.load",
    "ديجكستار_جراف_جراف_سوبجراف": "dijkstar.graph.Graph.subgraph",
    "ديجكستار_جراف_جراف_فرّغ": "dijkstar.graph.Graph.dump",
    "ديجكستار_جراف_جراف_مارشال": "dijkstar.graph.Graph.marshal",
    "ديجكستار_جراف_جراف_ونمارشال": "dijkstar.graph.Graph.unmarshal",
}

DIJKSTAR_CONSTS = {
}

IMPORT_MODULES = ['dijkstar', 'dijkstar.algorithm', 'dijkstar.graph']
IMPORT_CHECK = r"(?<![\w.])(?:dijkstar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIJKSTAR_HELP = [
    "# dijkstar - مكتبة dijkstar للغة APL",
]

_DIJKSTAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dijkstar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIJKSTAR_CONSTS:
        return DIJKSTAR_CONSTS[word]
    if word in DIJKSTAR_FUNCS:
        return DIJKSTAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIJKSTAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIJKSTAR_TOKEN.sub(_dijkstar_replace, text)
