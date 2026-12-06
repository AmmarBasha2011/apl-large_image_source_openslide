"""مولّد تلقائياً — مكتبة large_image_source_openslide لـ APL.

مكتبة large_image_source_openslide للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_openslide، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_OPENSLIDE_FUNCS = {
    "لارج_يماج_ساورك_وبينسليد_افتح": "large_image_source_openslide.open",
    "لارج_يماج_ساورك_وبينسليد_كان_اقرأ": "large_image_source_openslide.canRead",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك": "large_image_source_openslide.OpenslideFileTileSource",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك_جلب_اسوسياتيد_يماجيس_قائمة": "large_image_source_openslide.OpenslideFileTileSource.getAssociatedImagesList",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك_جلب_بريفيريد_ليفيل": "large_image_source_openslide.OpenslideFileTileSource.getPreferredLevel",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك_جلب_تيل": "large_image_source_openslide.OpenslideFileTileSource.getTile",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك_جلب_ناتيف_ماجنيفيكاتيون": "large_image_source_openslide.OpenslideFileTileSource.getNativeMagnification",
    "لارج_يماج_ساورك_وبينسليد_وبينسليد_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_openslide.OpenslideFileTileSource.getInternalMetadata",
}

LARGE_IMAGE_SOURCE_OPENSLIDE_CONSTS = {
    "لارج_يماج_ساورك_وبينسليد_TILE_فورمات_PIL": "large_image_source_openslide.TILE_FORMAT_PIL",
}

IMPORT_MODULES = ['large_image_source_openslide']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_openslide)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_OPENSLIDE_HELP = [
    "# large_image_source_openslide - مكتبة large_image_source_openslide للغة APL",
]

_LARGE_IMAGE_SOURCE_OPENSLIDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_openslide_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_OPENSLIDE_CONSTS:
        return LARGE_IMAGE_SOURCE_OPENSLIDE_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_OPENSLIDE_FUNCS:
        return LARGE_IMAGE_SOURCE_OPENSLIDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_OPENSLIDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_OPENSLIDE_TOKEN.sub(_large_image_source_openslide_replace, text)
