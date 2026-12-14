# bol.com API: 2 endpoints with pricing and code examples

Call 2 bol.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`bol/product`](../models/bol/product.md) | Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery… | about $0.01 per call |
| [`bol/search`](../models/bol/search.md) | Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bol/product"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
