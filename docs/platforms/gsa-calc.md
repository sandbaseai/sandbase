# GSA CALC+ API: 1 endpoints with pricing and code examples

Call 1 GSA CALC+ endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gsa/search-ceiling-rates`](../models/gsa/search-ceiling-rates.md) | Search GSA MAS awarded labor category hourly ceiling rates, vendor details, and contracts by keyword, education level, experience, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gsa%2Fsearch-ceiling-rates#inspect) |

## Quick start

[Preview `gsa/search-ceiling-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gsa%2Fsearch-ceiling-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gsa/search-ceiling-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
