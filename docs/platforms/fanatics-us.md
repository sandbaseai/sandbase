# Fanatics US API: 4 endpoints with pricing and code examples

Call 4 Fanatics US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fanatics/get-product`](../models/fanatics/get-product.md) | Use after search_products or list_products with a result's product_id, or when the user pastes a www.fanatics.com product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fanatics%2Fget-product#inspect) |
| [`fanatics/list-products`](../models/fanatics/list-products.md) | Use when the user wants a team's or league's gear or a department within it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fanatics%2Flist-products#inspect) |
| [`fanatics/list-teams`](../models/fanatics/list-teams.md) | Use to turn a league into team ids for list_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fanatics%2Flist-teams#inspect) |
| [`fanatics/search-products`](../models/fanatics/search-products.md) | Start here when the user names a product, player or team in free text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fanatics%2Fsearch-products#inspect) |

## Quick start

[Preview `fanatics/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fanatics%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fanatics/get-product", "product_id": "2420286"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
