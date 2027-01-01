# KVK API: 2 endpoints with pricing and code examples

Call 2 KVK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kvk-nl/get-company`](../models/kvk-nl/get-company.md) | Use when you already have an 8-digit Dutch KVK registration number and want its structured official registration record, legal form,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kvk-nl%2Fget-company#inspect) |
| [`kvk-nl/search-companies`](../models/kvk-nl/search-companies.md) | Use when finding Dutch businesses, verifying KVK registration numbers, legal forms (BV/NV/EMZ), addresses, trade names, or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kvk-nl%2Fsearch-companies#inspect) |

## Quick start

[Preview `kvk-nl/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kvk-nl%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kvk-nl/get-company", "kvk_number": "17085815"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
