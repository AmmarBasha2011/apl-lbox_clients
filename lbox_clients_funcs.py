"""مولّد تلقائياً — مكتبة lbox_clients لـ APL.

مكتبة lbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LBOX_CLIENTS_FUNCS = {
    "لبوكس_استدعاء_معلومات_استدعاء_معلومات": "lbox.call_info.call_info",
    "لبوكس_استدعاء_معلومات_استدعاء_معلومات_اس_نص": "lbox.call_info.call_info_as_str",
    "لبوكس_استدعاء_معلومات_بيثون_فيرسيون_معلومات": "lbox.call_info.python_version_info",
    "لبوكس_ريكويست_كلينت_ريكويست_كلينت": "lbox.request_client.RequestClient",
    "لبوكس_ريكويست_كلينت_ريكويست_كلينت_يكسيكوت": "lbox.request_client.RequestClient.execute",
    "لبوكس_يكسيبتيونس_MAL_فاليداتيون_خطأ": "lbox.exceptions.MALValidationError",
    "لبوكس_يكسيبتيونس_ابي_حد_خطأ": "lbox.exceptions.ApiLimitError",
    "لبوكس_يكسيبتيونس_اوثوريزاتيون_خطأ": "lbox.exceptions.AuthorizationError",
    "لبوكس_يكسيبتيونس_اوثينتيكاتيون_خطأ": "lbox.exceptions.AuthenticationError",
    "لبوكس_يكسيبتيونس_بروسيسينج_انتظار_مهلة": "lbox.exceptions.ProcessingWaitTimeout",
    "لبوكس_يكسيبتيونس_خطأ_ميساج_فور_ونبارسيد_جرافقل_خطأ": "lbox.exceptions.error_message_for_unparsed_graphql_error",
    "لبوكس_يكسيبتيونس_ريساورك_كريتيون_خطأ": "lbox.exceptions.ResourceCreationError",
    "لبوكس_يكسيبتيونس_ريساورك_كونفليكت": "lbox.exceptions.ResourceConflict",
    "لبوكس_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ": "lbox.exceptions.ResourceNotFoundError",
    "لبوكس_يكسيبتيونس_فاليداتيون_فيليد_خطأ": "lbox.exceptions.ValidationFailedError",
    "لبوكس_يكسيبتيونس_كوستوم_ميتريكس_نوت_سوبورتيد_استثناء": "lbox.exceptions.CustomMetricsNotSupportedException",
    "لبوكس_يكسيبتيونس_كونفيدينك_نوت_سوبورتيد_استثناء": "lbox.exceptions.ConfidenceNotSupportedException",
    "لبوكس_يكسيبتيونس_لابيلبوكس_خطأ": "lbox.exceptions.LabelboxError",
    "لبوكس_يكسيبتيونس_مالفورميد_كويري_استثناء": "lbox.exceptions.MalformedQueryException",
    "لبوكس_يكسيبتيونس_مهلة_خطأ": "lbox.exceptions.TimeoutError",
    "لبوكس_يكسيبتيونس_نيتورك_خطأ": "lbox.exceptions.NetworkError",
    "لبوكس_يكسيبتيونس_وبيراتيون_نوت_الويد_استثناء": "lbox.exceptions.OperationNotAllowedException",
    "لبوكس_يكسيبتيونس_وبيراتيون_نوت_سوبورتيد_استثناء": "lbox.exceptions.OperationNotSupportedException",
    "لبوكس_يكسيبتيونس_ونبروسيسابل_ينتيتي_خطأ": "lbox.exceptions.UnprocessableEntityError",
    "لبوكس_يكسيبتيونس_ويد_خطأ": "lbox.exceptions.UuidError",
    "لبوكس_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "lbox.exceptions.InternalServerError",
    "لبوكس_يكسيبتيونس_ينفاليد_اتريبوت_خطأ": "lbox.exceptions.InvalidAttributeError",
    "لبوكس_يكسيبتيونس_ينفاليد_كويري_خطأ": "lbox.exceptions.InvalidQueryError",
    "لبوكس_يكسيبتيونس_ينكونسيستينت_ونتولوجي_استثناء": "lbox.exceptions.InconsistentOntologyException",
}

LBOX_CLIENTS_CONSTS = {
}

IMPORT_MODULES = ['lbox', 'lbox.call_info', 'lbox.exceptions', 'lbox.request_client']
IMPORT_CHECK = r"(?<![\w.])(?:lbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LBOX_CLIENTS_HELP = [
    "# lbox_clients - مكتبة lbox للغة APL",
]

_LBOX_CLIENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lbox_clients_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LBOX_CLIENTS_CONSTS:
        return LBOX_CLIENTS_CONSTS[word]
    if word in LBOX_CLIENTS_FUNCS:
        return LBOX_CLIENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LBOX_CLIENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LBOX_CLIENTS_TOKEN.sub(_lbox_clients_replace, text)
