Last updated: 2026-12-06

# مكتبة envresolve للغة APL

مكتبة envresolve للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `envresolve`.

## التثبيت

```
عمار مكتبة تحميل envresolve
```

أو من داخل مشروعك:

```apl
استورد envresolve
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `envresolve`، فلازم تكون متسطبة:

```
pip install envresolve
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 34، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفريسولف_ابليكاتيون_ريسولفير_سيكريت_ريسولفير` | `envresolve.application.resolver.SecretResolver` | دالة |
| `ينفريسولف_ابليكاتيون_ريسولفير_سيكريت_ريسولفير_ريسولف` | `envresolve.application.resolver.SecretResolver.resolve` | دالة |
| `ينفريسولف_ابليكاتيون_يكسبانديرس_أساس_يكسباندير` | `envresolve.application.expanders.BaseExpander` | دالة |
| `ينفريسولف_ابليكاتيون_يكسبانديرس_أساس_يكسباندير_يكسباند` | `envresolve.application.expanders.BaseExpander.expand` | دالة |
| `ينفريسولف_ابليكاتيون_يكسبانديرس_دوت_ينف_يكسباندير` | `envresolve.application.expanders.DotEnvExpander` | دالة |
| `ينفريسولف_ابليكاتيون_يكسبانديرس_ينف_يكسباندير` | `envresolve.application.expanders.EnvExpander` | دالة |
| `ينفريسولف_ابي_حمّل_ينف` | `envresolve.api.load_env` | دالة |
| `ينفريسولف_ابي_ريجيستير_ازور_كف_بروفيدير` | `envresolve.api.register_azure_kv_provider` | دالة |
| `ينفريسولف_ابي_ريسولف_سيكريت` | `envresolve.api.resolve_secret` | دالة |
| `ينفريسولف_ابي_ريسولف_وس_ينفيرون` | `envresolve.api.resolve_os_environ` | دالة |
| `ينفريسولف_ابي_ضبط_لوجير` | `envresolve.api.set_logger` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير` | `envresolve.api.EnvResolver` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير_حمّل_ينف` | `envresolve.api.EnvResolver.load_env` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير_ريجيستير_ازور_كف_بروفيدير` | `envresolve.api.EnvResolver.register_azure_kv_provider` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير_ريسولف_سيكريت` | `envresolve.api.EnvResolver.resolve_secret` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير_ريسولف_وس_ينفيرون` | `envresolve.api.EnvResolver.resolve_os_environ` | دالة |
| `ينفريسولف_ابي_ينف_ريسولفير_ريسولف_ويث_ينف` | `envresolve.api.EnvResolver.resolve_with_env` | دالة |
| `ينفريسولف_بروفيديرس_أساس_سيكريت_بروفيدير` | `envresolve.providers.base.SecretProvider` | دالة |
| `ينفريسولف_بروفيديرس_أساس_سيكريت_بروفيدير_ريسولف` | `envresolve.providers.base.SecretProvider.resolve` | دالة |
| `ينفريسولف_بروفيديرس_ازور_كف_ازور_KV_بروفيدير` | `envresolve.providers.azure_kv.AzureKVProvider` | دالة |
| `ينفريسولف_بروفيديرس_ازور_كف_ازور_KV_بروفيدير_ريسولف` | `envresolve.providers.azure_kv.AzureKVProvider.resolve` | دالة |
| `ينفريسولف_سيرفيسيس_ريفيرينك_بارس_سيكريت_وري` | `envresolve.services.reference.parse_secret_uri` | دالة |
| `ينفريسولف_سيرفيسيس_ريفيرينك_هل_سيكريت_وري` | `envresolve.services.reference.is_secret_uri` | دالة |
| `ينفريسولف_سيرفيسيس_يكسبانسيون_يكسباند_فاريابليس` | `envresolve.services.expansion.expand_variables` | دالة |
| `ينفريسولف_موديلس_بارسيد_URI` | `envresolve.models.ParsedURI` | دالة |
| `ينفريسولف_يكسيبتيونس_URI_بارس_خطأ` | `envresolve.exceptions.URIParseError` | دالة |
| `ينفريسولف_يكسيبتيونس_بروفيدير_ريجيستراتيون_خطأ` | `envresolve.exceptions.ProviderRegistrationError` | دالة |
| `ينفريسولف_يكسيبتيونس_سيركولار_ريفيرينك_خطأ` | `envresolve.exceptions.CircularReferenceError` | دالة |
| `ينفريسولف_يكسيبتيونس_سيكريت_ريسولوتيون_خطأ` | `envresolve.exceptions.SecretResolutionError` | دالة |
| `ينفريسولف_يكسيبتيونس_فاريابل_نوت_فاوند_خطأ` | `envresolve.exceptions.VariableNotFoundError` | دالة |
| `ينفريسولف_يكسيبتيونس_موتوالي_يكسكلوسيف_ارجومينتس_خطأ` | `envresolve.exceptions.MutuallyExclusiveArgumentsError` | دالة |
| `ينفريسولف_يكسيبتيونس_ينف_ريسولف_خطأ` | `envresolve.exceptions.EnvResolveError` | دالة |
| `ينفريسولف_يكسيبتيونس_ينفاليد_فاريابل_اسم_خطأ` | `envresolve.exceptions.InvalidVariableNameError` | دالة |
| `ينفريسولف_يكسيبتيونس_ينفيرونمينت_فاريابل_ريسولوتيون_خطأ` | `envresolve.exceptions.EnvironmentVariableResolutionError` | دالة |
| `ينفريسولف_ابليكاتيون_ريسولفير_TYPE_تشيكينج` | `envresolve.application.resolver.TYPE_CHECKING` | ثابت |
| `ينفريسولف_ابي_TYPE_تشيكينج` | `envresolve.api.TYPE_CHECKING` | ثابت |
| `ينفريسولف_بروفيديرس_ازور_كف_TYPE_تشيكينج` | `envresolve.providers.azure_kv.TYPE_CHECKING` | ثابت |
