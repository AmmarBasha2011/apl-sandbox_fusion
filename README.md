Last updated: 2026-12-06

# مكتبة sandbox_fusion للغة APL

مكتبة sandbox_fusion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sandbox_fusion`.

## التثبيت

```
عمار مكتبة تحميل sandbox_fusion
```

أو من داخل مشروعك:

```apl
استورد sandbox_fusion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sandbox_fusion`، فلازم تكون متسطبة:

```
pip install sandbox-fusion
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 45، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ساندبوكس_فوسيون_اسينك_كلينت_جلب_برومبت_حسب_يد` | `sandbox_fusion.async_client.get_prompt_by_id` | دالة |
| `ساندبوكس_فوسيون_اسينك_كلينت_جلب_برومبتس` | `sandbox_fusion.async_client.get_prompts` | دالة |
| `ساندبوكس_فوسيون_اسينك_كلينت_سوبميت` | `sandbox_fusion.async_client.submit` | دالة |
| `ساندبوكس_فوسيون_اسينك_كلينت_سوبميت_ساف` | `sandbox_fusion.async_client.submit_safe` | دالة |
| `ساندبوكس_فوسيون_اسينك_كلينت_شغّل_جوبيتير` | `sandbox_fusion.async_client.run_jupyter` | دالة |
| `ساندبوكس_فوسيون_اسينك_كلينت_شغّل_كود` | `sandbox_fusion.async_client.run_code` | دالة |
| `ساندبوكس_فوسيون_كلينت_جلب_برومبت_حسب_يد` | `sandbox_fusion.client.get_prompt_by_id` | دالة |
| `ساندبوكس_فوسيون_كلينت_جلب_برومبتس` | `sandbox_fusion.client.get_prompts` | دالة |
| `ساندبوكس_فوسيون_كلينت_سوبميت` | `sandbox_fusion.client.submit` | دالة |
| `ساندبوكس_فوسيون_كلينت_سوبميت_ساف` | `sandbox_fusion.client.submit_safe` | دالة |
| `ساندبوكس_فوسيون_كلينت_سوماري_شغّل_كود_نتيجة` | `sandbox_fusion.client.summary_run_code_result` | دالة |
| `ساندبوكس_فوسيون_كلينت_شغّل_جوبيتير` | `sandbox_fusion.client.run_jupyter` | دالة |
| `ساندبوكس_فوسيون_كلينت_شغّل_كود` | `sandbox_fusion.client.run_code` | دالة |
| `ساندبوكس_فوسيون_كلينت_ضبط_داتاسيت_يندبوينت` | `sandbox_fusion.client.set_dataset_endpoint` | دالة |
| `ساندبوكس_فوسيون_كلينت_ضبط_ساندبوكس_يندبوينت` | `sandbox_fusion.client.set_sandbox_endpoint` | دالة |
| `ساندبوكس_فوسيون_كلينت_ضبط_يندبوينت` | `sandbox_fusion.client.set_endpoint` | دالة |
| `ساندبوكس_فوسيون_كلينت_عند_إعادة_محاولة_خطأ` | `sandbox_fusion.client.on_retry_error` | دالة |
| `ساندبوكس_فوسيون_كلينت_قبل_إعادة_محاولة_نوم` | `sandbox_fusion.client.before_retry_sleep` | دالة |
| `ساندبوكس_فوسيون_كلينت_كونفيجورابل_إعادة_محاولة` | `sandbox_fusion.client.configurable_retry` | دالة |
| `ساندبوكس_فوسيون_كومون_تريم_سلاش` | `sandbox_fusion.common.trim_slash` | دالة |
| `ساندبوكس_فوسيون_كومون_شغّل_كونكورينت` | `sandbox_fusion.common.run_concurrent` | دالة |
| `ساندبوكس_فوسيون_كومون_شغّل_كونكورينت_بور` | `sandbox_fusion.common.run_concurrent_pure` | دالة |
| `ساندبوكس_فوسيون_موديلس_برومبت` | `sandbox_fusion.models.Prompt` | دالة |
| `ساندبوكس_فوسيون_موديلس_تيست_إعداد` | `sandbox_fusion.models.TestConfig` | دالة |
| `ساندبوكس_فوسيون_موديلس_جلب_برومبت_حسب_يد_ريكويست` | `sandbox_fusion.models.GetPromptByIdRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_جلب_برومبتس_ريكويست` | `sandbox_fusion.models.GetPromptsRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_ريكويست` | `sandbox_fusion.models.GetMetricsRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_فونكتيون_ريكويست` | `sandbox_fusion.models.GetMetricsFunctionRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_جلب_ميتريكس_فونكتيون_نتيجة` | `sandbox_fusion.models.GetMetricsFunctionResult` | دالة |
| `ساندبوكس_فوسيون_موديلس_جينيرال_ستديو_تيست` | `sandbox_fusion.models.GeneralStdioTest` | دالة |
| `ساندبوكس_فوسيون_موديلس_سوبميت_ريكويست` | `sandbox_fusion.models.SubmitRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_سوماري_مابينج` | `sandbox_fusion.models.SummaryMapping` | دالة |
| `ساندبوكس_فوسيون_موديلس_سيل_شغّل_نتيجة` | `sandbox_fusion.models.CellRunResult` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_ريسبونس` | `sandbox_fusion.models.RunJupyterResponse` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_ريكويست` | `sandbox_fusion.models.RunJupyterRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_جوبيتير_نتيجة` | `sandbox_fusion.models.RunJupyterResult` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_ستاتوس` | `sandbox_fusion.models.RunStatus` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_كود_ريسبونس` | `sandbox_fusion.models.RunCodeResponse` | دالة |
| `ساندبوكس_فوسيون_موديلس_شغّل_كود_ريكويست` | `sandbox_fusion.models.RunCodeRequest` | دالة |
| `ساندبوكس_فوسيون_موديلس_كود_شغّل_ارجس` | `sandbox_fusion.models.CodeRunArgs` | دالة |
| `ساندبوكس_فوسيون_موديلس_كود_شغّل_نتيجة` | `sandbox_fusion.models.CodeRunResult` | دالة |
| `ساندبوكس_فوسيون_موديلس_كوماند_شغّل_ستاتوس` | `sandbox_fusion.models.CommandRunStatus` | دالة |
| `ساندبوكس_فوسيون_موديلس_كوماند_شغّل_نتيجة` | `sandbox_fusion.models.CommandRunResult` | دالة |
| `ساندبوكس_فوسيون_موديلس_يفال_تيست_كاس` | `sandbox_fusion.models.EvalTestCase` | دالة |
| `ساندبوكس_فوسيون_موديلس_يفال_نتيجة` | `sandbox_fusion.models.EvalResult` | دالة |
| `ساندبوكس_فوسيون_إعداد_داتاسيت_يندبوينت` | `sandbox_fusion.config.DATASET_ENDPOINT` | ثابت |
| `ساندبوكس_فوسيون_إعداد_ساندبوكس_يندبوينت` | `sandbox_fusion.config.SANDBOX_ENDPOINT` | ثابت |
| `ساندبوكس_فوسيون_موديلس_TYPE_تشيكينج` | `sandbox_fusion.models.TYPE_CHECKING` | ثابت |
