# SparkFun Electronics Catalog & API: 4 endpoints with pricing and code examples

Call 4 SparkFun Electronics Catalog & endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sparkfun/get-product`](../models/sparkfun/get-product.md) | Looking up complete specifications, description, category hierarchy, price, and availability for a known SparkFun SKU or product page. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=sparkfun%2Fget-product#inspect) |
| [`sparkfun/list-tutorials`](../models/sparkfun/list-tutorials.md) | Finding SparkFun Learn hookup guides, wiring tutorials, and engineering articles for a hardware topic or ecosystem. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sparkfun%2Flist-tutorials#inspect) |
| [`sparkfun/search-categories`](../models/sparkfun/search-categories.md) | Search SparkFun product categories by keyword query and pagination controls to retrieve category names, URLs, breadcrumb paths, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sparkfun%2Fsearch-categories#inspect) |
| [`sparkfun/search-products`](../models/sparkfun/search-products.md) | Finding SparkFun electronics components, development boards, sensors, kits, or robotics parts with live pricing and stock status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sparkfun%2Fsearch-products#inspect) |

## Quick start

[Preview `sparkfun/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sparkfun%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sparkfun/get-product", "identifier": "WRL-20168"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
