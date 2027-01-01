# Fundable API: 3 endpoints with pricing and code examples

Call 3 Fundable endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fundable/deals`](../models/fundable/deals.md) | Search and filter funding rounds by company, investor, and round details | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=fundable%2Fdeals#inspect) |
| [`fundable/industry-search`](../models/fundable/industry-search.md) | Search industries and super categories by name | [$0 per run](https://sandbaseai.github.io/cli/?model=fundable%2Findustry-search#inspect) |
| [`fundable/location-search`](../models/fundable/location-search.md) | Search locations by name and optionally filter by type | [$0 per run](https://sandbaseai.github.io/cli/?model=fundable%2Flocation-search#inspect) |

## Quick start

[Preview `fundable/deals` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fundable%2Fdeals) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fundable/deals"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
