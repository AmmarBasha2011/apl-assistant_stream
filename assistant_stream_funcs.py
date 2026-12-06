"""مولّد تلقائياً — مكتبة assistant_stream لـ APL.

مكتبة assistant_stream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية assistant_stream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASSISTANT_STREAM_FUNCS = {
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_انوتاتيونس_مقطع": "assistant_stream.assistant_stream_chunk.AnnotationsChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_بيانات_مقطع": "assistant_stream.assistant_stream_chunk.DataChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_ارجس_نص_فينيش_مقطع": "assistant_stream.assistant_stream_chunk.ToolCallArgsTextFinishChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_بداية_مقطع": "assistant_stream.assistant_stream_chunk.ToolCallBeginChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_فرق_مقطع": "assistant_stream.assistant_stream_chunk.ToolCallDeltaChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_نتيجة_مقطع": "assistant_stream.assistant_stream_chunk.ToolResultChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_حدّث_حالة_مقطع": "assistant_stream.assistant_stream_chunk.UpdateStateChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_خطأ_مقطع": "assistant_stream.assistant_stream_chunk.ErrorChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_جزء_بدء_مقطع": "assistant_stream.assistant_stream_chunk.ReasoningPartStartChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_فرق_مقطع": "assistant_stream.assistant_stream_chunk.ReasoningDeltaChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ساورك_مقطع": "assistant_stream.assistant_stream_chunk.SourceChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_بدء_مقطع": "assistant_stream.assistant_stream_chunk.StepStartChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_فينيش_مقطع": "assistant_stream.assistant_stream_chunk.StepFinishChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ملف_مقطع": "assistant_stream.assistant_stream_chunk.FileChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_نص_فرق_مقطع": "assistant_stream.assistant_stream_chunk.TextDeltaChunk",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ألحق_نص_وبيراتيون": "assistant_stream.assistant_stream_chunk.ObjectStreamAppendTextOperation",
    "اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ضبط_وبيراتيون": "assistant_stream.assistant_stream_chunk.ObjectStreamSetOperation",
    "اسيستانت_تدفق_حالة_اسيستانت_حالة": "assistant_stream.state.AssistantState",
    "اسيستانت_تدفق_حالة_اسيستانت_حالة_ابلي": "assistant_stream.state.AssistantState.apply",
    "اسيستانت_تدفق_حالة_اسيستانت_حالة_درافت": "assistant_stream.state.AssistantState.draft",
    "اسيستانت_تدفق_حالة_اسيستانت_حالة_لوكوب": "assistant_stream.state.AssistantState.lookup",
    "اسيستانت_تدفق_حالة_بروكسي_حالة_بروكسي_JSON_ينكودير": "assistant_stream.state_proxy.StateProxyJSONEncoder",
    "اسيستانت_تدفق_حالة_بروكسي_حالة_بروكسي_JSON_ينكودير_افتراضي": "assistant_stream.state_proxy.StateProxyJSONEncoder.default",
    "اسيستانت_تدفق_حالة_حالة_بروكسي": "assistant_stream.state.StateProxy",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_أدرج": "assistant_stream.state.StateProxy.insert",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_ألحق": "assistant_stream.state.StateProxy.append",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_احذف": "assistant_stream.state.StateProxy.remove",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_اسحب": "assistant_stream.state.StateProxy.pop",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_اسحب_عنصراً": "assistant_stream.state.StateProxy.popitem",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_اعكس": "assistant_stream.state.StateProxy.reverse",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_امسح": "assistant_stream.state.StateProxy.clear",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_انسخ": "assistant_stream.state.StateProxy.copy",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_جلب": "assistant_stream.state.StateProxy.get",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_حدّث": "assistant_stream.state.StateProxy.update",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_رتّب": "assistant_stream.state.StateProxy.sort",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_ضبط_افتراضي": "assistant_stream.state.StateProxy.setdefault",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_عناصر": "assistant_stream.state.StateProxy.items",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_قيم": "assistant_stream.state.StateProxy.values",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_مدّد": "assistant_stream.state.StateProxy.extend",
    "اسيستانت_تدفق_حالة_حالة_بروكسي_مفاتيح": "assistant_stream.state.StateProxy.keys",
    "اسيستانت_تدفق_حالة_حالة_درافت": "assistant_stream.state.StateDraft",
    "اسيستانت_تدفق_حالة_حالة_درافت_أضف_وبيراتيونس": "assistant_stream.state.StateDraft.add_operations",
    "اسيستانت_تدفق_حالة_حالة_درافت_ألحق_نص": "assistant_stream.state.StateDraft.append_text",
    "اسيستانت_تدفق_حالة_حالة_درافت_جلب_قيمة_عند_مسار": "assistant_stream.state.StateDraft.get_value_at_path",
    "اسيستانت_تدفق_حالة_حالة_وب_هوست": "assistant_stream.state.StateOpHost",
    "اسيستانت_تدفق_حالة_حالة_وب_هوست_أضف_وبيراتيونس": "assistant_stream.state.StateOpHost.add_operations",
    "اسيستانت_تدفق_حالة_حالة_وب_هوست_ألحق_نص": "assistant_stream.state.StateOpHost.append_text",
    "اسيستانت_تدفق_حالة_حالة_وب_هوست_جلب_قيمة_عند_مسار": "assistant_stream.state.StateOpHost.get_value_at_path",
    "اسيستانت_تدفق_حالة_ديب_ابلي": "assistant_stream.state.deep_apply",
    "اسيستانت_تدفق_حالة_فلوشير": "assistant_stream.state.Flusher",
    "اسيستانت_تدفق_حالة_فلوشير_أضف": "assistant_stream.state.Flusher.add",
    "اسيستانت_تدفق_حالة_فلوشير_فلوش": "assistant_stream.state.Flusher.flush",
    "اسيستانت_تدفق_حالة_لوكوب_حالة": "assistant_stream.state.lookup_state",
    "اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير": "assistant_stream.state_manager.StateManager",
    "اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_أضف_وبيراتيونس": "assistant_stream.state_manager.StateManager.add_operations",
    "اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_ألحق_نص": "assistant_stream.state_manager.StateManager.append_text",
    "اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_جلب_قيمة_عند_مسار": "assistant_stream.state_manager.StateManager.get_value_at_path",
    "اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_فلوش": "assistant_stream.state_manager.StateManager.flush",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_اكويسيتيون": "assistant_stream.resumable.types.ResumableStreamAcquisition",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور": "assistant_stream.resumable.types.ResumableStreamStore",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_ألحق": "assistant_stream.resumable.types.ResumableStreamStore.append",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_احذف": "assistant_stream.resumable.types.ResumableStreamStore.delete",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_اقرأ": "assistant_stream.resumable.types.ResumableStreamStore.read",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_اكوير": "assistant_stream.resumable.types.ResumableStreamStore.acquire",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_ستاتوس": "assistant_stream.resumable.types.ResumableStreamStore.status",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_فيناليز": "assistant_stream.resumable.types.ResumableStreamStore.finalize",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ليس": "assistant_stream.resumable.types.ResumableStreamLease",
    "اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ينتري": "assistant_stream.resumable.types.ResumableStreamEntry",
    "اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال": "assistant_stream.resumable.types.CancellationSignal",
    "اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال_انتظار": "assistant_stream.resumable.types.CancellationSignal.wait",
    "اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال_هل_ضبط": "assistant_stream.resumable.types.CancellationSignal.is_set",
    "اسيستانت_تدفق_ريسومابل_ريسبونس_إنشاء_ريسوم_اسيستانت_تدفق_ريسبونس": "assistant_stream.resumable.response.create_resume_assistant_stream_response",
    "اسيستانت_تدفق_ريسومابل_ريسبونس_إنشاء_ريسومابل_اسيستانت_تدفق_ريسبونس": "assistant_stream.resumable.response.create_resumable_assistant_stream_response",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_إنشاء_ريديس_ريسومابل_تدفق_ستور": "assistant_stream.resumable.stores.redis.create_redis_resumable_stream_store",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_ألحق": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.append",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_احذف": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.delete",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اقرأ": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.read",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اكوير": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.acquire",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اكوير_ليس": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.acquire_lease",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_ستاتوس": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.status",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_فيناليز": "assistant_stream.resumable.stores.redis.RedisResumableStreamStore.finalize",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت": "assistant_stream.resumable.stores.redis.RedisLikeClient",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_احذف": "assistant_stream.resumable.stores.redis.RedisLikeClient.delete",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_بيبيلين": "assistant_stream.resumable.stores.redis.RedisLikeClient.pipeline",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_جلب": "assistant_stream.resumable.stores.redis.RedisLikeClient.get",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_ضبط_نكس": "assistant_stream.resumable.stores.redis.RedisLikeClient.set_nx",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_فيناليز_يف_ونتشانجيد": "assistant_stream.resumable.stores.redis.RedisLikeClient.finalize_if_unchanged",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_كسرانج": "assistant_stream.resumable.stores.redis.RedisLikeClient.xrange",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ين_ميموري_إنشاء_ين_ميموري_ريسومابل_تدفق_ستور": "assistant_stream.resumable.stores.in_memory.create_in_memory_resumable_stream_store",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_إنشاء_ريسومابل_تدفق_كونتيكست": "assistant_stream.resumable.context.create_resumable_stream_context",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست": "assistant_stream.resumable.context.ResumableStreamContext",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_احذف": "assistant_stream.resumable.context.ResumableStreamContext.delete",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ريسوم": "assistant_stream.resumable.context.ResumableStreamContext.resume",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ريكوير_ريسوم": "assistant_stream.resumable.context.ResumableStreamContext.require_resume",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ستاتوس": "assistant_stream.resumable.context.ResumableStreamContext.status",
    "اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_شغّل": "assistant_stream.resumable.context.ResumableStreamContext.run",
    "اسيستانت_تدفق_ريسومابل_يرورس_ريسومابل_تدفق_خطأ": "assistant_stream.resumable.errors.ResumableStreamError",
    "اسيستانت_تدفق_ريسومابل_يرورس_فاليدات_تدفق_يد": "assistant_stream.resumable.errors.validate_stream_id",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_تدفق_ريسبونس_اسيستانت_تدفق_ريسبونس": "assistant_stream.serialization.assistant_stream_response.AssistantStreamResponse",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_تدفق_ريسبونس_اسيستانت_تدفق_ريسبونس_تدفق_ريسبونس": "assistant_stream.serialization.assistant_stream_response.AssistantStreamResponse.stream_response",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ريسبونس": "assistant_stream.serialization.assistant_transport.AssistantTransportResponse",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير": "assistant_stream.serialization.assistant_transport.AssistantTransportEncoder",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_جلب_كيباليف_توكين": "assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.get_keepalive_token",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_جلب_ميديا_نوع": "assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.get_media_type",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_ينكود_تدفق": "assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.encode_stream",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ريسبونس": "assistant_stream.serialization.data_stream.DataStreamResponse",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير": "assistant_stream.serialization.data_stream.DataStreamEncoder",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_جلب_كيباليف_توكين": "assistant_stream.serialization.data_stream.DataStreamEncoder.get_keepalive_token",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_جلب_ميديا_نوع": "assistant_stream.serialization.data_stream.DataStreamEncoder.get_media_type",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_ينكود_تدفق": "assistant_stream.serialization.data_stream.DataStreamEncoder.encode_stream",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_ينكود_مقطع": "assistant_stream.serialization.data_stream.DataStreamEncoder.encode_chunk",
    "اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير": "assistant_stream.serialization.stream_encoder.StreamEncoder",
    "اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_جلب_كيباليف_توكين": "assistant_stream.serialization.stream_encoder.StreamEncoder.get_keepalive_token",
    "اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_جلب_ميديا_نوع": "assistant_stream.serialization.stream_encoder.StreamEncoder.get_media_type",
    "اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_ينكود_تدفق": "assistant_stream.serialization.stream_encoder.StreamEncoder.encode_stream",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_ألحق": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.append",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_امسح": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.clear",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_بداية": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.begin",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_سيتل_ويثاوت_يميتينج": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.settle_without_emitting",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_فينيش": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.finish",
    "اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_فينيش_افتح": "assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.finish_open",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_أضف_س_هيرتبيت": "assistant_stream.serialization.heartbeat.add_sse_heartbeat",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_أضف_كيباليف": "assistant_stream.serialization.heartbeat.add_keepalive",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_ريسولف_هيرتبيت_ينتيرفال": "assistant_stream.serialization.heartbeat.resolve_heartbeat_interval",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ريسبونس": "assistant_stream.serialization.openai_stream.OpenAIStreamResponse",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير": "assistant_stream.serialization.openai_stream.OpenAIStreamEncoder",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_جلب_كيباليف_توكين": "assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.get_keepalive_token",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_جلب_ميديا_نوع": "assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.get_media_type",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_ينكود_تدفق": "assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.encode_stream",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_ينكود_مقطع": "assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.encode_chunk",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_جينيرات_وبيني_ستيل_يد": "assistant_stream.serialization.openai_stream.generate_openai_style_id",
    "اسيستانت_تدفق_كويوي_تدفق_كويوي_تدفق": "assistant_stream.queue_stream.queue_stream",
    "اسيستانت_تدفق_كويوي_تدفق_ينكويوي_ثريدساف": "assistant_stream.queue_stream.enqueue_threadsafe",
    "اسيستانت_تدفق_يدينتيفيرس_جينيرات_بريفيكسيد_يد": "assistant_stream.identifiers.generate_prefixed_id",
}

ASSISTANT_STREAM_CONSTS = {
    "اسيستانت_تدفق_ريسومابل_افتراضي_TTL_MS": "assistant_stream.resumable.DEFAULT_TTL_MS",
    "اسيستانت_تدفق_ريسومابل_ريسبونس_ريسومابل_تدفق_ID_هيدير": "assistant_stream.resumable.response.RESUMABLE_STREAM_ID_HEADER",
    "اسيستانت_تدفق_ريسومابل_ريسومابل_تدفق_ID_هيدير": "assistant_stream.resumable.RESUMABLE_STREAM_ID_HEADER",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_CHUNK": "assistant_stream.resumable.stores.redis.FIELD_CHUNK",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_ERROR": "assistant_stream.resumable.stores.redis.FIELD_ERROR",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_FIN": "assistant_stream.resumable.stores.redis.FIELD_FIN",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIN_DONE": "assistant_stream.resumable.stores.redis.FIN_DONE",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIN_ERROR": "assistant_stream.resumable.stores.redis.FIN_ERROR",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ألحق_IF_ونتشانجيد_KEY_COUNT": "assistant_stream.resumable.stores.redis.APPEND_IF_UNCHANGED_KEY_COUNT",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ألحق_IF_ونتشانجيد_سكريبت": "assistant_stream.resumable.stores.redis.APPEND_IF_UNCHANGED_SCRIPT",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_احذف_IF_ونتشانجيد_سكريبت": "assistant_stream.resumable.stores.redis.DELETE_IF_UNCHANGED_SCRIPT",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_KEY_بريفيكس": "assistant_stream.resumable.stores.redis.DEFAULT_KEY_PREFIX",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_POLL_ينتيرفال_MS": "assistant_stream.resumable.stores.redis.DEFAULT_POLL_INTERVAL_MS",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_TTL_MS": "assistant_stream.resumable.stores.redis.DEFAULT_TTL_MS",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_تدفق_START_ID": "assistant_stream.resumable.stores.redis.STREAM_START_ID",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_فيناليز_IF_ونتشانجيد_KEY_COUNT": "assistant_stream.resumable.stores.redis.FINALIZE_IF_UNCHANGED_KEY_COUNT",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_فيناليز_IF_ونتشانجيد_سكريبت": "assistant_stream.resumable.stores.redis.FINALIZE_IF_UNCHANGED_SCRIPT",
    "اسيستانت_تدفق_ريسومابل_ستوريس_ين_ميموري_افتراضي_TTL_MS": "assistant_stream.resumable.stores.in_memory.DEFAULT_TTL_MS",
    "اسيستانت_تدفق_ريسومابل_يرورس_افتراضي_TTL_MS": "assistant_stream.resumable.errors.DEFAULT_TTL_MS",
    "اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_SSE_هيرتبيت_LINE": "assistant_stream.serialization.assistant_transport.SSE_HEARTBEAT_LINE",
    "اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_DATA_تدفق_كيباليف_LINE": "assistant_stream.serialization.data_stream.DATA_STREAM_KEEPALIVE_LINE",
    "اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_SSE_هيرتبيت_LINE": "assistant_stream.serialization.stream_encoder.SSE_HEARTBEAT_LINE",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_DATA_تدفق_كيباليف_LINE": "assistant_stream.serialization.heartbeat.DATA_STREAM_KEEPALIVE_LINE",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_SSE_هيرتبيت_LINE": "assistant_stream.serialization.heartbeat.SSE_HEARTBEAT_LINE",
    "اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_افتراضي_هيرتبيت_ينتيرفال": "assistant_stream.serialization.heartbeat.DEFAULT_HEARTBEAT_INTERVAL",
    "اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_SSE_هيرتبيت_LINE": "assistant_stream.serialization.openai_stream.SSE_HEARTBEAT_LINE",
}

IMPORT_MODULES = ['assistant_stream', 'assistant_stream.assistant_stream_chunk', 'assistant_stream.create_run', 'assistant_stream.identifiers', 'assistant_stream.queue_stream', 'assistant_stream.resumable', 'assistant_stream.resumable.context', 'assistant_stream.resumable.errors', 'assistant_stream.resumable.response', 'assistant_stream.resumable.stores.in_memory', 'assistant_stream.resumable.stores.redis', 'assistant_stream.resumable.types', 'assistant_stream.serialization.assistant_stream_response', 'assistant_stream.serialization.assistant_transport', 'assistant_stream.serialization.data_stream', 'assistant_stream.serialization.heartbeat', 'assistant_stream.serialization.openai_stream', 'assistant_stream.serialization.stream_encoder', 'assistant_stream.serialization.tool_args_settle', 'assistant_stream.state', 'assistant_stream.state_manager', 'assistant_stream.state_proxy']
IMPORT_CHECK = r"(?<![\w.])(?:assistant_stream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASSISTANT_STREAM_HELP = [
    "# assistant_stream - مكتبة assistant_stream للغة APL",
]

_ASSISTANT_STREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _assistant_stream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASSISTANT_STREAM_CONSTS:
        return ASSISTANT_STREAM_CONSTS[word]
    if word in ASSISTANT_STREAM_FUNCS:
        return ASSISTANT_STREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASSISTANT_STREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASSISTANT_STREAM_TOKEN.sub(_assistant_stream_replace, text)
