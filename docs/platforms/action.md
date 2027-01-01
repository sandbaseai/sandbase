# Action API: 3 endpoints with pricing and code examples

Call 3 Action endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`action/product`](../models/action/product.md) | Details, specs and EANs of a known Action article, or its price in another market (the article number is shared across markets). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=action%2Fproduct#inspect) |
| [`action/search`](../models/action/search.md) | Finding Action products and prices by keyword in a given country; pass `product_id` and the same `country` to `product` for specifications… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=action%2Fsearch#inspect) |
| [`action/weekly-deals`](../models/action/weekly-deals.md) | Listing what is on offer at Action this week in a country. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=action%2Fweekly-deals#inspect) |

## Quick start

[Preview `action/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=action%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "action/product", "product_id": "3203856"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
