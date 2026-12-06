"""مولّد تلقائياً — مكتبة otio_fcpx_xml_adapter لـ APL.

مكتبة otio_fcpx_xml_adapter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية otio_fcpx_xml_adapter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OTIO_FCPX_XML_ADAPTER_FUNCS = {
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_إلى_راتيونال_وقت": "otio_fcpx_xml_adapter.fcpx_xml.to_rational_time",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_اقرأ_فروم_نص": "otio_fcpx_xml_adapter.fcpx_xml.read_from_string",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_اكتب_إلى_نص": "otio_fcpx_xml_adapter.fcpx_xml.write_to_string",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فروم_راتيونال_وقت": "otio_fcpx_xml_adapter.fcpx_xml.from_rational_time",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فكبكس_كسمل": "otio_fcpx_xml_adapter.fcpx_xml.FcpxXml",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فكبكس_كسمل_إلى_وتيو": "otio_fcpx_xml_adapter.fcpx_xml.FcpxXml.to_otio",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فكبكس_وتيو": "otio_fcpx_xml_adapter.fcpx_xml.FcpxOtio",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فكبكس_وتيو_إلى_كسمل": "otio_fcpx_xml_adapter.fcpx_xml.FcpxOtio.to_xml",
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_فورمات_اسم": "otio_fcpx_xml_adapter.fcpx_xml.format_name",
}

OTIO_FCPX_XML_ADAPTER_CONSTS = {
    "وتيو_فكبكس_كسمل_ادابتير_فكبكس_كسمل_META_ناميسباك": "otio_fcpx_xml_adapter.fcpx_xml.META_NAMESPACE",
}

IMPORT_MODULES = ['otio_fcpx_xml_adapter', 'otio_fcpx_xml_adapter.fcpx_xml']
IMPORT_CHECK = r"(?<![\w.])(?:otio_fcpx_xml_adapter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OTIO_FCPX_XML_ADAPTER_HELP = [
    "# otio_fcpx_xml_adapter - مكتبة otio_fcpx_xml_adapter للغة APL",
]

_OTIO_FCPX_XML_ADAPTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _otio_fcpx_xml_adapter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OTIO_FCPX_XML_ADAPTER_CONSTS:
        return OTIO_FCPX_XML_ADAPTER_CONSTS[word]
    if word in OTIO_FCPX_XML_ADAPTER_FUNCS:
        return OTIO_FCPX_XML_ADAPTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OTIO_FCPX_XML_ADAPTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OTIO_FCPX_XML_ADAPTER_TOKEN.sub(_otio_fcpx_xml_adapter_replace, text)
