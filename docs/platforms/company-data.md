# Company Data API: 2 endpoints with pricing and code examples

Call 2 Company Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`company-data/brand-search`](../models/company-data/brand-search.md) | Search for company brands and websites using a brand name, domain, or partial text prefix. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-data%2Fbrand-search#inspect) |
| [`company-data/peers`](../models/company-data/peers.md) | List peer companies and market competitors for a target company domain. | [$0.03 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-data%2Fpeers#inspect) |

## Quick start

[Preview `company-data/brand-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=company-data%2Fbrand-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-data/brand-search", "keyword": "Stripe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
