"""مولّد تلقائياً — مكتبة stac_fastapi_types لـ APL.

مكتبة stac_fastapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stac_fastapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STAC_FASTAPI_TYPES_FUNCS = {
    "ستاك_فاستابي_أنواع_إعداد_ابي_سيتينجس": "stac_fastapi.types.config.ApiSettings",
    "ستاك_فاستابي_أنواع_إعداد_ابي_سيتينجس_تشيك_ينكومباتيبل_خيارات": "stac_fastapi.types.config.ApiSettings.check_incompatible_options",
    "ستاك_فاستابي_أنواع_إعداد_سيتينجس": "stac_fastapi.types.config.Settings",
    "ستاك_فاستابي_أنواع_إعداد_سيتينجس_جلب": "stac_fastapi.types.config.Settings.get",
    "ستاك_فاستابي_أنواع_إعداد_سيتينجس_ضبط": "stac_fastapi.types.config.Settings.set",
    "ستاك_فاستابي_أنواع_رفك_3339_بارس_سينجل_تاريخ": "stac_fastapi.types.rfc3339.parse_single_date",
    "ستاك_فاستابي_أنواع_رفك_3339_تاريخ_ووقت_إلى_نص": "stac_fastapi.types.rfc3339.datetime_to_str",
    "ستاك_فاستابي_أنواع_رفك_3339_رفك_3339_نص_إلى_تاريخ_ووقت": "stac_fastapi.types.rfc3339.rfc3339_str_to_datetime",
    "ستاك_فاستابي_أنواع_رفك_3339_نص_إلى_ينتيرفال": "stac_fastapi.types.rfc3339.str_to_interval",
    "ستاك_فاستابي_أنواع_رفك_3339_نو_إلى_رفك_3339_نص": "stac_fastapi.types.rfc3339.now_to_rfc3339_str",
    "ستاك_فاستابي_أنواع_رفك_3339_نو_ين_وتك": "stac_fastapi.types.rfc3339.now_in_utc",
    "ستاك_فاستابي_أنواع_ريكويستس_جلب_أساس_ورل": "stac_fastapi.types.requests.get_base_url",
    "ستاك_فاستابي_أنواع_ستاك_عنصر": "stac_fastapi.types.stac.Item",
    "ستاك_فاستابي_أنواع_ستاك_عنصر_كوليكتيون": "stac_fastapi.types.stac.ItemCollection",
    "ستاك_فاستابي_أنواع_ستاك_كاتالوج": "stac_fastapi.types.stac.Catalog",
    "ستاك_فاستابي_أنواع_ستاك_كوليكتيون": "stac_fastapi.types.stac.Collection",
    "ستاك_فاستابي_أنواع_ستاك_كوليكتيونس": "stac_fastapi.types.stac.Collections",
    "ستاك_فاستابي_أنواع_ستاك_كونفورمانك": "stac_fastapi.types.stac.Conformance",
    "ستاك_فاستابي_أنواع_ستاك_لاندينج_باج": "stac_fastapi.types.stac.LandingPage",
    "ستاك_فاستابي_أنواع_سيرتش_API_ريكويست": "stac_fastapi.types.search.APIRequest",
    "ستاك_فاستابي_أنواع_سيرتش_API_ريكويست_كوارجس": "stac_fastapi.types.search.APIRequest.kwargs",
    "ستاك_فاستابي_أنواع_سيرتش_أساس_سيرتش_بوست_ريكويست": "stac_fastapi.types.search.BaseSearchPostRequest",
    "ستاك_فاستابي_أنواع_سيرتش_أساس_سيرتش_جلب_ريكويست": "stac_fastapi.types.search.BaseSearchGetRequest",
    "ستاك_فاستابي_أنواع_سيرتش_تاريخ_ووقت_ميكسين": "stac_fastapi.types.search.DatetimeMixin",
    "ستاك_فاستابي_أنواع_سيرتش_تاريخ_ووقت_ميكسين_بارس_تاريخ_ووقت": "stac_fastapi.types.search.DatetimeMixin.parse_datetime",
    "ستاك_فاستابي_أنواع_سيرتش_كروب": "stac_fastapi.types.search.crop",
    "ستاك_فاستابي_أنواع_سيرتش_نص_2_بوكس": "stac_fastapi.types.search.str2bbox",
    "ستاك_فاستابي_أنواع_سيرتش_نص_2_قائمة": "stac_fastapi.types.search.str2list",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت": "stac_fastapi.types.core.BaseCoreClient",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_بوست_سيرتش": "stac_fastapi.types.core.BaseCoreClient.post_search",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_سيرتش": "stac_fastapi.types.core.BaseCoreClient.get_search",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_عنصر": "stac_fastapi.types.core.BaseCoreClient.get_item",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_كوليكتيون": "stac_fastapi.types.core.BaseCoreClient.get_collection",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_عنصر_كوليكتيون": "stac_fastapi.types.core.BaseCoreClient.item_collection",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_قائمة_كونفورمانك_كلاسيس": "stac_fastapi.types.core.BaseCoreClient.list_conformance_classes",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كل_كوليكتيونس": "stac_fastapi.types.core.BaseCoreClient.all_collections",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كونفورمانك": "stac_fastapi.types.core.BaseCoreClient.conformance",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كونفورمانك_كلاسيس": "stac_fastapi.types.core.BaseCoreClient.conformance_classes",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_لاندينج_باج": "stac_fastapi.types.core.BaseCoreClient.landing_page",
    "ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_يكستينسيون_هل_ينابليد": "stac_fastapi.types.core.BaseCoreClient.extension_is_enabled",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت": "stac_fastapi.types.core.AsyncBaseCoreClient",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_بوست_سيرتش": "stac_fastapi.types.core.AsyncBaseCoreClient.post_search",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_سيرتش": "stac_fastapi.types.core.AsyncBaseCoreClient.get_search",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_عنصر": "stac_fastapi.types.core.AsyncBaseCoreClient.get_item",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_كوليكتيون": "stac_fastapi.types.core.AsyncBaseCoreClient.get_collection",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_عنصر_كوليكتيون": "stac_fastapi.types.core.AsyncBaseCoreClient.item_collection",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كل_كوليكتيونس": "stac_fastapi.types.core.AsyncBaseCoreClient.all_collections",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كونفورمانك": "stac_fastapi.types.core.AsyncBaseCoreClient.conformance",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كونفورمانك_كلاسيس": "stac_fastapi.types.core.AsyncBaseCoreClient.conformance_classes",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_لاندينج_باج": "stac_fastapi.types.core.AsyncBaseCoreClient.landing_page",
    "ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_يكستينسيون_هل_ينابليد": "stac_fastapi.types.core.AsyncBaseCoreClient.extension_is_enabled",
    "ستاك_فاستابي_أنواع_كور_لاندينج_باج_ميكسين": "stac_fastapi.types.core.LandingPageMixin",
    "ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس": "stac_fastapi.types.conformance.OAFConformanceClasses",
    "ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس": "stac_fastapi.types.conformance.STACConformanceClasses",
    "ستاك_فاستابي_أنواع_لينكس_أساس_لينكس": "stac_fastapi.types.links.BaseLinks",
    "ستاك_فاستابي_أنواع_لينكس_أساس_لينكس_روت": "stac_fastapi.types.links.BaseLinks.root",
    "ستاك_فاستابي_أنواع_لينكس_ريسولف_لينكس": "stac_fastapi.types.links.resolve_links",
    "ستاك_فاستابي_أنواع_لينكس_صفّي_لينكس": "stac_fastapi.types.links.filter_links",
    "ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس": "stac_fastapi.types.links.ItemLinks",
    "ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_إنشاء_لينكس": "stac_fastapi.types.links.ItemLinks.create_links",
    "ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_بارينت": "stac_fastapi.types.links.ItemLinks.parent",
    "ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_سيلف": "stac_fastapi.types.links.ItemLinks.self",
    "ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_كوليكتيون": "stac_fastapi.types.links.ItemLinks.collection",
    "ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس": "stac_fastapi.types.links.CollectionLinks",
    "ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_إنشاء_لينكس": "stac_fastapi.types.links.CollectionLinks.create_links",
    "ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_بارينت": "stac_fastapi.types.links.CollectionLinks.parent",
    "ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_سيلف": "stac_fastapi.types.links.CollectionLinks.self",
    "ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_عناصر": "stac_fastapi.types.links.CollectionLinks.items",
    "ستاك_فاستابي_أنواع_يرورس_داتاباس_خطأ": "stac_fastapi.types.errors.DatabaseError",
    "ستاك_فاستابي_أنواع_يرورس_ستاك_ابي_خطأ": "stac_fastapi.types.errors.StacApiError",
    "ستاك_فاستابي_أنواع_يرورس_فوريجن_مفتاح_خطأ": "stac_fastapi.types.errors.ForeignKeyError",
    "ستاك_فاستابي_أنواع_يرورس_كونفليكت_خطأ": "stac_fastapi.types.errors.ConflictError",
    "ستاك_فاستابي_أنواع_يرورس_نوت_فاوند_خطأ": "stac_fastapi.types.errors.NotFoundError",
    "ستاك_فاستابي_أنواع_يرورس_ينفاليد_كويري_باراميتير": "stac_fastapi.types.errors.InvalidQueryParameter",
    "ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون": "stac_fastapi.types.extension.ApiExtension",
    "ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون_جلب_ريكويست_موديل": "stac_fastapi.types.extension.ApiExtension.get_request_model",
    "ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون_ريجيستير": "stac_fastapi.types.extension.ApiExtension.register",
}

STAC_FASTAPI_TYPES_CONSTS = {
    "ستاك_فاستابي_أنواع_رفك_3339_رفك39_باتيرن": "stac_fastapi.types.rfc3339.RFC33339_PATTERN",
    "ستاك_فاستابي_أنواع_كور_STAC_فيرسيون": "stac_fastapi.types.core.STAC_VERSION",
    "ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_CORE": "stac_fastapi.types.conformance.OAFConformanceClasses.CORE",
    "ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_OPEN_API": "stac_fastapi.types.conformance.OAFConformanceClasses.OPEN_API",
    "ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_جيوجسون": "stac_fastapi.types.conformance.OAFConformanceClasses.GEOJSON",
    "ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_CORE": "stac_fastapi.types.conformance.STACConformanceClasses.CORE",
    "ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_ITEM_سيرتش": "stac_fastapi.types.conformance.STACConformanceClasses.ITEM_SEARCH",
    "ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_OGC_API_FEAT": "stac_fastapi.types.conformance.STACConformanceClasses.OGC_API_FEAT",
    "ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_كوليكتيونس": "stac_fastapi.types.conformance.STACConformanceClasses.COLLECTIONS",
}

IMPORT_MODULES = ['stac_fastapi', 'stac_fastapi.types.config', 'stac_fastapi.types.conformance', 'stac_fastapi.types.core', 'stac_fastapi.types.errors', 'stac_fastapi.types.extension', 'stac_fastapi.types.links', 'stac_fastapi.types.requests', 'stac_fastapi.types.rfc3339', 'stac_fastapi.types.search', 'stac_fastapi.types.stac']
IMPORT_CHECK = r"(?<![\w.])(?:stac_fastapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STAC_FASTAPI_TYPES_HELP = [
    "# stac_fastapi_types - مكتبة stac_fastapi للغة APL",
]

_STAC_FASTAPI_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stac_fastapi_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STAC_FASTAPI_TYPES_CONSTS:
        return STAC_FASTAPI_TYPES_CONSTS[word]
    if word in STAC_FASTAPI_TYPES_FUNCS:
        return STAC_FASTAPI_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STAC_FASTAPI_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STAC_FASTAPI_TYPES_TOKEN.sub(_stac_fastapi_types_replace, text)
