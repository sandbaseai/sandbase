# Coupang API: 5 endpoints with pricing and code examples

Call 5 Coupang endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coupang/best-sellers`](../models/coupang/best-sellers.md) | List top-ranked products in specific Coupang Taiwan categories along with pricing, stock status, and Rocket delivery indicators. | [$0.042605 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=coupang%2Fbest-sellers#inspect) |
| [`coupang/category-products`](../models/coupang/category-products.md) | List products from a top-level category on Coupang Korea by category identifier. | [$0.044646 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=coupang%2Fcategory-products#inspect) |
| [`coupang/product-detail`](../models/coupang/product-detail.md) | Look up listing details, stock status, seller data, and historical price records for a Coupang Korea item using a URL or item identifiers. | [$0.003666 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=coupang%2Fproduct-detail#inspect) |
| [`coupang/ranking`](../models/coupang/ranking.md) | List popular items, recent price drops, or listings below their usual prices on Coupang Korea. Filter by list type and paginate through… | [$0.044646 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=coupang%2Franking#inspect) |
| [`coupang/search`](../models/coupang/search.md) | Search product listings on Coupang Taiwan by keyword with pricing in New Taiwan dollars, product identifiers, images, and links. | [$0.0375 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=coupang%2Fsearch#inspect) |

## Quick start

[Preview `coupang/best-sellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coupang%2Fbest-sellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/best-sellers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
