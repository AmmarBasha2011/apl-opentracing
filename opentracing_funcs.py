"""مولّد تلقائياً — مكتبة opentracing لـ APL.

مكتبة opentracing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opentracing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTRACING_FUNCS = {
    "وبينتراسينج_بروباجاتيون_سبان_كونتيكست_كوروبتيد_استثناء": "opentracing.propagation.SpanContextCorruptedException",
    "وبينتراسينج_بروباجاتيون_فورمات": "opentracing.propagation.Format",
    "وبينتراسينج_بروباجاتيون_ونسوبورتيد_فورمات_استثناء": "opentracing.propagation.UnsupportedFormatException",
    "وبينتراسينج_بروباجاتيون_ينفاليد_كارير_استثناء": "opentracing.propagation.InvalidCarrierException",
    "وبينتراسينج_جلوبال_تراسير": "opentracing.global_tracer",
    "وبينتراسينج_سبان_سبان": "opentracing.span.Span",
    "وبينتراسينج_سبان_سبان_جلب_باجاج_عنصر": "opentracing.span.Span.get_baggage_item",
    "وبينتراسينج_سبان_سبان_سجل": "opentracing.span.Span.log",
    "وبينتراسينج_سبان_سبان_سجل_كف": "opentracing.span.Span.log_kv",
    "وبينتراسينج_سبان_سبان_سجل_يفينت": "opentracing.span.Span.log_event",
    "وبينتراسينج_سبان_سبان_ضبط_باجاج_عنصر": "opentracing.span.Span.set_baggage_item",
    "وبينتراسينج_سبان_سبان_ضبط_تاج": "opentracing.span.Span.set_tag",
    "وبينتراسينج_سبان_سبان_ضبط_وبيراتيون_اسم": "opentracing.span.Span.set_operation_name",
    "وبينتراسينج_سبان_سبان_فينيش": "opentracing.span.Span.finish",
    "وبينتراسينج_سبان_سبان_كونتيكست": "opentracing.span.SpanContext",
    "وبينتراسينج_سكوب_سكوب": "opentracing.scope.Scope",
    "وبينتراسينج_سكوب_سكوب_أغلق": "opentracing.scope.Scope.close",
    "وبينتراسينج_سكوب_ماناجير_سكوب_ماناجير": "opentracing.scope_manager.ScopeManager",
    "وبينتراسينج_سكوب_ماناجير_سكوب_ماناجير_فعّل": "opentracing.scope_manager.ScopeManager.activate",
    "وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اسينسيو_سكوب_ماناجير": "opentracing.scope_managers.asyncio.AsyncioScopeManager",
    "وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اسينسيو_سكوب_ماناجير_فعّل": "opentracing.scope_managers.asyncio.AsyncioScopeManager.activate",
    "وبينتراسينج_سكوب_ماناجيرس_ثريد_لوكال_سكوب_ماناجير": "opentracing.scope_managers.ThreadLocalScopeManager",
    "وبينتراسينج_سكوب_ماناجيرس_ثريد_لوكال_سكوب_ماناجير_فعّل": "opentracing.scope_managers.ThreadLocalScopeManager.activate",
    "وبينتراسينج_سكوب_ماناجيرس_جيفينت_جيفينت_سكوب_ماناجير": "opentracing.scope_managers.gevent.GeventScopeManager",
    "وبينتراسينج_سكوب_ماناجيرس_جيفينت_جيفينت_سكوب_ماناجير_فعّل": "opentracing.scope_managers.gevent.GeventScopeManager.activate",
    "وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_كونتيكست_فارس_سكوب_ماناجير": "opentracing.scope_managers.contextvars.ContextVarsScopeManager",
    "وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_كونتيكست_فارس_سكوب_ماناجير_فعّل": "opentracing.scope_managers.contextvars.ContextVarsScopeManager.activate",
    "وبينتراسينج_سكوب_ماناجيرس_كونتيكستفارس_نو_بارينت_سكوب": "opentracing.scope_managers.contextvars.no_parent_scope",
    "وبينتراسينج_ضبط_جلوبال_تراسير": "opentracing.set_global_tracer",
    "وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور": "opentracing.mocktracer.propagator.Propagator",
    "وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور_يكستراكت": "opentracing.mocktracer.propagator.Propagator.extract",
    "وبينتراسينج_موكتراسير_بروباجاتور_بروباجاتور_ينجيكت": "opentracing.mocktracer.propagator.Propagator.inject",
    "وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور": "opentracing.mocktracer.binary_propagator.BinaryPropagator",
    "وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور_يكستراكت": "opentracing.mocktracer.binary_propagator.BinaryPropagator.extract",
    "وبينتراسينج_موكتراسير_بيناري_بروباجاتور_بيناري_بروباجاتور_ينجيكت": "opentracing.mocktracer.binary_propagator.BinaryPropagator.inject",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير": "opentracing.mocktracer.tracer.MockTracer",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_بدء_اكتيف_سبان": "opentracing.mocktracer.tracer.MockTracer.start_active_span",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_بدء_سبان": "opentracing.mocktracer.tracer.MockTracer.start_span",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ريجيستير_بروباجاتور": "opentracing.mocktracer.tracer.MockTracer.register_propagator",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ريسيت": "opentracing.mocktracer.tracer.MockTracer.reset",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_فينيشيد_سبانس": "opentracing.mocktracer.tracer.MockTracer.finished_spans",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_يكستراكت": "opentracing.mocktracer.tracer.MockTracer.extract",
    "وبينتراسينج_موكتراسير_تراسير_موك_تراسير_ينجيكت": "opentracing.mocktracer.tracer.MockTracer.inject",
    "وبينتراسينج_موكتراسير_سبان_سجل_بيانات": "opentracing.mocktracer.span.LogData",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان": "opentracing.mocktracer.span.MockSpan",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_جلب_باجاج_عنصر": "opentracing.mocktracer.span.MockSpan.get_baggage_item",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_سجل_كف": "opentracing.mocktracer.span.MockSpan.log_kv",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_باجاج_عنصر": "opentracing.mocktracer.span.MockSpan.set_baggage_item",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_تاج": "opentracing.mocktracer.span.MockSpan.set_tag",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_ضبط_وبيراتيون_اسم": "opentracing.mocktracer.span.MockSpan.set_operation_name",
    "وبينتراسينج_موكتراسير_سبان_موك_سبان_فينيش": "opentracing.mocktracer.span.MockSpan.finish",
    "وبينتراسينج_موكتراسير_كونتيكست_سبان_كونتيكست": "opentracing.mocktracer.context.SpanContext",
    "وبينتراسينج_موكتراسير_كونتيكست_سبان_كونتيكست_ويث_باجاج_عنصر": "opentracing.mocktracer.context.SpanContext.with_baggage_item",
    "وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور": "opentracing.mocktracer.text_propagator.TextPropagator",
    "وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور_يكستراكت": "opentracing.mocktracer.text_propagator.TextPropagator.extract",
    "وبينتراسينج_موكتراسير_نص_بروباجاتور_نص_بروباجاتور_ينجيكت": "opentracing.mocktracer.text_propagator.TextPropagator.inject",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين": "opentracing.harness.api_check.APICompatibilityCheckMixin",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تراسير": "opentracing.harness.api_check.APICompatibilityCheckMixin.tracer",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تشيك_باجاج_قيم": "opentracing.harness.api_check.APICompatibilityCheckMixin.check_baggage_values",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تشيك_سكوب_ماناجير": "opentracing.harness.api_check.APICompatibilityCheckMixin.check_scope_manager",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_اكتيف_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_active_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_افتراضي_فينيش_عند_أغلق": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_default_finish_on_close",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_بارينت": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_parent",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_فينيش_عند_أغلق": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_finish_on_close",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_نوت_فينيش_عند_أغلق": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_not_finish_on_close",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_اكتيف_سبان_يجنور_اكتيف_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_active_span_ignore_active_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_تشيلد_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_child_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_بروباجاتيون": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_propagation",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_بروباجاتيون_يجنور_اكتيف_سبان": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_propagation_ignore_active_span",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بدء_سبان_ويث_بارينت": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_start_span_with_parent",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_بيناري_بروباجاتيون": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_binary_propagation",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_تراسير_بدء_اكتيف_سبان_سكوب": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_tracer_start_active_span_scope",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_تراسير_بدء_سبان_سكوب": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_tracer_start_span_scope",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_اس_كونتيكست_ماناجير": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_as_context_manager",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_باجاج": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_baggage",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_تاج_قيمة_أنواع": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_tag_value_types",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_تاجس_ويث_تشينينج": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_tags_with_chaining",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_سبان_لوجس": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_span_logs",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_ضبط_وبيراتيون_اسم": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_set_operation_name",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_كونتيكست_باجاج": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_context_baggage",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_مانداتوري_فورماتس": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_mandatory_formats",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_نص_بروباجاتيون": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_text_propagation",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_تيست_ونكنون_فورمات": "opentracing.harness.api_check.APICompatibilityCheckMixin.test_unknown_format",
    "وبينتراسينج_هارنيس_ابي_تشيك_API_كومباتيبيليتي_تشيك_ميكسين_هل_بارينت": "opentracing.harness.api_check.APICompatibilityCheckMixin.is_parent",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_أغلق_ورونج_وردير": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_close_wrong_order",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_فينيش_عند_أغلق": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_finish_on_close",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_فينيش_عند_أغلق_نيستيد": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_finish_on_close_nested",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_نيستيد": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_nested",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_فعّل_يكستيرنال": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_activate_external",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_ميسينج_اكتيف": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_missing_active",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_تيست_ميسينج_اكتيف_يكستيرنال": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.test_missing_active_external",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_سكوب_ماناجير": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.scope_manager",
    "وبينتراسينج_هارنيس_سكوب_تشيك_سكوب_كومباتيبيليتي_تشيك_ميكسين_شغّل_تيست": "opentracing.harness.scope_check.ScopeCompatibilityCheckMixin.run_test",
    "وبينتراسينج_هل_جلوبال_تراسير_ريجيستيريد": "opentracing.is_global_tracer_registered",
}

OPENTRACING_CONSTS = {
    "وبينتراسينج_بروباجاتيون_فورمات_HTTP_هيديرس": "opentracing.propagation.Format.HTTP_HEADERS",
    "وبينتراسينج_بروباجاتيون_فورمات_TEXT_MAP": "opentracing.propagation.Format.TEXT_MAP",
    "وبينتراسينج_بروباجاتيون_فورمات_بيناري": "opentracing.propagation.Format.BINARY",
    "وبينتراسينج_تاجس_ERROR": "opentracing.tags.ERROR",
    "وبينتراسينج_تاجس_HTTP_URL": "opentracing.tags.HTTP_URL",
    "وبينتراسينج_تاجس_HTTP_ستاتوس_CODE": "opentracing.tags.HTTP_STATUS_CODE",
    "وبينتراسينج_تاجس_HTTP_ميثود": "opentracing.tags.HTTP_METHOD",
    "وبينتراسينج_تاجس_PEER_HOST_IPV4": "opentracing.tags.PEER_HOST_IPV4",
    "وبينتراسينج_تاجس_PEER_HOST_IPV6": "opentracing.tags.PEER_HOST_IPV6",
    "وبينتراسينج_تاجس_PEER_PORT": "opentracing.tags.PEER_PORT",
    "وبينتراسينج_تاجس_PEER_ادريس": "opentracing.tags.PEER_ADDRESS",
    "وبينتراسينج_تاجس_PEER_سيرفيك": "opentracing.tags.PEER_SERVICE",
    "وبينتراسينج_تاجس_PEER_هوستنام": "opentracing.tags.PEER_HOSTNAME",
    "وبينتراسينج_تاجس_SPAN_KIND": "opentracing.tags.SPAN_KIND",
    "وبينتراسينج_تاجس_SPAN_KIND_RPC_سيرفير": "opentracing.tags.SPAN_KIND_RPC_SERVER",
    "وبينتراسينج_تاجس_SPAN_KIND_RPC_كلينت": "opentracing.tags.SPAN_KIND_RPC_CLIENT",
    "وبينتراسينج_تاجس_SPAN_KIND_برودوسير": "opentracing.tags.SPAN_KIND_PRODUCER",
    "وبينتراسينج_تاجس_SPAN_KIND_كونسومير": "opentracing.tags.SPAN_KIND_CONSUMER",
    "وبينتراسينج_تاجس_داتاباس_TYPE": "opentracing.tags.DATABASE_TYPE",
    "وبينتراسينج_تاجس_داتاباس_USER": "opentracing.tags.DATABASE_USER",
    "وبينتراسينج_تاجس_داتاباس_ستاتيمينت": "opentracing.tags.DATABASE_STATEMENT",
    "وبينتراسينج_تاجس_داتاباس_ينستانك": "opentracing.tags.DATABASE_INSTANCE",
    "وبينتراسينج_تاجس_سامبلينج_بريوريتي": "opentracing.tags.SAMPLING_PRIORITY",
    "وبينتراسينج_تاجس_سيرفيك": "opentracing.tags.SERVICE",
    "وبينتراسينج_تاجس_كومبونينت": "opentracing.tags.COMPONENT",
    "وبينتراسينج_تاجس_ميساج_BUS_ديستيناتيون": "opentracing.tags.MESSAGE_BUS_DESTINATION",
    "وبينتراسينج_سكوب_ماناجيرس_اسينسيو_اكتيف_ATTR": "opentracing.scope_managers.asyncio.ACTIVE_ATTR",
    "وبينتراسينج_سكوب_ماناجيرس_جيفينت_اكتيف_ATTR": "opentracing.scope_managers.gevent.ACTIVE_ATTR",
    "وبينتراسينج_سكوب_ماناجيرس_كونستانتس_اكتيف_ATTR": "opentracing.scope_managers.constants.ACTIVE_ATTR",
    "وبينتراسينج_لوجس_ERROR_KIND": "opentracing.logs.ERROR_KIND",
    "وبينتراسينج_لوجس_ERROR_وبجيكت": "opentracing.logs.ERROR_OBJECT",
    "وبينتراسينج_لوجس_EVENT": "opentracing.logs.EVENT",
    "وبينتراسينج_لوجس_STACK": "opentracing.logs.STACK",
    "وبينتراسينج_لوجس_ميساج": "opentracing.logs.MESSAGE",
    "وبينتراسينج_يكست_تاجس_ERROR": "opentracing.ext.tags.ERROR",
    "وبينتراسينج_يكست_تاجس_HTTP_URL": "opentracing.ext.tags.HTTP_URL",
    "وبينتراسينج_يكست_تاجس_HTTP_ستاتوس_CODE": "opentracing.ext.tags.HTTP_STATUS_CODE",
    "وبينتراسينج_يكست_تاجس_HTTP_ميثود": "opentracing.ext.tags.HTTP_METHOD",
    "وبينتراسينج_يكست_تاجس_PEER_HOST_IPV4": "opentracing.ext.tags.PEER_HOST_IPV4",
    "وبينتراسينج_يكست_تاجس_PEER_HOST_IPV6": "opentracing.ext.tags.PEER_HOST_IPV6",
    "وبينتراسينج_يكست_تاجس_PEER_PORT": "opentracing.ext.tags.PEER_PORT",
    "وبينتراسينج_يكست_تاجس_PEER_ادريس": "opentracing.ext.tags.PEER_ADDRESS",
    "وبينتراسينج_يكست_تاجس_PEER_سيرفيك": "opentracing.ext.tags.PEER_SERVICE",
    "وبينتراسينج_يكست_تاجس_PEER_هوستنام": "opentracing.ext.tags.PEER_HOSTNAME",
    "وبينتراسينج_يكست_تاجس_SPAN_KIND": "opentracing.ext.tags.SPAN_KIND",
    "وبينتراسينج_يكست_تاجس_SPAN_KIND_RPC_سيرفير": "opentracing.ext.tags.SPAN_KIND_RPC_SERVER",
    "وبينتراسينج_يكست_تاجس_SPAN_KIND_RPC_كلينت": "opentracing.ext.tags.SPAN_KIND_RPC_CLIENT",
    "وبينتراسينج_يكست_تاجس_SPAN_KIND_برودوسير": "opentracing.ext.tags.SPAN_KIND_PRODUCER",
    "وبينتراسينج_يكست_تاجس_SPAN_KIND_كونسومير": "opentracing.ext.tags.SPAN_KIND_CONSUMER",
    "وبينتراسينج_يكست_تاجس_داتاباس_TYPE": "opentracing.ext.tags.DATABASE_TYPE",
    "وبينتراسينج_يكست_تاجس_داتاباس_USER": "opentracing.ext.tags.DATABASE_USER",
    "وبينتراسينج_يكست_تاجس_داتاباس_ستاتيمينت": "opentracing.ext.tags.DATABASE_STATEMENT",
    "وبينتراسينج_يكست_تاجس_داتاباس_ينستانك": "opentracing.ext.tags.DATABASE_INSTANCE",
    "وبينتراسينج_يكست_تاجس_سامبلينج_بريوريتي": "opentracing.ext.tags.SAMPLING_PRIORITY",
    "وبينتراسينج_يكست_تاجس_سيرفيك": "opentracing.ext.tags.SERVICE",
    "وبينتراسينج_يكست_تاجس_كومبونينت": "opentracing.ext.tags.COMPONENT",
    "وبينتراسينج_يكست_تاجس_ميساج_BUS_ديستيناتيون": "opentracing.ext.tags.MESSAGE_BUS_DESTINATION",
}

IMPORT_MODULES = ['opentracing', 'opentracing.ext.tags', 'opentracing.harness.api_check', 'opentracing.harness.scope_check', 'opentracing.logs', 'opentracing.mocktracer.binary_propagator', 'opentracing.mocktracer.context', 'opentracing.mocktracer.propagator', 'opentracing.mocktracer.span', 'opentracing.mocktracer.text_propagator', 'opentracing.mocktracer.tracer', 'opentracing.propagation', 'opentracing.scope', 'opentracing.scope_manager', 'opentracing.scope_managers', 'opentracing.scope_managers.asyncio', 'opentracing.scope_managers.constants', 'opentracing.scope_managers.contextvars', 'opentracing.scope_managers.gevent', 'opentracing.span', 'opentracing.tags', 'opentracing.tracer']
IMPORT_CHECK = r"(?<![\w.])(?:opentracing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTRACING_HELP = [
    "# opentracing - مكتبة opentracing للغة APL",
]

_OPENTRACING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentracing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTRACING_CONSTS:
        return OPENTRACING_CONSTS[word]
    if word in OPENTRACING_FUNCS:
        return OPENTRACING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTRACING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTRACING_TOKEN.sub(_opentracing_replace, text)
