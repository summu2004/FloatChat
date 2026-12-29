# AI module
Python 3.10+. Uses standard library and the existing database module (DuckDB/PyArrow). Set QWEN_BASE_URL to the OpenAI-compatible API base including /v1, QWEN_MODEL, and optionally QWEN_API_KEY. The endpoint must support JSON response_format.

```python
from ai.orchestrator import Orchestrator
from ai.rag.retriever import Retriever
assistant = Orchestrator(retriever=Retriever('knowledge'))
result = assistant.chat('Show temperature in the Indian Ocean in 2020')
```
One orchestrator per session. Dates are exclusive at the end. Results are bounded observations, not unbiased samples. Exact float lookup, polygons, full-population aggregations and global deduplication need database extensions. RAG is optional lexical retrieval over local text, not neural embeddings. No live Qwen or database tests performed. CSV export and chart helpers are callable by the backend; no arbitrary filesystem writes. Backend should serialize datetime values and enforce authentication, rate limits and query deadlines.
