# FloatChat Global — API reference

Base path: `/api/v1`. Interactive OpenAPI documentation: `/docs` on the FastAPI server. JSON requests use `Content-Type: application/json`. If `FLOATCHAT_API_KEY` is configured, protected endpoints require `X-API-Key`. Health is public.

## Endpoints
| Method | Path | Request | Response |
|---|---|---|---|
| POST | /chat | question, optional session_id | session_id, answer, intent, data, visualization |
| POST | /ocean-data | Query | rows, returned, possibly_truncated, scope |
| POST | /floats | Query | Query result plus float_ids |
| POST | /profiles | Query | Query result plus profile_count |
| POST | /analytics | Query | count, mean, min, max, possibly_truncated, scope |
| POST | /visualization | Query; kind query parameter | kind, x, y, reverse_y, points, truncated, query_possibly_truncated |
| POST | /exports | Query | CSV attachment; X-Possibly-Truncated header |
| GET | /sync-status | None | status and available sync timestamps, duration, changes |
| GET | /health | None | status and scope (API liveness only) |

## Query request
```json
{"parameter":"TEMP","start":"2020-01-01","end":"2021-01-01","south":-20,"north":20,"west":60,"east":100,"min_pressure":0,"max_pressure":1000,"limit":1000}
```
Only parameter is required (uppercase variable identifier). Start is inclusive, end exclusive. Default bounds are global, pressure 0–12000 dbar, limit 1000 (API maximum 10000). West greater than east crosses the antimeridian. Unknown fields are rejected. Exact float ID is not currently a query filter.

```bash
curl -X POST http://localhost:8000/api/v1/ocean-data \
  -H 'Content-Type: application/json' \
  -H "X-API-Key: $FLOATCHAT_API_KEY" \
  -d '{"parameter":"TEMP","limit":10}'
```

Chat example: `{"question":"Show temperature profiles in the Indian Ocean in 2020"}`. Reuse returned session_id for follow-ups; expired/unknown sessions return 404. Sessions are in memory. Visualization kinds: scatter, profile, map; maximum 2000 plotted points. CSV is bounded by the same query limit; an empty result may have an empty body. A true truncation flag means the limit was reached, not proof more rows exist.

Expect 401 for invalid configured API key, 422 for request validation errors and 429 for rate limiting. Consult generated OpenAPI and server logs for other errors. Health does not check GDAC, Qwen or database readiness. No streaming chat or full-population aggregation is currently exposed.
