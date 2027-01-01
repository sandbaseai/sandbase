# LeyChile API: 2 endpoints with pricing and code examples

Call 2 LeyChile endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bcn-cl/get-law`](../models/bcn-cl/get-law.md) | Retrieving the official text and metadata of a specific Chilean statute from bcn.cl/leychile/navegar?idNorma=... | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcn-cl%2Fget-law#inspect) |
| [`bcn-cl/search-laws`](../models/bcn-cl/search-laws.md) | Searching Chilean statutes, constitutional texts, labor codes, or decrees by keyword on bcn.cl/leychile. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcn-cl%2Fsearch-laws#inspect) |

## Quick start

[Preview `bcn-cl/get-law` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bcn-cl%2Fget-law) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bcn-cl/get-law", "id_norma": "1140340"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
