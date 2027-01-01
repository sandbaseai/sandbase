# Zara API: 3 endpoints with pricing and code examples

Call 3 Zara endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zara/categories`](../models/zara/categories.md) | Before listing, to find a category_id. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=zara%2Fcategories#inspect) |
| [`zara/listing`](../models/zara/listing.md) | Browsing a category or sale on a country site, or collecting prices. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=zara%2Flisting#inspect) |
| [`zara/product`](../models/zara/product.md) | Price, colours, sizes, fabric or online availability of a product whose reference or address is known. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=zara%2Fproduct#inspect) |

## Quick start

[Preview `zara/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zara%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zara/categories", "contains": "dresses", "country": "us"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
