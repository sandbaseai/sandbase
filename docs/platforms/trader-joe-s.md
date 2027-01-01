# Trader Joe's API: 5 endpoints with pricing and code examples

Call 5 Trader Joe's endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`trader-joes/product`](../models/trader-joes/product.md) | Get a Trader Joe's product by product ID with name, price, size, description, ingredients, nutrition and dietary tags. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=trader-joes%2Fproduct#inspect) |
| [`trader-joes/search`](../models/trader-joes/search.md) | Search Trader Joe's products by keyword with name, price, size, category and dietary tags, filtered by store and category. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=trader-joes%2Fsearch#inspect) |
| [`traderjoes/product`](../models/traderjoes/product.md) | One Trader Joe's product by SKU as published for a store: price, size, availability, description, category path, images, full nutrition… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=traderjoes%2Fproduct#inspect) |
| [`traderjoes/search`](../models/traderjoes/search.md) | Search Trader Joe's products available at one store by keyword: SKU, title, shelf price (USD), pack size, availability flag, category path… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=traderjoes%2Fsearch#inspect) |
| [`traderjoes/stores`](../models/traderjoes/stores.md) | Trader Joe's stores near a US ZIP code: store code (used by search and product), address, coordinates, distance, phone, weekly hours and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=traderjoes%2Fstores#inspect) |

## Quick start

[Preview `trader-joes/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trader-joes%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trader-joes/product", "product_id": "097234"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
