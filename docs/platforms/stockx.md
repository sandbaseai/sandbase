# StockX API: 6 endpoints with pricing and code examples

Call 6 StockX endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stockx/browse-options`](../models/stockx/browse-options.md) | Look up valid sort ids and brand aliases before calling search_products or browse_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fbrowse-options#inspect) |
| [`stockx/browse-products`](../models/stockx/browse-products.md) | Walk a catalogue slice by category, brand, size, price range or gender instead of free text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fbrowse-products#inspect) |
| [`stockx/get-price-levels`](../models/stockx/get-price-levels.md) | Market depth for a product or one size variant. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fget-price-levels#inspect) |
| [`stockx/get-product`](../models/stockx/get-product.md) | Price and market check for one known product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fget-product#inspect) |
| [`stockx/get-sales`](../models/stockx/get-sales.md) | Recent sale prices for a product or one size. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fget-sales#inspect) |
| [`stockx/search-products`](../models/stockx/search-products.md) | Find products and their url_key by keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stockx%2Fsearch-products#inspect) |

## Quick start

[Preview `stockx/browse-options` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stockx%2Fbrowse-options) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/browse-options"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
