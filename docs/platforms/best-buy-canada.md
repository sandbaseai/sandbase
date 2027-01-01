# Best Buy Canada API: 5 endpoints with pricing and code examples

Call 5 Best Buy Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bestbuy-ca/check-stock`](../models/bestbuy-ca/check-stock.md) | Is this product in stock online, or for pickup near a Canadian postal code or at a given store, and when would it arrive. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bestbuy-ca%2Fcheck-stock#inspect) |
| [`bestbuy-ca/find-stores`](../models/bestbuy-ca/find-stores.md) | Finding a Canadian Best Buy, its hours, or the store number for check_stock. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bestbuy-ca%2Ffind-stores#inspect) |
| [`bestbuy-ca/get-product`](../models/bestbuy-ca/get-product.md) | Checking one Best Buy Canada product: its current price, sale end, seller, condition or specifications. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bestbuy-ca%2Fget-product#inspect) |
| [`bestbuy-ca/list-categories`](../models/bestbuy-ca/list-categories.md) | Getting the category_id for search_products. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=bestbuy-ca%2Flist-categories#inspect) |
| [`bestbuy-ca/search-products`](../models/bestbuy-ca/search-products.md) | Finding or comparing products, prices and online stock at Best Buy in Canada. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bestbuy-ca%2Fsearch-products#inspect) |

## Quick start

[Preview `bestbuy-ca/check-stock` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bestbuy-ca%2Fcheck-stock) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy-ca/check-stock", "sku": "15632604"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
