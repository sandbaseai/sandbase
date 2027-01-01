# Costco Canada API: 5 endpoints with pricing and code examples

Call 5 Costco Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`costco-ca/check-stock`](../models/costco-ca/check-stock.md) | Is this item in stock near a Canadian postal code or at a given Costco, when would it arrive, and what does the warehouse charge. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=costco-ca%2Fcheck-stock#inspect) |
| [`costco-ca/find-warehouses`](../models/costco-ca/find-warehouses.md) | Finding a Canadian Costco, its hours or its services, or the warehouse number for search_products and check_stock. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=costco-ca%2Ffind-warehouses#inspect) |
| [`costco-ca/get-product`](../models/costco-ca/get-product.md) | Checking one Costco Canada product: its current price, offer end date, specifications or variants. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=costco-ca%2Fget-product#inspect) |
| [`costco-ca/list-categories`](../models/costco-ca/list-categories.md) | Before a category search when the slug is not known. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=costco-ca%2Flist-categories#inspect) |
| [`costco-ca/search-products`](../models/costco-ca/search-products.md) | Finding or comparing products and prices at Costco in Canada, reading a whole category, or listing everything on offer (on_offer alone). | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=costco-ca%2Fsearch-products#inspect) |

## Quick start

[Preview `costco-ca/check-stock` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=costco-ca%2Fcheck-stock) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "costco-ca/check-stock", "item_number": "4272377"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
