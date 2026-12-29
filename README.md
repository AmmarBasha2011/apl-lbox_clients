Last updated: 2026-12-05

# مكتبة lbox_clients للغة APL

مكتبة lbox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lbox`.

## التثبيت

```
عمار مكتبة تحميل lbox_clients
```

أو من داخل مشروعك:

```apl
استورد lbox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lbox`، فلازم تكون متسطبة:

```
pip install lbox-clients
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لبوكس_استدعاء_معلومات_استدعاء_معلومات` | `lbox.call_info.call_info` | دالة |
| `لبوكس_استدعاء_معلومات_استدعاء_معلومات_اس_نص` | `lbox.call_info.call_info_as_str` | دالة |
| `لبوكس_استدعاء_معلومات_بيثون_فيرسيون_معلومات` | `lbox.call_info.python_version_info` | دالة |
| `لبوكس_ريكويست_كلينت_ريكويست_كلينت` | `lbox.request_client.RequestClient` | دالة |
| `لبوكس_ريكويست_كلينت_ريكويست_كلينت_يكسيكوت` | `lbox.request_client.RequestClient.execute` | دالة |
| `لبوكس_يكسيبتيونس_MAL_فاليداتيون_خطأ` | `lbox.exceptions.MALValidationError` | دالة |
| `لبوكس_يكسيبتيونس_ابي_حد_خطأ` | `lbox.exceptions.ApiLimitError` | دالة |
| `لبوكس_يكسيبتيونس_اوثوريزاتيون_خطأ` | `lbox.exceptions.AuthorizationError` | دالة |
| `لبوكس_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `lbox.exceptions.AuthenticationError` | دالة |
| `لبوكس_يكسيبتيونس_بروسيسينج_انتظار_مهلة` | `lbox.exceptions.ProcessingWaitTimeout` | دالة |
| `لبوكس_يكسيبتيونس_خطأ_ميساج_فور_ونبارسيد_جرافقل_خطأ` | `lbox.exceptions.error_message_for_unparsed_graphql_error` | دالة |
| `لبوكس_يكسيبتيونس_ريساورك_كريتيون_خطأ` | `lbox.exceptions.ResourceCreationError` | دالة |
| `لبوكس_يكسيبتيونس_ريساورك_كونفليكت` | `lbox.exceptions.ResourceConflict` | دالة |
| `لبوكس_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ` | `lbox.exceptions.ResourceNotFoundError` | دالة |
| `لبوكس_يكسيبتيونس_فاليداتيون_فيليد_خطأ` | `lbox.exceptions.ValidationFailedError` | دالة |
| `لبوكس_يكسيبتيونس_كوستوم_ميتريكس_نوت_سوبورتيد_استثناء` | `lbox.exceptions.CustomMetricsNotSupportedException` | دالة |
| `لبوكس_يكسيبتيونس_كونفيدينك_نوت_سوبورتيد_استثناء` | `lbox.exceptions.ConfidenceNotSupportedException` | دالة |
| `لبوكس_يكسيبتيونس_لابيلبوكس_خطأ` | `lbox.exceptions.LabelboxError` | دالة |
| `لبوكس_يكسيبتيونس_مالفورميد_كويري_استثناء` | `lbox.exceptions.MalformedQueryException` | دالة |
| `لبوكس_يكسيبتيونس_مهلة_خطأ` | `lbox.exceptions.TimeoutError` | دالة |
| `لبوكس_يكسيبتيونس_نيتورك_خطأ` | `lbox.exceptions.NetworkError` | دالة |
| `لبوكس_يكسيبتيونس_وبيراتيون_نوت_الويد_استثناء` | `lbox.exceptions.OperationNotAllowedException` | دالة |
| `لبوكس_يكسيبتيونس_وبيراتيون_نوت_سوبورتيد_استثناء` | `lbox.exceptions.OperationNotSupportedException` | دالة |
| `لبوكس_يكسيبتيونس_ونبروسيسابل_ينتيتي_خطأ` | `lbox.exceptions.UnprocessableEntityError` | دالة |
| `لبوكس_يكسيبتيونس_ويد_خطأ` | `lbox.exceptions.UuidError` | دالة |
| `لبوكس_يكسيبتيونس_ينتيرنال_سيرفير_خطأ` | `lbox.exceptions.InternalServerError` | دالة |
| `لبوكس_يكسيبتيونس_ينفاليد_اتريبوت_خطأ` | `lbox.exceptions.InvalidAttributeError` | دالة |
| `لبوكس_يكسيبتيونس_ينفاليد_كويري_خطأ` | `lbox.exceptions.InvalidQueryError` | دالة |
| `لبوكس_يكسيبتيونس_ينكونسيستينت_ونتولوجي_استثناء` | `lbox.exceptions.InconsistentOntologyException` | دالة |
