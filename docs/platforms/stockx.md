# StockX API: 6 endpoints with pricing and code examples

Call 6 StockX endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`stockx/browse-options`](../models/stockx/browse-options.md) | Look up valid sort ids and brand aliases before calling search_products or browse_products. | about $0.01 per call |
| [`stockx/browse-products`](../models/stockx/browse-products.md) | Walk a catalogue slice by category, brand, size, price range or gender instead of free text. | about $0.01 per call |
| [`stockx/get-price-levels`](../models/stockx/get-price-levels.md) | Market depth for a product or one size variant. | about $0.01 per call |
| [`stockx/get-product`](../models/stockx/get-product.md) | Price and market check for one known product. | about $0.01 per call |
| [`stockx/get-sales`](../models/stockx/get-sales.md) | Recent sale prices for a product or one size. | about $0.01 per call |
| [`stockx/search-products`](../models/stockx/search-products.md) | Find products and their url_key by keyword. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/browse-options"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
