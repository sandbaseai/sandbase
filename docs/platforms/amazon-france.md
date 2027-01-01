# Amazon France API: 3 endpoints with pricing and code examples

Call 3 Amazon France endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-fr/product`](../models/amazon-fr/product.md) | You have an ASIN or an amazon.fr product URL and want the current offer, stock and delivery promise, optionally for a specific French… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-fr%2Fproduct#inspect) |
| [`amazon-fr/search`](../models/amazon-fr/search.md) | Find amazon.fr products by keyword before reading one with `product`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-fr%2Fsearch#inspect) |
| [`amazon-fr/suggestions`](../models/amazon-fr/suggestions.md) | Expand or correct a shopper's partial query before calling `search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-fr%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-fr/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-fr%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-fr/product", "asin": "B0GFBS22KN"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
