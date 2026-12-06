"""مولّد تلقائياً — مكتبة sandbox_fusion لـ APL.

مكتبة sandbox_fusion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sandbox_fusion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SANDBOX_FUSION_FUNCS = {
    "ساندبوكس_فوسيون_اسينك_كلينت_جلب_برومبت_حسب_يد": "sandbox_fusion.async_client.get_prompt_by_id",
    "ساندبوكس_فوسيون_اسينك_كلينت_جلب_برومبتس": "sandbox_fusion.async_client.get_prompts",
    "ساندبوكس_فوسيون_اسينك_كلينت_سوبميت": "sandbox_fusion.async_client.submit",
    "ساندبوكس_فوسيون_اسينك_كلينت_سوبميت_ساف": "sandbox_fusion.async_client.submit_safe",
    "ساندبوكس_فوسيون_اسينك_كلينت_شغّل_جوبيتير": "sandbox_fusion.async_client.run_jupyter",
    "ساندبوكس_فوسيون_اسينك_كلينت_شغّل_كود": "sandbox_fusion.async_client.run_code",
    "ساندبوكس_فوسيون_كلينت_جلب_برومبت_حسب_يد": "sandbox_fusion.client.get_prompt_by_id",
    "ساندبوكس_فوسيون_كلينت_جلب_برومبتس": "sandbox_fusion.client.get_prompts",
    "ساندبوكس_فوسيون_كلينت_سوبميت": "sandbox_fusion.client.submit",
    "ساندبوكس_فوسيون_كلينت_سوبميت_ساف": "sandbox_fusion.client.submit_safe",
    "ساندبوكس_فوسيون_كلينت_سوماري_شغّل_كود_نتيجة": "sandbox_fusion.client.summary_run_code_result",
    "ساندبوكس_فوسيون_كلينت_شغّل_جوبيتير": "sandbox_fusion.client.run_jupyter",
    "ساندبوكس_فوسيون_كلينت_شغّل_كود": "sandbox_fusion.client.run_code",
    "ساندبوكس_فوسيون_كلينت_ضبط_داتاسيت_يندبوينت": "sandbox_fusion.client.set_dataset_endpoint",
    "ساندبوكس_فوسيون_كلينت_ضبط_ساندبوكس_يندبوينت": "sandbox_fusion.client.set_sandbox_endpoint",
    "ساندبوكس_فوسيون_كلينت_ضبط_يندبوينت": "sandbox_fusion.client.set_endpoint",
    "ساندبوكس_فوسيون_كلينت_عند_إعادة_محاولة_خطأ": "sandbox_fusion.client.on_retry_error",
    "ساندبوكس_فوسيون_كلينت_قبل_إعادة_محاولة_نوم": "sandbox_fusion.client.before_retry_sleep",
    "ساندبوكس_فوسيون_كلينت_كونفيجورابل_إعادة_محاولة": "sandbox_fusion.client.configurable_retry",
    "ساندبوكس_فوسيون_كومون_تريم_سلاش": "sandbox_fusion.common.trim_slash",
    "ساندبوكس_فوسيون_كومون_شغّل_كونكورينت": "sandbox_fusion.common.run_concurrent",
    "ساندبوكس_فوسيون_كومون_شغّل_كونكورينت_بور": "sandbox_fusion.common.run_concurrent_pure",
    "ساندبوكس_فوسيون_موديلس_برومبت": "sandbox_fusion.models.Prompt",
    "ساندبوكس_فوسيون_موديلس_تيست_إعداد": "sandbox_fusion.models.TestConfig",
    "ساندبوكس_فوسيون_موديلس_جلب_برومبت_حسب_يد_ريكويست": "sandbox_fusion.models.GetPromptByIdRequest",
    "ساندبوكس_فوسيون_موديلس_جلب_برومبتس_ريكويست": "sandbox_fusion.models.GetPromptsRequest",
    "ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_ريكويست": "sandbox_fusion.models.GetMetricsRequest",
    "ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_فونكتيون_ريكويست": "sandbox_fusion.models.GetMetricsFunctionRequest",
    "ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_فونكتيون_نتيجة": "sandbox_fusion.models.GetMetricsFunctionResult",
    "ساندبوكس_فوسيون_موديلس_جينيرال_ستديو_تيست": "sandbox_fusion.models.GeneralStdioTest",
    "ساندبوكس_فوسيون_موديلس_سوبميت_ريكويست": "sandbox_fusion.models.SubmitRequest",
    "ساندبوكس_فوسيون_موديلس_سوماري_مابينج": "sandbox_fusion.models.SummaryMapping",
    "ساندبوكس_فوسيون_موديلس_سيل_شغّل_نتيجة": "sandbox_fusion.models.CellRunResult",
    "ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_ريسبونس": "sandbox_fusion.models.RunJupyterResponse",
    "ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_ريكويست": "sandbox_fusion.models.RunJupyterRequest",
    "ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_نتيجة": "sandbox_fusion.models.RunJupyterResult",
    "ساندبوكس_فوسيون_موديلس_شغّل_ستاتوس": "sandbox_fusion.models.RunStatus",
    "ساندبوكس_فوسيون_موديلس_شغّل_كود_ريسبونس": "sandbox_fusion.models.RunCodeResponse",
    "ساندبوكس_فوسيون_موديلس_شغّل_كود_ريكويست": "sandbox_fusion.models.RunCodeRequest",
    "ساندبوكس_فوسيون_موديلس_كود_شغّل_ارجس": "sandbox_fusion.models.CodeRunArgs",
    "ساندبوكس_فوسيون_موديلس_كود_شغّل_نتيجة": "sandbox_fusion.models.CodeRunResult",
    "ساندبوكس_فوسيون_موديلس_كوماند_شغّل_ستاتوس": "sandbox_fusion.models.CommandRunStatus",
    "ساندبوكس_فوسيون_موديلس_كوماند_شغّل_نتيجة": "sandbox_fusion.models.CommandRunResult",
    "ساندبوكس_فوسيون_موديلس_يفال_تيست_كاس": "sandbox_fusion.models.EvalTestCase",
    "ساندبوكس_فوسيون_موديلس_يفال_نتيجة": "sandbox_fusion.models.EvalResult",
}

SANDBOX_FUSION_CONSTS = {
    "ساندبوكس_فوسيون_إعداد_داتاسيت_يندبوينت": "sandbox_fusion.config.DATASET_ENDPOINT",
    "ساندبوكس_فوسيون_إعداد_ساندبوكس_يندبوينت": "sandbox_fusion.config.SANDBOX_ENDPOINT",
    "ساندبوكس_فوسيون_موديلس_TYPE_تشيكينج": "sandbox_fusion.models.TYPE_CHECKING",
}

IMPORT_MODULES = ['sandbox_fusion', 'sandbox_fusion.async_client', 'sandbox_fusion.client', 'sandbox_fusion.common', 'sandbox_fusion.config', 'sandbox_fusion.models']
IMPORT_CHECK = r"(?<![\w.])(?:sandbox_fusion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SANDBOX_FUSION_HELP = [
    "# sandbox_fusion - مكتبة sandbox_fusion للغة APL",
]

_SANDBOX_FUSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sandbox_fusion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SANDBOX_FUSION_CONSTS:
        return SANDBOX_FUSION_CONSTS[word]
    if word in SANDBOX_FUSION_FUNCS:
        return SANDBOX_FUSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SANDBOX_FUSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SANDBOX_FUSION_TOKEN.sub(_sandbox_fusion_replace, text)
