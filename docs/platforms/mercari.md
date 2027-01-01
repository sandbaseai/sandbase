# Mercari API: 3 endpoints with pricing and code examples

Call 3 Mercari endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mercari/product`](../models/mercari/product.md) | Get one Mercari US or Japan listing by item id or URL: title, description, price, original price, status, condition, brand, category,… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=mercari%2Fproduct#inspect) |
| [`mercari/search`](../models/mercari/search.md) | Search active Mercari US or Japan listings for sale by keyword with optional price-range, condition, category, brand, and sort filters,… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=mercari%2Fsearch#inspect) |
| [`mercari/sold-listings`](../models/mercari/sold-listings.md) | Search Mercari US or Japan sold listings by keyword with optional price-range, condition, category, brand, and sort filters, page by page,… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=mercari%2Fsold-listings#inspect) |

## Quick start

[Preview `mercari/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mercari%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercari/product", "itemId": "m73121443159"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
