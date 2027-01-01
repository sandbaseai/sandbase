# EDINET API: 1 endpoints with pricing and code examples

Call 1 EDINET endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`edinet/documents`](../models/edinet/documents.md) | List the corporate disclosure documents filed with Japan's EDINET on a given date, with document ID, filer, document type, period and… | [variable (reference: $1e-05)](https://sandbaseai.github.io/cli/?model=edinet%2Fdocuments#inspect) |

## Quick start

[Preview `edinet/documents` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=edinet%2Fdocuments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "edinet/documents", "date": "2026-11-10"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
