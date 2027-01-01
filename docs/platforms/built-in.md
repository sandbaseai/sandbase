# Built In API: 1 endpoints with pricing and code examples

Call 1 Built In endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`builtin/suggest-job-titles`](../models/builtin/suggest-job-titles.md) | Returns up to 10 autocomplete suggestions for job title searches, matching the query prefix against Built In's job title index. Useful for… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=builtin%2Fsuggest-job-titles#inspect) |

## Quick start

[Preview `builtin/suggest-job-titles` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=builtin%2Fsuggest-job-titles) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "builtin/suggest-job-titles", "query": "software engineer"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
