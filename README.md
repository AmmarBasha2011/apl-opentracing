Last updated: 2026-12-04

# مكتبة opentracing للغة APL

مكتبة opentracing للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `opentracing`.

## التثبيت

```
عمار مكتبة تحميل opentracing
```

أو من داخل مشروعك:

```apl
استورد opentracing
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `opentracing`، فلازم تكون متسطبة:

```
pip install opentracing
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 98، الثوابت: 57).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينتراسينج_بروباجاتيون_سبان_كونتيكست_كوروبتيد_استثناء` | `opentracing.propagation.SpanContextCorruptedException` | دالة |
| `وبينتراسينج_بروباجاتيون_فورمات` | `opentracing.propagation.Format` | دالة |
| `وبينتراسينج_بروباجاتيون_ونسوبورتيد_فورمات_استثناء` | `opentracing.propagation.UnsupportedFormatException` | دالة |
| `وبينتراسينج_بروباجاتيون_ينفاليد_كارير_استثناء` | `opentracing.propagation.InvalidCarrierException` | دالة |
| `وبينتراسينج_جلوبال_تراسير` | `opentracing.global_tracer` | دالة |
| `وبينتراسينج_سبان_سبان` | `opentracing.span.Span` | دالة |
| `وبينتراسينج_سبان_سبان_جلب_باجاج_عنصر` | `opentracing.span.Span.get_baggage_item` | دالة |
| `وبينتراسينج_سبان_سبان_سجل` | `opentracing.span.Span.log` | دالة |
| `وبينتراسينج_سبان_سبان_سجل_كف` | `opentracing.span.Span.log_kv` | دالة |
| `وبينتراسينج_سبان_سبان_سجل_يفينت` | `opentracing.span.Span.log_event` | دالة |
| `وبينتراسينج_سبان_سبان_ضبط_باجاج_عنصر` | `opentracing.span.Span.set_baggage_item` | دالة |
| `وبينتراسينج_سبان_سبان_ضبط_تاج` | `opentracing.span.Span.set_tag` | دالة |
| `وبينتراسينج_سبان_سبان_ضبط_وبيراتيون_اسم` | `opentracing.span.Span.set_operation_name` | دالة |
| `وبينتراسينج_سبان_سبان_فينيش` | `opentracing.span.Span.finish` | دالة |
| `وبينتراسينج_سبان_سبان_كونتيكست` | `opentracing.span.SpanContext` | دالة |
| `وبينتراسينج_سكوب_سكوب` | `opentracing.scope.Scope` | دالة |
| `وبينتراسينج_سكوب_سكوب_أغلق` | `opentracing.scope.Scope.close` | دالة |
| `وبينتراسينج_سكوب_ماناجير_سكوب_ماناجير` | `opentracing.scope_manager.ScopeManager` | دالة |
| `وبينتراسينج_سكوب_ماناجير_سكوب_ماناجير_فعّل` | `opentracing.scope_manager.ScopeManager.activate` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اسينسيو_سكوب_ماناجير` | `opentracing.scope_managers.asyncio.AsyncioScopeManager` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اسينسيو_سكوب_ماناجير_فعّل` | `opentracing.scope_managers.asyncio.AsyncioScopeManager.activate` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_ثريد_لوكال_سكوب_ماناجير` | `opentracing.scope_managers.ThreadLocalScopeManager` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_ثريد_لوكال_سكوب_ماناجير_فعّل` | `opentracing.scope_managers.ThreadLocalScopeManager.activate` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_جيفينت_جيفينت_سكوب_ماناجير` | `opentracing.scope_managers.gevent.GeventScopeManager` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_جيفينت_جيفينت_سكوب_ماناجير_فعّل` | `opentracing.scope_managers.gevent.GeventScopeManager.activate` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_كونتيكست_فارس_سكوب_ماناجير` | `opentracing.scope_managers.contextvars.ContextVarsScopeManager` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_كونتيكست_فارس_سكوب_ماناجير_فعّل` | `opentracing.scope_managers.contextvars.ContextVarsScopeManager.activate` | دالة |
| `وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_نو_بارينت_سكوب` | `opentracing.scope_managers.contextvars.no_parent_scope` | دالة |
| `وبينتراسينج_ضبط_جلوبال_تراسير` | `opentracing.set_global_tracer` | دالة |
| `وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور` | `opentracing.mocktracer.propagator.Propagator` | دالة |
| `وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور_يكستراكت` | `opentracing.mocktracer.propagator.Propagator.extract` | دالة |
| `وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور_ينجيكت` | `opentracing.mocktracer.propagator.Propagator.inject` | دالة |
| `وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور` | `opentracing.mocktracer.binary_propagator.BinaryPropagator` | دالة |
| `وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور_يكستراكت` | `opentracing.mocktracer.binary_propagator.BinaryPropagator.extract` | دالة |
| `وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور_ينجيكت` | `opentracing.mocktracer.binary_propagator.BinaryPropagator.inject` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير` | `opentracing.mocktracer.tracer.MockTracer` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_بدء_اكتيف_سبان` | `opentracing.mocktracer.tracer.MockTracer.start_active_span` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_بدء_سبان` | `opentracing.mocktracer.tracer.MockTracer.start_span` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ريجيستير_بروباجاتور` | `opentracing.mocktracer.tracer.MockTracer.register_propagator` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ريسيت` | `opentracing.mocktracer.tracer.MockTracer.reset` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_فينيشيد_سبانس` | `opentracing.mocktracer.tracer.MockTracer.finished_spans` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_يكستراكت` | `opentracing.mocktracer.tracer.MockTracer.extract` | دالة |
| `وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ينجيكت` | `opentracing.mocktracer.tracer.MockTracer.inject` | دالة |
| `وبينتراسينج_موكتراسير_سبان_سجل_بيانات` | `opentracing.mocktracer.span.LogData` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان` | `opentracing.mocktracer.span.MockSpan` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_جلب_باجاج_عنصر` | `opentracing.mocktracer.span.MockSpan.get_baggage_item` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_سجل_كف` | `opentracing.mocktracer.span.MockSpan.log_kv` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_باجاج_عنصر` | `opentracing.mocktracer.span.MockSpan.set_baggage_item` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_تاج` | `opentracing.mocktracer.span.MockSpan.set_tag` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_وبيراتيون_اسم` | `opentracing.mocktracer.span.MockSpan.set_operation_name` | دالة |
| `وبينتراسينج_موكتراسير_سبان_موك_سبان_فينيش` | `opentracing.mocktracer.span.MockSpan.finish` | دالة |
| `وبينتراسينج_موكتراسير_كونتيكست_سبان_كونتيكست` | `opentracing.mocktracer.context.SpanContext` | دالة |
| `وبينتراسينج_موكتراسير_كونتيكست_سبان_كونتيكست_ويث_باجاج_عنصر` | `opentracing.mocktracer.context.SpanContext.with_baggage_item` | دالة |
| `وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور` | `opentracing.mocktracer.text_propagator.TextPropagator` | دالة |
| `وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور_يكستراكت` | `opentracing.mocktracer.text_propagator.TextPropagator.extract` | دالة |
| `وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور_ينجيكت` | `opentracing.mocktracer.text_propagator.TextPropagator.inject` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين` | `opentracing.harness.api_check.APICompatibilityCheckMixin` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تراسير` | `opentracing.harness.api_check.APICompatibilityCheckMixin.tracer` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تشيك_باجاج_قيم` | `opentracing.harness.api_check.APICompatibilityCheckMixin.check_baggage_values` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تشيك_سكوب_ماناجير` | `opentracing.harness.api_check.APICompatibilityCheckMixin.check_scope_manager` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_اكتيف_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_active_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_افتراضي_فينيش_عند_أغلق` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_default_finish_on_close` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_بارينت` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_parent` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_فينيش_عند_أغلق` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_finish_on_close` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_نوت_فينيش_عند_أغلق` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_not_finish_on_close` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_يجنور_اكتيف_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_ignore_active_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_تشيلد_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_child_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_بروباجاتيون` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_propagation` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_بروباجاتيون_يجنور_اكتيف_سبان` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_propagation_ignore_active_span` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_ويث_بارينت` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_with_parent` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بيناري_بروباجاتيون` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_binary_propagation` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_تراسير_بدء_اكتيف_سبان_سكوب` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_tracer_start_active_span_scope` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_تراسير_بدء_سبان_سكوب` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_tracer_start_span_scope` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_اس_كونتيكست_ماناجير` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_as_context_manager` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_باجاج` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_baggage` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_تاج_قيمة_أنواع` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_tag_value_types` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_تاجس_ويث_تشينينج` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_tags_with_chaining` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_لوجس` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_logs` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_ضبط_وبيراتيون_اسم` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_set_operation_name` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_كونتيكست_باجاج` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_context_baggage` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_مانداتوري_فورماتس` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_mandatory_formats` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_نص_بروباجاتيون` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_text_propagation` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_ونكنون_فورمات` | `opentracing.harness.api_check.APICompatibilityCheckMixin.test_unknown_format` | دالة |
| `وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_هل_بارينت` | `opentracing.harness.api_check.APICompatibilityCheckMixin.is_parent` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_أغلق_ورونج_وردير` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_close_wrong_order` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_فينيش_عند_أغلق` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_finish_on_close` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_فينيش_عند_أغلق_نيستيد` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_finish_on_close_nested` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_نيستيد` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_nested` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_يكستيرنال` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_external` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_ميسينج_اكتيف` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_missing_active` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_ميسينج_اكتيف_يكستيرنال` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_missing_active_external` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_سكوب_ماناجير` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.scope_manager` | دالة |
| `وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_شغّل_تيست` | `opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.run_test` | دالة |
| `وبينتراسينج_هل_جلوبال_تراسير_ريجيستيريد` | `opentracing.is_global_tracer_registered` | دالة |
| `وبينتراسينج_بروباجاتيون_فورمات_HTTP_هيديرس` | `opentracing.propagation.Format.HTTP_HEADERS` | ثابت |
| `وبينتراسينج_بروباجاتيون_فورمات_TEXT_MAP` | `opentracing.propagation.Format.TEXT_MAP` | ثابت |
| `وبينتراسينج_بروباجاتيون_فورمات_بيناري` | `opentracing.propagation.Format.BINARY` | ثابت |
| `وبينتراسينج_تاجس_ERROR` | `opentracing.tags.ERROR` | ثابت |
| `وبينتراسينج_تاجس_HTTP_URL` | `opentracing.tags.HTTP_URL` | ثابت |
| `وبينتراسينج_تاجس_HTTP_ستاتوس_CODE` | `opentracing.tags.HTTP_STATUS_CODE` | ثابت |
| `وبينتراسينج_تاجس_HTTP_ميثود` | `opentracing.tags.HTTP_METHOD` | ثابت |
| `وبينتراسينج_تاجس_PEER_HOST_IPV4` | `opentracing.tags.PEER_HOST_IPV4` | ثابت |
| `وبينتراسينج_تاجس_PEER_HOST_IPV6` | `opentracing.tags.PEER_HOST_IPV6` | ثابت |
| `وبينتراسينج_تاجس_PEER_PORT` | `opentracing.tags.PEER_PORT` | ثابت |
| `وبينتراسينج_تاجس_PEER_ادريس` | `opentracing.tags.PEER_ADDRESS` | ثابت |
| `وبينتراسينج_تاجس_PEER_سيرفيك` | `opentracing.tags.PEER_SERVICE` | ثابت |
| `وبينتراسينج_تاجس_PEER_هوستنام` | `opentracing.tags.PEER_HOSTNAME` | ثابت |
| `وبينتراسينج_تاجس_SPAN_KIND` | `opentracing.tags.SPAN_KIND` | ثابت |
| `وبينتراسينج_تاجس_SPAN_KIND_RPC_سيرفير` | `opentracing.tags.SPAN_KIND_RPC_SERVER` | ثابت |
| `وبينتراسينج_تاجس_SPAN_KIND_RPC_كلينت` | `opentracing.tags.SPAN_KIND_RPC_CLIENT` | ثابت |
| `وبينتراسينج_تاجس_SPAN_KIND_برودوسير` | `opentracing.tags.SPAN_KIND_PRODUCER` | ثابت |
| `وبينتراسينج_تاجس_SPAN_KIND_كونسومير` | `opentracing.tags.SPAN_KIND_CONSUMER` | ثابت |
| `وبينتراسينج_تاجس_داتاباس_TYPE` | `opentracing.tags.DATABASE_TYPE` | ثابت |
| `وبينتراسينج_تاجس_داتاباس_USER` | `opentracing.tags.DATABASE_USER` | ثابت |
| `وبينتراسينج_تاجس_داتاباس_ستاتيمينت` | `opentracing.tags.DATABASE_STATEMENT` | ثابت |
| `وبينتراسينج_تاجس_داتاباس_ينستانك` | `opentracing.tags.DATABASE_INSTANCE` | ثابت |
| `وبينتراسينج_تاجس_سامبلينج_بريوريتي` | `opentracing.tags.SAMPLING_PRIORITY` | ثابت |
| `وبينتراسينج_تاجس_سيرفيك` | `opentracing.tags.SERVICE` | ثابت |
| `وبينتراسينج_تاجس_كومبونينت` | `opentracing.tags.COMPONENT` | ثابت |
| `وبينتراسينج_تاجس_ميساج_BUS_ديستيناتيون` | `opentracing.tags.MESSAGE_BUS_DESTINATION` | ثابت |
| `وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اكتيف_ATTR` | `opentracing.scope_managers.asyncio.ACTIVE_ATTR` | ثابت |
| `وبينتراسينج_سكوب_ماناجيرس_جيفينت_اكتيف_ATTR` | `opentracing.scope_managers.gevent.ACTIVE_ATTR` | ثابت |
| `وبينتراسينج_سكوب_ماناجيرس_كونستانتس_اكتيف_ATTR` | `opentracing.scope_managers.constants.ACTIVE_ATTR` | ثابت |
| `وبينتراسينج_لوجس_ERROR_KIND` | `opentracing.logs.ERROR_KIND` | ثابت |
| `وبينتراسينج_لوجس_ERROR_وبجيكت` | `opentracing.logs.ERROR_OBJECT` | ثابت |
| `وبينتراسينج_لوجس_EVENT` | `opentracing.logs.EVENT` | ثابت |
| `وبينتراسينج_لوجس_STACK` | `opentracing.logs.STACK` | ثابت |
| `وبينتراسينج_لوجس_ميساج` | `opentracing.logs.MESSAGE` | ثابت |
| `وبينتراسينج_يكست_تاجس_ERROR` | `opentracing.ext.tags.ERROR` | ثابت |
| `وبينتراسينج_يكست_تاجس_HTTP_URL` | `opentracing.ext.tags.HTTP_URL` | ثابت |
| `وبينتراسينج_يكست_تاجس_HTTP_ستاتوس_CODE` | `opentracing.ext.tags.HTTP_STATUS_CODE` | ثابت |
| `وبينتراسينج_يكست_تاجس_HTTP_ميثود` | `opentracing.ext.tags.HTTP_METHOD` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_HOST_IPV4` | `opentracing.ext.tags.PEER_HOST_IPV4` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_HOST_IPV6` | `opentracing.ext.tags.PEER_HOST_IPV6` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_PORT` | `opentracing.ext.tags.PEER_PORT` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_ادريس` | `opentracing.ext.tags.PEER_ADDRESS` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_سيرفيك` | `opentracing.ext.tags.PEER_SERVICE` | ثابت |
| `وبينتراسينج_يكست_تاجس_PEER_هوستنام` | `opentracing.ext.tags.PEER_HOSTNAME` | ثابت |
| `وبينتراسينج_يكست_تاجس_SPAN_KIND` | `opentracing.ext.tags.SPAN_KIND` | ثابت |
| `وبينتراسينج_يكست_تاجس_SPAN_KIND_RPC_سيرفير` | `opentracing.ext.tags.SPAN_KIND_RPC_SERVER` | ثابت |
| `وبينتراسينج_يكست_تاجس_SPAN_KIND_RPC_كلينت` | `opentracing.ext.tags.SPAN_KIND_RPC_CLIENT` | ثابت |
| `وبينتراسينج_يكست_تاجس_SPAN_KIND_برودوسير` | `opentracing.ext.tags.SPAN_KIND_PRODUCER` | ثابت |
| `وبينتراسينج_يكست_تاجس_SPAN_KIND_كونسومير` | `opentracing.ext.tags.SPAN_KIND_CONSUMER` | ثابت |
| `وبينتراسينج_يكست_تاجس_داتاباس_TYPE` | `opentracing.ext.tags.DATABASE_TYPE` | ثابت |
| `وبينتراسينج_يكست_تاجس_داتاباس_USER` | `opentracing.ext.tags.DATABASE_USER` | ثابت |
| `وبينتراسينج_يكست_تاجس_داتاباس_ستاتيمينت` | `opentracing.ext.tags.DATABASE_STATEMENT` | ثابت |
| `وبينتراسينج_يكست_تاجس_داتاباس_ينستانك` | `opentracing.ext.tags.DATABASE_INSTANCE` | ثابت |
| `وبينتراسينج_يكست_تاجس_سامبلينج_بريوريتي` | `opentracing.ext.tags.SAMPLING_PRIORITY` | ثابت |
| `وبينتراسينج_يكست_تاجس_سيرفيك` | `opentracing.ext.tags.SERVICE` | ثابت |
| `وبينتراسينج_يكست_تاجس_كومبونينت` | `opentracing.ext.tags.COMPONENT` | ثابت |
| `وبينتراسينج_يكست_تاجس_ميساج_BUS_ديستيناتيون` | `opentracing.ext.tags.MESSAGE_BUS_DESTINATION` | ثابت |
