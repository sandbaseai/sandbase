# ERIC API: 2 endpoints with pricing and code examples

Call 2 ERIC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ed-gov/get-record`](../models/ed-gov/get-record.md) | Fetching full metadata, abstract, authors, subjects, and publication details for a known ERIC document ID. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ed-gov%2Fget-record#inspect) |
| [`ed-gov/search-records`](../models/ed-gov/search-records.md) | Finding peer-reviewed education research papers, policy reports, and literature reviews in ERIC. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ed-gov%2Fsearch-records#inspect) |

## Quick start

[Preview `ed-gov/get-record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ed-gov%2Fget-record) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ed-gov/get-record", "id": "EJ632998"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
