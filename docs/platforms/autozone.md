# AutoZone API: 3 endpoints with pricing and code examples

Call 3 AutoZone endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`autozone/product`](../models/autozone/product.md) | Get an AutoZone part by product ID with brand, part number, price, specifications, warranty, vehicle fitment and store availability. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=autozone%2Fproduct#inspect) |
| [`autozone/scrape/category`](../models/autozone/scrape/category.md) | Extract product listings from an AutoZone category page URL with pagination and preferred-store pricing. | [$0.012 per call](https://sandbaseai.github.io/cli/?model=autozone%2Fscrape%2Fcategory#inspect) |
| [`autozone/search`](../models/autozone/search.md) | Search AutoZone auto parts by keyword, optionally for a specific vehicle and store, with part number, brand, price, rating and availability. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=autozone%2Fsearch#inspect) |

## Quick start

[Preview `autozone/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=autozone%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "autozone/product", "product_id": "992113"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
