"""مولّد تلقائياً — مكتبة envresolve لـ APL.

مكتبة envresolve للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية envresolve، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENVRESOLVE_FUNCS = {
    "ينفريسولف_ابليكاتيون_ريسولفير_سيكريت_ريسولفير": "envresolve.application.resolver.SecretResolver",
    "ينفريسولف_ابليكاتيون_ريسولفير_سيكريت_ريسولفير_ريسولف": "envresolve.application.resolver.SecretResolver.resolve",
    "ينفريسولف_ابليكاتيون_يكسبانديرس_أساس_يكسباندير": "envresolve.application.expanders.BaseExpander",
    "ينفريسولف_ابليكاتيون_يكسبانديرس_أساس_يكسباندير_يكسباند": "envresolve.application.expanders.BaseExpander.expand",
    "ينفريسولف_ابليكاتيون_يكسبانديرس_دوت_ينف_يكسباندير": "envresolve.application.expanders.DotEnvExpander",
    "ينفريسولف_ابليكاتيون_يكسبانديرس_ينف_يكسباندير": "envresolve.application.expanders.EnvExpander",
    "ينفريسولف_ابي_حمّل_ينف": "envresolve.api.load_env",
    "ينفريسولف_ابي_ريجيستير_ازور_كف_بروفيدير": "envresolve.api.register_azure_kv_provider",
    "ينفريسولف_ابي_ريسولف_سيكريت": "envresolve.api.resolve_secret",
    "ينفريسولف_ابي_ريسولف_وس_ينفيرون": "envresolve.api.resolve_os_environ",
    "ينفريسولف_ابي_ضبط_لوجير": "envresolve.api.set_logger",
    "ينفريسولف_ابي_ينف_ريسولفير": "envresolve.api.EnvResolver",
    "ينفريسولف_ابي_ينف_ريسولفير_حمّل_ينف": "envresolve.api.EnvResolver.load_env",
    "ينفريسولف_ابي_ينف_ريسولفير_ريجيستير_ازور_كف_بروفيدير": "envresolve.api.EnvResolver.register_azure_kv_provider",
    "ينفريسولف_ابي_ينف_ريسولفير_ريسولف_سيكريت": "envresolve.api.EnvResolver.resolve_secret",
    "ينفريسولف_ابي_ينف_ريسولفير_ريسولف_وس_ينفيرون": "envresolve.api.EnvResolver.resolve_os_environ",
    "ينفريسولف_ابي_ينف_ريسولفير_ريسولف_ويث_ينف": "envresolve.api.EnvResolver.resolve_with_env",
    "ينفريسولف_بروفيديرس_أساس_سيكريت_بروفيدير": "envresolve.providers.base.SecretProvider",
    "ينفريسولف_بروفيديرس_أساس_سيكريت_بروفيدير_ريسولف": "envresolve.providers.base.SecretProvider.resolve",
    "ينفريسولف_بروفيديرس_ازور_كف_ازور_KV_بروفيدير": "envresolve.providers.azure_kv.AzureKVProvider",
    "ينفريسولف_بروفيديرس_ازور_كف_ازور_KV_بروفيدير_ريسولف": "envresolve.providers.azure_kv.AzureKVProvider.resolve",
    "ينفريسولف_سيرفيسيس_ريفيرينك_بارس_سيكريت_وري": "envresolve.services.reference.parse_secret_uri",
    "ينفريسولف_سيرفيسيس_ريفيرينك_هل_سيكريت_وري": "envresolve.services.reference.is_secret_uri",
    "ينفريسولف_سيرفيسيس_يكسبانسيون_يكسباند_فاريابليس": "envresolve.services.expansion.expand_variables",
    "ينفريسولف_موديلس_بارسيد_URI": "envresolve.models.ParsedURI",
    "ينفريسولف_يكسيبتيونس_URI_بارس_خطأ": "envresolve.exceptions.URIParseError",
    "ينفريسولف_يكسيبتيونس_بروفيدير_ريجيستراتيون_خطأ": "envresolve.exceptions.ProviderRegistrationError",
    "ينفريسولف_يكسيبتيونس_سيركولار_ريفيرينك_خطأ": "envresolve.exceptions.CircularReferenceError",
    "ينفريسولف_يكسيبتيونس_سيكريت_ريسولوتيون_خطأ": "envresolve.exceptions.SecretResolutionError",
    "ينفريسولف_يكسيبتيونس_فاريابل_نوت_فاوند_خطأ": "envresolve.exceptions.VariableNotFoundError",
    "ينفريسولف_يكسيبتيونس_موتوالي_يكسكلوسيف_ارجومينتس_خطأ": "envresolve.exceptions.MutuallyExclusiveArgumentsError",
    "ينفريسولف_يكسيبتيونس_ينف_ريسولف_خطأ": "envresolve.exceptions.EnvResolveError",
    "ينفريسولف_يكسيبتيونس_ينفاليد_فاريابل_اسم_خطأ": "envresolve.exceptions.InvalidVariableNameError",
    "ينفريسولف_يكسيبتيونس_ينفيرونمينت_فاريابل_ريسولوتيون_خطأ": "envresolve.exceptions.EnvironmentVariableResolutionError",
}

ENVRESOLVE_CONSTS = {
    "ينفريسولف_ابليكاتيون_ريسولفير_TYPE_تشيكينج": "envresolve.application.resolver.TYPE_CHECKING",
    "ينفريسولف_ابي_TYPE_تشيكينج": "envresolve.api.TYPE_CHECKING",
    "ينفريسولف_بروفيديرس_ازور_كف_TYPE_تشيكينج": "envresolve.providers.azure_kv.TYPE_CHECKING",
}

IMPORT_MODULES = ['envresolve', 'envresolve.api', 'envresolve.application.expanders', 'envresolve.application.resolver', 'envresolve.exceptions', 'envresolve.models', 'envresolve.providers.azure_kv', 'envresolve.providers.base', 'envresolve.services.expansion', 'envresolve.services.reference']
IMPORT_CHECK = r"(?<![\w.])(?:envresolve)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENVRESOLVE_HELP = [
    "# envresolve - مكتبة envresolve للغة APL",
]

_ENVRESOLVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _envresolve_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENVRESOLVE_CONSTS:
        return ENVRESOLVE_CONSTS[word]
    if word in ENVRESOLVE_FUNCS:
        return ENVRESOLVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENVRESOLVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENVRESOLVE_TOKEN.sub(_envresolve_replace, text)
