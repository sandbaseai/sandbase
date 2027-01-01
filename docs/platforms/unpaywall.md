# Unpaywall API: 1 endpoints with pricing and code examples

Call 1 Unpaywall endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`unpaywall/get`](../models/unpaywall/get.md) | Use when you have a scholarly DOI and need its open-access status (gold, green, hybrid, bronze, closed), direct PDF URL, repository… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=unpaywall%2Fget#inspect) |

## Quick start

[Preview `unpaywall/get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=unpaywall%2Fget) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "unpaywall/get", "doi": "10.1038/nature12373"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
