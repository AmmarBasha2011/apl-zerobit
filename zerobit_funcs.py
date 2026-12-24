"""مولّد تلقائياً — مكتبة zerobit لـ APL.

مكتبة zerobit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zerobit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZEROBIT_FUNCS = {
    "زيروبيت_جات_أنواع_إنشاء_سيسيون_بارامس": "zerobit.gate.types.CreateSessionParams",
    "زيروبيت_جات_أنواع_سيسيون": "zerobit.gate.types.Session",
    "زيروبيت_جات_أنواع_سيسيون_ويث_كلينت_سيكريت": "zerobit.gate.types.SessionWithClientSecret",
    "زيروبيت_جات_أنواع_ويبهوك_يفينت": "zerobit.gate.types.WebhookEvent",
    "زيروبيت_جات_أنواع_يمبيد_بوتستراب_بارامس": "zerobit.gate.types.EmbedBootstrapParams",
    "زيروبيت_جات_أنواع_يمبيد_بوتستراب_ريسبونس": "zerobit.gate.types.EmbedBootstrapResponse",
    "زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك": "zerobit.gate.resources.SessionsResource",
    "زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_إنشاء": "zerobit.gate.resources.SessionsResource.create",
    "زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_ريتريف": "zerobit.gate.resources.SessionsResource.retrieve",
    "زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_كانسيل": "zerobit.gate.resources.SessionsResource.cancel",
    "زيروبيت_جات_ريساورسيس_يمبيد_ريساورك": "zerobit.gate.resources.EmbedResource",
    "زيروبيت_جات_ريساورسيس_يمبيد_ريساورك_بوتستراب": "zerobit.gate.resources.EmbedResource.bootstrap",
    "زيروبيت_جات_كلينت_جات_كلينت": "zerobit.gate.client.GateClient",
    "زيروبيت_جات_ويبهوكس_ويبهوكس_ريساورك": "zerobit.gate.webhooks.WebhooksResource",
    "زيروبيت_جات_ويبهوكس_ويبهوكس_ريساورك_كونستروكت_يفينت": "zerobit.gate.webhooks.WebhooksResource.construct_event",
    "زيروبيت_جات_يرورس_API_خطأ": "zerobit.gate.errors.APIError",
    "زيروبيت_جات_يرورس_API_كونيكتيون_خطأ": "zerobit.gate.errors.APIConnectionError",
    "زيروبيت_جات_يرورس_اوثينتيكاتيون_خطأ": "zerobit.gate.errors.AuthenticationError",
    "زيروبيت_جات_يرورس_بويلد_خطأ_فروم_ريسبونس": "zerobit.gate.errors.build_error_from_response",
    "زيروبيت_جات_يرورس_بيرميسيون_خطأ": "zerobit.gate.errors.PermissionError",
    "زيروبيت_جات_يرورس_جات_خطأ": "zerobit.gate.errors.GateError",
    "زيروبيت_جات_يرورس_معدل_حد_خطأ": "zerobit.gate.errors.RateLimitError",
    "زيروبيت_جات_يرورس_مهلة_خطأ": "zerobit.gate.errors.TimeoutError",
    "زيروبيت_جات_يرورس_ويبهوك_سيجناتور_خطأ": "zerobit.gate.errors.WebhookSignatureError",
    "زيروبيت_جات_يرورس_يديمبوتينسي_خطأ": "zerobit.gate.errors.IdempotencyError",
    "زيروبيت_جات_يرورس_ينفاليد_ريكويست_خطأ": "zerobit.gate.errors.InvalidRequestError",
    "زيروبيت_جات_ينتيجراتيونس_دجانجو_كونستروكت_يفينت_فروم_ريكويست": "zerobit.gate.integrations.django.construct_event_from_request",
    "زيروبيت_جات_ينتيجراتيونس_فاستابي_كونستروكت_يفينت_فروم_ريكويست": "zerobit.gate.integrations.fastapi.construct_event_from_request",
    "زيروبيت_جات_ينتيجراتيونس_فلاسك_كونستروكت_يفينت_فروم_ريكويست": "zerobit.gate.integrations.flask.construct_event_from_request",
}

ZEROBIT_CONSTS = {
    "زيروبيت_جات_ينتيجراتيونس_دجانجو_TYPE_تشيكينج": "zerobit.gate.integrations.django.TYPE_CHECKING",
    "زيروبيت_جات_ينتيجراتيونس_فاستابي_TYPE_تشيكينج": "zerobit.gate.integrations.fastapi.TYPE_CHECKING",
    "زيروبيت_جات_ينتيجراتيونس_فلاسك_TYPE_تشيكينج": "zerobit.gate.integrations.flask.TYPE_CHECKING",
}

IMPORT_MODULES = ['zerobit', 'zerobit.gate.client', 'zerobit.gate.errors', 'zerobit.gate.integrations.django', 'zerobit.gate.integrations.fastapi', 'zerobit.gate.integrations.flask', 'zerobit.gate.resources', 'zerobit.gate.types', 'zerobit.gate.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:zerobit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZEROBIT_HELP = [
    "# zerobit - مكتبة zerobit للغة APL",
]

_ZEROBIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zerobit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZEROBIT_CONSTS:
        return ZEROBIT_CONSTS[word]
    if word in ZEROBIT_FUNCS:
        return ZEROBIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZEROBIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZEROBIT_TOKEN.sub(_zerobit_replace, text)
