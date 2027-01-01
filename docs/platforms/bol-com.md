# bol.com API: 2 endpoints with pricing and code examples

Call 2 bol.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bol/product`](../models/bol/product.md) | Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bol%2Fproduct#inspect) |
| [`bol/search`](../models/bol/search.md) | Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bol%2Fsearch#inspect) |

## Quick start

[Preview `bol/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bol%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bol/product", "product_id": "9300000407574438"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
