# Woot API: 3 endpoints with pricing and code examples

Call 3 Woot endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`woot/list-category-offers`](../models/woot/list-category-offers.md) | Browse what Woot currently sells in a department, or its biggest discounts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=woot%2Flist-category-offers#inspect) |
| [`woot/list-daily-deals`](../models/woot/list-daily-deals.md) | The user asks what Woot's deal of the day is, or what is featured on Woot today. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=woot%2Flist-daily-deals#inspect) |
| [`woot/search-offers`](../models/woot/search-offers.md) | Search Woot offers by keyword. Retrieve matching items with pricing, discount rates, condition, and reviews using category and inventory… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=woot%2Fsearch-offers#inspect) |

## Quick start

[Preview `woot/list-category-offers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=woot%2Flist-category-offers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "woot/list-category-offers", "category": "all"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
