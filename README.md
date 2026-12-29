Last updated: 2026-12-06

# مكتبة assistant_stream للغة APL

مكتبة assistant_stream للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `assistant_stream`.

## التثبيت

```
عمار مكتبة تحميل assistant_stream
```

أو من داخل مشروعك:

```apl
استورد assistant_stream
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `assistant_stream`، فلازم تكون متسطبة:

```
pip install assistant-stream
```

## الكلمات اللي بتضيفها

**162 عنصراً عربياً** (الدوال: 136، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_انوتاتيونس_مقطع` | `assistant_stream.assistant_stream_chunk.AnnotationsChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_بيانات_مقطع` | `assistant_stream.assistant_stream_chunk.DataChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_ارجس_نص_فينيش_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallArgsTextFinishChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_بداية_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallBeginChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallDeltaChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_نتيجة_مقطع` | `assistant_stream.assistant_stream_chunk.ToolResultChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_حدّث_حالة_مقطع` | `assistant_stream.assistant_stream_chunk.UpdateStateChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_خطأ_مقطع` | `assistant_stream.assistant_stream_chunk.ErrorChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_جزء_بدء_مقطع` | `assistant_stream.assistant_stream_chunk.ReasoningPartStartChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.ReasoningDeltaChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ساورك_مقطع` | `assistant_stream.assistant_stream_chunk.SourceChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_بدء_مقطع` | `assistant_stream.assistant_stream_chunk.StepStartChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_فينيش_مقطع` | `assistant_stream.assistant_stream_chunk.StepFinishChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ملف_مقطع` | `assistant_stream.assistant_stream_chunk.FileChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_نص_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.TextDeltaChunk` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ألحق_نص_وبيراتيون` | `assistant_stream.assistant_stream_chunk.ObjectStreamAppendTextOperation` | دالة |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ضبط_وبيراتيون` | `assistant_stream.assistant_stream_chunk.ObjectStreamSetOperation` | دالة |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة` | `assistant_stream.state.AssistantState` | دالة |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة_ابلي` | `assistant_stream.state.AssistantState.apply` | دالة |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة_درافت` | `assistant_stream.state.AssistantState.draft` | دالة |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة_لوكوب` | `assistant_stream.state.AssistantState.lookup` | دالة |
| `اسيستانت_تدفق_حالة_بروكسي_حالة_بروكسي_JSON_ينكودير` | `assistant_stream.state_proxy.StateProxyJSONEncoder` | دالة |
| `اسيستانت_تدفق_حالة_بروكسي_حالة_بروكسي_JSON_ينكودير_افتراضي` | `assistant_stream.state_proxy.StateProxyJSONEncoder.default` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي` | `assistant_stream.state.StateProxy` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_أدرج` | `assistant_stream.state.StateProxy.insert` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_ألحق` | `assistant_stream.state.StateProxy.append` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_احذف` | `assistant_stream.state.StateProxy.remove` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_اسحب` | `assistant_stream.state.StateProxy.pop` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_اسحب_عنصراً` | `assistant_stream.state.StateProxy.popitem` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_اعكس` | `assistant_stream.state.StateProxy.reverse` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_امسح` | `assistant_stream.state.StateProxy.clear` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_انسخ` | `assistant_stream.state.StateProxy.copy` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_جلب` | `assistant_stream.state.StateProxy.get` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_حدّث` | `assistant_stream.state.StateProxy.update` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_رتّب` | `assistant_stream.state.StateProxy.sort` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_ضبط_افتراضي` | `assistant_stream.state.StateProxy.setdefault` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_عناصر` | `assistant_stream.state.StateProxy.items` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_قيم` | `assistant_stream.state.StateProxy.values` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_مدّد` | `assistant_stream.state.StateProxy.extend` | دالة |
| `اسيستانت_تدفق_حالة_حالة_بروكسي_مفاتيح` | `assistant_stream.state.StateProxy.keys` | دالة |
| `اسيستانت_تدفق_حالة_حالة_درافت` | `assistant_stream.state.StateDraft` | دالة |
| `اسيستانت_تدفق_حالة_حالة_درافت_أضف_وبيراتيونس` | `assistant_stream.state.StateDraft.add_operations` | دالة |
| `اسيستانت_تدفق_حالة_حالة_درافت_ألحق_نص` | `assistant_stream.state.StateDraft.append_text` | دالة |
| `اسيستانت_تدفق_حالة_حالة_درافت_جلب_قيمة_عند_مسار` | `assistant_stream.state.StateDraft.get_value_at_path` | دالة |
| `اسيستانت_تدفق_حالة_حالة_وب_هوست` | `assistant_stream.state.StateOpHost` | دالة |
| `اسيستانت_تدفق_حالة_حالة_وب_هوست_أضف_وبيراتيونس` | `assistant_stream.state.StateOpHost.add_operations` | دالة |
| `اسيستانت_تدفق_حالة_حالة_وب_هوست_ألحق_نص` | `assistant_stream.state.StateOpHost.append_text` | دالة |
| `اسيستانت_تدفق_حالة_حالة_وب_هوست_جلب_قيمة_عند_مسار` | `assistant_stream.state.StateOpHost.get_value_at_path` | دالة |
| `اسيستانت_تدفق_حالة_ديب_ابلي` | `assistant_stream.state.deep_apply` | دالة |
| `اسيستانت_تدفق_حالة_فلوشير` | `assistant_stream.state.Flusher` | دالة |
| `اسيستانت_تدفق_حالة_فلوشير_أضف` | `assistant_stream.state.Flusher.add` | دالة |
| `اسيستانت_تدفق_حالة_فلوشير_فلوش` | `assistant_stream.state.Flusher.flush` | دالة |
| `اسيستانت_تدفق_حالة_لوكوب_حالة` | `assistant_stream.state.lookup_state` | دالة |
| `اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير` | `assistant_stream.state_manager.StateManager` | دالة |
| `اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_أضف_وبيراتيونس` | `assistant_stream.state_manager.StateManager.add_operations` | دالة |
| `اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_ألحق_نص` | `assistant_stream.state_manager.StateManager.append_text` | دالة |
| `اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_جلب_قيمة_عند_مسار` | `assistant_stream.state_manager.StateManager.get_value_at_path` | دالة |
| `اسيستانت_تدفق_حالة_ماناجير_حالة_ماناجير_فلوش` | `assistant_stream.state_manager.StateManager.flush` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_اكويسيتيون` | `assistant_stream.resumable.types.ResumableStreamAcquisition` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور` | `assistant_stream.resumable.types.ResumableStreamStore` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_ألحق` | `assistant_stream.resumable.types.ResumableStreamStore.append` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_احذف` | `assistant_stream.resumable.types.ResumableStreamStore.delete` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_اقرأ` | `assistant_stream.resumable.types.ResumableStreamStore.read` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_اكوير` | `assistant_stream.resumable.types.ResumableStreamStore.acquire` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_ستاتوس` | `assistant_stream.resumable.types.ResumableStreamStore.status` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ستور_فيناليز` | `assistant_stream.resumable.types.ResumableStreamStore.finalize` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ليس` | `assistant_stream.resumable.types.ResumableStreamLease` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_ريسومابل_تدفق_ينتري` | `assistant_stream.resumable.types.ResumableStreamEntry` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال` | `assistant_stream.resumable.types.CancellationSignal` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال_انتظار` | `assistant_stream.resumable.types.CancellationSignal.wait` | دالة |
| `اسيستانت_تدفق_ريسومابل_أنواع_كانسيلاتيون_سيجنال_هل_ضبط` | `assistant_stream.resumable.types.CancellationSignal.is_set` | دالة |
| `اسيستانت_تدفق_ريسومابل_ريسبونس_إنشاء_ريسوم_اسيستانت_تدفق_ريسبونس` | `assistant_stream.resumable.response.create_resume_assistant_stream_response` | دالة |
| `اسيستانت_تدفق_ريسومابل_ريسبونس_إنشاء_ريسومابل_اسيستانت_تدفق_ريسبونس` | `assistant_stream.resumable.response.create_resumable_assistant_stream_response` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_إنشاء_ريديس_ريسومابل_تدفق_ستور` | `assistant_stream.resumable.stores.redis.create_redis_resumable_stream_store` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_ألحق` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.append` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_احذف` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.delete` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اقرأ` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.read` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اكوير` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.acquire` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_اكوير_ليس` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.acquire_lease` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_ستاتوس` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.status` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ريسومابل_تدفق_ستور_فيناليز` | `assistant_stream.resumable.stores.redis.RedisResumableStreamStore.finalize` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت` | `assistant_stream.resumable.stores.redis.RedisLikeClient` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_احذف` | `assistant_stream.resumable.stores.redis.RedisLikeClient.delete` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_بيبيلين` | `assistant_stream.resumable.stores.redis.RedisLikeClient.pipeline` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_جلب` | `assistant_stream.resumable.stores.redis.RedisLikeClient.get` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_ضبط_نكس` | `assistant_stream.resumable.stores.redis.RedisLikeClient.set_nx` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_فيناليز_يف_ونتشانجيد` | `assistant_stream.resumable.stores.redis.RedisLikeClient.finalize_if_unchanged` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ريديس_ليك_كلينت_كسرانج` | `assistant_stream.resumable.stores.redis.RedisLikeClient.xrange` | دالة |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ين_ميموري_إنشاء_ين_ميموري_ريسومابل_تدفق_ستور` | `assistant_stream.resumable.stores.in_memory.create_in_memory_resumable_stream_store` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_إنشاء_ريسومابل_تدفق_كونتيكست` | `assistant_stream.resumable.context.create_resumable_stream_context` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست` | `assistant_stream.resumable.context.ResumableStreamContext` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_احذف` | `assistant_stream.resumable.context.ResumableStreamContext.delete` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ريسوم` | `assistant_stream.resumable.context.ResumableStreamContext.resume` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ريكوير_ريسوم` | `assistant_stream.resumable.context.ResumableStreamContext.require_resume` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_ستاتوس` | `assistant_stream.resumable.context.ResumableStreamContext.status` | دالة |
| `اسيستانت_تدفق_ريسومابل_كونتيكست_ريسومابل_تدفق_كونتيكست_شغّل` | `assistant_stream.resumable.context.ResumableStreamContext.run` | دالة |
| `اسيستانت_تدفق_ريسومابل_يرورس_ريسومابل_تدفق_خطأ` | `assistant_stream.resumable.errors.ResumableStreamError` | دالة |
| `اسيستانت_تدفق_ريسومابل_يرورس_فاليدات_تدفق_يد` | `assistant_stream.resumable.errors.validate_stream_id` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_تدفق_ريسبونس_اسيستانت_تدفق_ريسبونس` | `assistant_stream.serialization.assistant_stream_response.AssistantStreamResponse` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_تدفق_ريسبونس_اسيستانت_تدفق_ريسبونس_تدفق_ريسبونس` | `assistant_stream.serialization.assistant_stream_response.AssistantStreamResponse.stream_response` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ريسبونس` | `assistant_stream.serialization.assistant_transport.AssistantTransportResponse` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير` | `assistant_stream.serialization.assistant_transport.AssistantTransportEncoder` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_جلب_كيباليف_توكين` | `assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.get_keepalive_token` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_جلب_ميديا_نوع` | `assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.get_media_type` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_اسيستانت_ترانسبورت_ينكودير_ينكود_تدفق` | `assistant_stream.serialization.assistant_transport.AssistantTransportEncoder.encode_stream` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ريسبونس` | `assistant_stream.serialization.data_stream.DataStreamResponse` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير` | `assistant_stream.serialization.data_stream.DataStreamEncoder` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_جلب_كيباليف_توكين` | `assistant_stream.serialization.data_stream.DataStreamEncoder.get_keepalive_token` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_جلب_ميديا_نوع` | `assistant_stream.serialization.data_stream.DataStreamEncoder.get_media_type` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_ينكود_تدفق` | `assistant_stream.serialization.data_stream.DataStreamEncoder.encode_stream` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_بيانات_تدفق_ينكودير_ينكود_مقطع` | `assistant_stream.serialization.data_stream.DataStreamEncoder.encode_chunk` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير` | `assistant_stream.serialization.stream_encoder.StreamEncoder` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_جلب_كيباليف_توكين` | `assistant_stream.serialization.stream_encoder.StreamEncoder.get_keepalive_token` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_جلب_ميديا_نوع` | `assistant_stream.serialization.stream_encoder.StreamEncoder.get_media_type` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_تدفق_ينكودير_ينكود_تدفق` | `assistant_stream.serialization.stream_encoder.StreamEncoder.encode_stream` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_ألحق` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.append` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_امسح` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.clear` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_بداية` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.begin` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_سيتل_ويثاوت_يميتينج` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.settle_without_emitting` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_فينيش` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.finish` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_تول_ارجس_سيتل_تول_استدعاء_ارجس_سيتلير_فينيش_افتح` | `assistant_stream.serialization.tool_args_settle.ToolCallArgsSettler.finish_open` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_أضف_س_هيرتبيت` | `assistant_stream.serialization.heartbeat.add_sse_heartbeat` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_أضف_كيباليف` | `assistant_stream.serialization.heartbeat.add_keepalive` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_ريسولف_هيرتبيت_ينتيرفال` | `assistant_stream.serialization.heartbeat.resolve_heartbeat_interval` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ريسبونس` | `assistant_stream.serialization.openai_stream.OpenAIStreamResponse` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير` | `assistant_stream.serialization.openai_stream.OpenAIStreamEncoder` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_جلب_كيباليف_توكين` | `assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.get_keepalive_token` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_جلب_ميديا_نوع` | `assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.get_media_type` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_ينكود_تدفق` | `assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.encode_stream` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_افتح_AI_تدفق_ينكودير_ينكود_مقطع` | `assistant_stream.serialization.openai_stream.OpenAIStreamEncoder.encode_chunk` | دالة |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_جينيرات_وبيني_ستيل_يد` | `assistant_stream.serialization.openai_stream.generate_openai_style_id` | دالة |
| `اسيستانت_تدفق_كويوي_تدفق_كويوي_تدفق` | `assistant_stream.queue_stream.queue_stream` | دالة |
| `اسيستانت_تدفق_كويوي_تدفق_ينكويوي_ثريدساف` | `assistant_stream.queue_stream.enqueue_threadsafe` | دالة |
| `اسيستانت_تدفق_يدينتيفيرس_جينيرات_بريفيكسيد_يد` | `assistant_stream.identifiers.generate_prefixed_id` | دالة |
| `اسيستانت_تدفق_ريسومابل_افتراضي_TTL_MS` | `assistant_stream.resumable.DEFAULT_TTL_MS` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ريسبونس_ريسومابل_تدفق_ID_هيدير` | `assistant_stream.resumable.response.RESUMABLE_STREAM_ID_HEADER` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ريسومابل_تدفق_ID_هيدير` | `assistant_stream.resumable.RESUMABLE_STREAM_ID_HEADER` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_CHUNK` | `assistant_stream.resumable.stores.redis.FIELD_CHUNK` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_ERROR` | `assistant_stream.resumable.stores.redis.FIELD_ERROR` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIELD_FIN` | `assistant_stream.resumable.stores.redis.FIELD_FIN` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIN_DONE` | `assistant_stream.resumable.stores.redis.FIN_DONE` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_FIN_ERROR` | `assistant_stream.resumable.stores.redis.FIN_ERROR` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ألحق_IF_ونتشانجيد_KEY_COUNT` | `assistant_stream.resumable.stores.redis.APPEND_IF_UNCHANGED_KEY_COUNT` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_ألحق_IF_ونتشانجيد_سكريبت` | `assistant_stream.resumable.stores.redis.APPEND_IF_UNCHANGED_SCRIPT` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_احذف_IF_ونتشانجيد_سكريبت` | `assistant_stream.resumable.stores.redis.DELETE_IF_UNCHANGED_SCRIPT` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_KEY_بريفيكس` | `assistant_stream.resumable.stores.redis.DEFAULT_KEY_PREFIX` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_POLL_ينتيرفال_MS` | `assistant_stream.resumable.stores.redis.DEFAULT_POLL_INTERVAL_MS` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_افتراضي_TTL_MS` | `assistant_stream.resumable.stores.redis.DEFAULT_TTL_MS` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_تدفق_START_ID` | `assistant_stream.resumable.stores.redis.STREAM_START_ID` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_فيناليز_IF_ونتشانجيد_KEY_COUNT` | `assistant_stream.resumable.stores.redis.FINALIZE_IF_UNCHANGED_KEY_COUNT` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ريديس_فيناليز_IF_ونتشانجيد_سكريبت` | `assistant_stream.resumable.stores.redis.FINALIZE_IF_UNCHANGED_SCRIPT` | ثابت |
| `اسيستانت_تدفق_ريسومابل_ستوريس_ين_ميموري_افتراضي_TTL_MS` | `assistant_stream.resumable.stores.in_memory.DEFAULT_TTL_MS` | ثابت |
| `اسيستانت_تدفق_ريسومابل_يرورس_افتراضي_TTL_MS` | `assistant_stream.resumable.errors.DEFAULT_TTL_MS` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_اسيستانت_ترانسبورت_SSE_هيرتبيت_LINE` | `assistant_stream.serialization.assistant_transport.SSE_HEARTBEAT_LINE` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_بيانات_تدفق_DATA_تدفق_كيباليف_LINE` | `assistant_stream.serialization.data_stream.DATA_STREAM_KEEPALIVE_LINE` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_تدفق_ينكودير_SSE_هيرتبيت_LINE` | `assistant_stream.serialization.stream_encoder.SSE_HEARTBEAT_LINE` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_DATA_تدفق_كيباليف_LINE` | `assistant_stream.serialization.heartbeat.DATA_STREAM_KEEPALIVE_LINE` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_SSE_هيرتبيت_LINE` | `assistant_stream.serialization.heartbeat.SSE_HEARTBEAT_LINE` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_هيرتبيت_افتراضي_هيرتبيت_ينتيرفال` | `assistant_stream.serialization.heartbeat.DEFAULT_HEARTBEAT_INTERVAL` | ثابت |
| `اسيستانت_تدفق_سيرياليزاتيون_وبيني_تدفق_SSE_هيرتبيت_LINE` | `assistant_stream.serialization.openai_stream.SSE_HEARTBEAT_LINE` | ثابت |
