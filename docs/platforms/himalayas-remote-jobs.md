# Himalayas Remote Jobs API: 2 endpoints with pricing and code examples

Call 2 Himalayas Remote Jobs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`himalayas/list-jobs`](../models/himalayas/list-jobs.md) | Listing recent remote jobs on Himalayas with cursor pagination. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=himalayas%2Flist-jobs#inspect) |
| [`himalayas/search-jobs`](../models/himalayas/search-jobs.md) | Searching remote tech roles on Himalayas by skill, title, or company keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=himalayas%2Fsearch-jobs#inspect) |

## Quick start

[Preview `himalayas/list-jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=himalayas%2Flist-jobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "himalayas/list-jobs"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
