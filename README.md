# مكتبة stac_fastapi_types للغة APL

مكتبة stac_fastapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stac_fastapi`.

## التثبيت

```
عمار مكتبة تحميل stac_fastapi_types
```

أو من داخل مشروعك:

```apl
استورد stac_fastapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stac_fastapi`، فلازم تكون متسطبة:

```
pip install stac-fastapi-types
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 77، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاك_فاستابي_أنواع_إعداد_ابي_سيتينجس` | `stac_fastapi.types.config.ApiSettings` | دالة |
| `ستاك_فاستابي_أنواع_إعداد_ابي_سيتينجس_تشيك_ينكومباتيبل_خيارات` | `stac_fastapi.types.config.ApiSettings.check_incompatible_options` | دالة |
| `ستاك_فاستابي_أنواع_إعداد_سيتينجس` | `stac_fastapi.types.config.Settings` | دالة |
| `ستاك_فاستابي_أنواع_إعداد_سيتينجس_جلب` | `stac_fastapi.types.config.Settings.get` | دالة |
| `ستاك_فاستابي_أنواع_إعداد_سيتينجس_ضبط` | `stac_fastapi.types.config.Settings.set` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_بارس_سينجل_تاريخ` | `stac_fastapi.types.rfc3339.parse_single_date` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_تاريخ_ووقت_إلى_نص` | `stac_fastapi.types.rfc3339.datetime_to_str` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_رفك_3339_نص_إلى_تاريخ_ووقت` | `stac_fastapi.types.rfc3339.rfc3339_str_to_datetime` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_نص_إلى_ينتيرفال` | `stac_fastapi.types.rfc3339.str_to_interval` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_نو_إلى_رفك_3339_نص` | `stac_fastapi.types.rfc3339.now_to_rfc3339_str` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_نو_ين_وتك` | `stac_fastapi.types.rfc3339.now_in_utc` | دالة |
| `ستاك_فاستابي_أنواع_ريكويستس_جلب_أساس_ورل` | `stac_fastapi.types.requests.get_base_url` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_عنصر` | `stac_fastapi.types.stac.Item` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_عنصر_كوليكتيون` | `stac_fastapi.types.stac.ItemCollection` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_كاتالوج` | `stac_fastapi.types.stac.Catalog` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_كوليكتيون` | `stac_fastapi.types.stac.Collection` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_كوليكتيونس` | `stac_fastapi.types.stac.Collections` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_كونفورمانك` | `stac_fastapi.types.stac.Conformance` | دالة |
| `ستاك_فاستابي_أنواع_ستاك_لاندينج_باج` | `stac_fastapi.types.stac.LandingPage` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_API_ريكويست` | `stac_fastapi.types.search.APIRequest` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_API_ريكويست_كوارجس` | `stac_fastapi.types.search.APIRequest.kwargs` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_أساس_سيرتش_بوست_ريكويست` | `stac_fastapi.types.search.BaseSearchPostRequest` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_أساس_سيرتش_جلب_ريكويست` | `stac_fastapi.types.search.BaseSearchGetRequest` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_تاريخ_ووقت_ميكسين` | `stac_fastapi.types.search.DatetimeMixin` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_تاريخ_ووقت_ميكسين_بارس_تاريخ_ووقت` | `stac_fastapi.types.search.DatetimeMixin.parse_datetime` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_كروب` | `stac_fastapi.types.search.crop` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_نص_2_بوكس` | `stac_fastapi.types.search.str2bbox` | دالة |
| `ستاك_فاستابي_أنواع_سيرتش_نص_2_قائمة` | `stac_fastapi.types.search.str2list` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت` | `stac_fastapi.types.core.BaseCoreClient` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_بوست_سيرتش` | `stac_fastapi.types.core.BaseCoreClient.post_search` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_سيرتش` | `stac_fastapi.types.core.BaseCoreClient.get_search` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_عنصر` | `stac_fastapi.types.core.BaseCoreClient.get_item` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_جلب_كوليكتيون` | `stac_fastapi.types.core.BaseCoreClient.get_collection` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_عنصر_كوليكتيون` | `stac_fastapi.types.core.BaseCoreClient.item_collection` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_قائمة_كونفورمانك_كلاسيس` | `stac_fastapi.types.core.BaseCoreClient.list_conformance_classes` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كل_كوليكتيونس` | `stac_fastapi.types.core.BaseCoreClient.all_collections` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كونفورمانك` | `stac_fastapi.types.core.BaseCoreClient.conformance` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_كونفورمانك_كلاسيس` | `stac_fastapi.types.core.BaseCoreClient.conformance_classes` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_لاندينج_باج` | `stac_fastapi.types.core.BaseCoreClient.landing_page` | دالة |
| `ستاك_فاستابي_أنواع_كور_أساس_كور_كلينت_يكستينسيون_هل_ينابليد` | `stac_fastapi.types.core.BaseCoreClient.extension_is_enabled` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت` | `stac_fastapi.types.core.AsyncBaseCoreClient` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_بوست_سيرتش` | `stac_fastapi.types.core.AsyncBaseCoreClient.post_search` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_سيرتش` | `stac_fastapi.types.core.AsyncBaseCoreClient.get_search` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_عنصر` | `stac_fastapi.types.core.AsyncBaseCoreClient.get_item` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_جلب_كوليكتيون` | `stac_fastapi.types.core.AsyncBaseCoreClient.get_collection` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_عنصر_كوليكتيون` | `stac_fastapi.types.core.AsyncBaseCoreClient.item_collection` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كل_كوليكتيونس` | `stac_fastapi.types.core.AsyncBaseCoreClient.all_collections` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كونفورمانك` | `stac_fastapi.types.core.AsyncBaseCoreClient.conformance` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_كونفورمانك_كلاسيس` | `stac_fastapi.types.core.AsyncBaseCoreClient.conformance_classes` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_لاندينج_باج` | `stac_fastapi.types.core.AsyncBaseCoreClient.landing_page` | دالة |
| `ستاك_فاستابي_أنواع_كور_اسينك_أساس_كور_كلينت_يكستينسيون_هل_ينابليد` | `stac_fastapi.types.core.AsyncBaseCoreClient.extension_is_enabled` | دالة |
| `ستاك_فاستابي_أنواع_كور_لاندينج_باج_ميكسين` | `stac_fastapi.types.core.LandingPageMixin` | دالة |
| `ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس` | `stac_fastapi.types.conformance.OAFConformanceClasses` | دالة |
| `ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس` | `stac_fastapi.types.conformance.STACConformanceClasses` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_أساس_لينكس` | `stac_fastapi.types.links.BaseLinks` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_أساس_لينكس_روت` | `stac_fastapi.types.links.BaseLinks.root` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_ريسولف_لينكس` | `stac_fastapi.types.links.resolve_links` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_صفّي_لينكس` | `stac_fastapi.types.links.filter_links` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس` | `stac_fastapi.types.links.ItemLinks` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_إنشاء_لينكس` | `stac_fastapi.types.links.ItemLinks.create_links` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_بارينت` | `stac_fastapi.types.links.ItemLinks.parent` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_سيلف` | `stac_fastapi.types.links.ItemLinks.self` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_عنصر_لينكس_كوليكتيون` | `stac_fastapi.types.links.ItemLinks.collection` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس` | `stac_fastapi.types.links.CollectionLinks` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_إنشاء_لينكس` | `stac_fastapi.types.links.CollectionLinks.create_links` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_بارينت` | `stac_fastapi.types.links.CollectionLinks.parent` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_سيلف` | `stac_fastapi.types.links.CollectionLinks.self` | دالة |
| `ستاك_فاستابي_أنواع_لينكس_كوليكتيون_لينكس_عناصر` | `stac_fastapi.types.links.CollectionLinks.items` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_داتاباس_خطأ` | `stac_fastapi.types.errors.DatabaseError` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_ستاك_ابي_خطأ` | `stac_fastapi.types.errors.StacApiError` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_فوريجن_مفتاح_خطأ` | `stac_fastapi.types.errors.ForeignKeyError` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_كونفليكت_خطأ` | `stac_fastapi.types.errors.ConflictError` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_نوت_فاوند_خطأ` | `stac_fastapi.types.errors.NotFoundError` | دالة |
| `ستاك_فاستابي_أنواع_يرورس_ينفاليد_كويري_باراميتير` | `stac_fastapi.types.errors.InvalidQueryParameter` | دالة |
| `ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون` | `stac_fastapi.types.extension.ApiExtension` | دالة |
| `ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون_جلب_ريكويست_موديل` | `stac_fastapi.types.extension.ApiExtension.get_request_model` | دالة |
| `ستاك_فاستابي_أنواع_يكستينسيون_ابي_يكستينسيون_ريجيستير` | `stac_fastapi.types.extension.ApiExtension.register` | دالة |
| `ستاك_فاستابي_أنواع_رفك_3339_رفك39_باتيرن` | `stac_fastapi.types.rfc3339.RFC33339_PATTERN` | ثابت |
| `ستاك_فاستابي_أنواع_كور_STAC_فيرسيون` | `stac_fastapi.types.core.STAC_VERSION` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_CORE` | `stac_fastapi.types.conformance.OAFConformanceClasses.CORE` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_OPEN_API` | `stac_fastapi.types.conformance.OAFConformanceClasses.OPEN_API` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_OAF_كونفورمانك_كلاسيس_جيوجسون` | `stac_fastapi.types.conformance.OAFConformanceClasses.GEOJSON` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_CORE` | `stac_fastapi.types.conformance.STACConformanceClasses.CORE` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_ITEM_سيرتش` | `stac_fastapi.types.conformance.STACConformanceClasses.ITEM_SEARCH` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_OGC_API_FEAT` | `stac_fastapi.types.conformance.STACConformanceClasses.OGC_API_FEAT` | ثابت |
| `ستاك_فاستابي_أنواع_كونفورمانك_STAC_كونفورمانك_كلاسيس_كوليكتيونس` | `stac_fastapi.types.conformance.STACConformanceClasses.COLLECTIONS` | ثابت |
