Last updated: 2026-12-24

# مكتبة zerobit للغة APL

مكتبة zerobit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zerobit`.

## التثبيت

```
عمار مكتبة تحميل zerobit
```

أو من داخل مشروعك:

```apl
استورد zerobit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zerobit`، فلازم تكون متسطبة:

```
pip install 0bit-0gate
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 29، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زيروبيت_جات_أنواع_إنشاء_سيسيون_بارامس` | `zerobit.gate.types.CreateSessionParams` | دالة |
| `زيروبيت_جات_أنواع_سيسيون` | `zerobit.gate.types.Session` | دالة |
| `زيروبيت_جات_أنواع_سيسيون_ويث_كلينت_سيكريت` | `zerobit.gate.types.SessionWithClientSecret` | دالة |
| `زيروبيت_جات_أنواع_ويبهوك_يفينت` | `zerobit.gate.types.WebhookEvent` | دالة |
| `زيروبيت_جات_أنواع_يمبيد_بوتستراب_بارامس` | `zerobit.gate.types.EmbedBootstrapParams` | دالة |
| `زيروبيت_جات_أنواع_يمبيد_بوتستراب_ريسبونس` | `zerobit.gate.types.EmbedBootstrapResponse` | دالة |
| `زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك` | `zerobit.gate.resources.SessionsResource` | دالة |
| `زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_إنشاء` | `zerobit.gate.resources.SessionsResource.create` | دالة |
| `زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_ريتريف` | `zerobit.gate.resources.SessionsResource.retrieve` | دالة |
| `زيروبيت_جات_ريساورسيس_سيسيونس_ريساورك_كانسيل` | `zerobit.gate.resources.SessionsResource.cancel` | دالة |
| `زيروبيت_جات_ريساورسيس_يمبيد_ريساورك` | `zerobit.gate.resources.EmbedResource` | دالة |
| `زيروبيت_جات_ريساورسيس_يمبيد_ريساورك_بوتستراب` | `zerobit.gate.resources.EmbedResource.bootstrap` | دالة |
| `زيروبيت_جات_كلينت_جات_كلينت` | `zerobit.gate.client.GateClient` | دالة |
| `زيروبيت_جات_ويبهوكس_ويبهوكس_ريساورك` | `zerobit.gate.webhooks.WebhooksResource` | دالة |
| `زيروبيت_جات_ويبهوكس_ويبهوكس_ريساورك_كونستروكت_يفينت` | `zerobit.gate.webhooks.WebhooksResource.construct_event` | دالة |
| `زيروبيت_جات_يرورس_API_خطأ` | `zerobit.gate.errors.APIError` | دالة |
| `زيروبيت_جات_يرورس_API_كونيكتيون_خطأ` | `zerobit.gate.errors.APIConnectionError` | دالة |
| `زيروبيت_جات_يرورس_اوثينتيكاتيون_خطأ` | `zerobit.gate.errors.AuthenticationError` | دالة |
| `زيروبيت_جات_يرورس_بويلد_خطأ_فروم_ريسبونس` | `zerobit.gate.errors.build_error_from_response` | دالة |
| `زيروبيت_جات_يرورس_بيرميسيون_خطأ` | `zerobit.gate.errors.PermissionError` | دالة |
| `زيروبيت_جات_يرورس_جات_خطأ` | `zerobit.gate.errors.GateError` | دالة |
| `زيروبيت_جات_يرورس_معدل_حد_خطأ` | `zerobit.gate.errors.RateLimitError` | دالة |
| `زيروبيت_جات_يرورس_مهلة_خطأ` | `zerobit.gate.errors.TimeoutError` | دالة |
| `زيروبيت_جات_يرورس_ويبهوك_سيجناتور_خطأ` | `zerobit.gate.errors.WebhookSignatureError` | دالة |
| `زيروبيت_جات_يرورس_يديمبوتينسي_خطأ` | `zerobit.gate.errors.IdempotencyError` | دالة |
| `زيروبيت_جات_يرورس_ينفاليد_ريكويست_خطأ` | `zerobit.gate.errors.InvalidRequestError` | دالة |
| `زيروبيت_جات_ينتيجراتيونس_دجانجو_كونستروكت_يفينت_فروم_ريكويست` | `zerobit.gate.integrations.django.construct_event_from_request` | دالة |
| `زيروبيت_جات_ينتيجراتيونس_فاستابي_كونستروكت_يفينت_فروم_ريكويست` | `zerobit.gate.integrations.fastapi.construct_event_from_request` | دالة |
| `زيروبيت_جات_ينتيجراتيونس_فلاسك_كونستروكت_يفينت_فروم_ريكويست` | `zerobit.gate.integrations.flask.construct_event_from_request` | دالة |
| `زيروبيت_جات_ينتيجراتيونس_دجانجو_TYPE_تشيكينج` | `zerobit.gate.integrations.django.TYPE_CHECKING` | ثابت |
| `زيروبيت_جات_ينتيجراتيونس_فاستابي_TYPE_تشيكينج` | `zerobit.gate.integrations.fastapi.TYPE_CHECKING` | ثابت |
| `زيروبيت_جات_ينتيجراتيونس_فلاسك_TYPE_تشيكينج` | `zerobit.gate.integrations.flask.TYPE_CHECKING` | ثابت |
