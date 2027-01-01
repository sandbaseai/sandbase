# endoflife.date API: 3 endpoints with pricing and code examples

Call 3 endoflife.date endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`endoflife-date/product`](../models/endoflife-date/product.md) | Answer lifecycle questions across a product's versions: which versions are still supported, when a version reaches end of life, the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=endoflife-date%2Fproduct#inspect) |
| [`endoflife-date/products`](../models/endoflife-date/products.md) | Find the endoflife.date product name for a technology (`postgres` → `postgresql`), or list every tracked product in a category such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=endoflife-date%2Fproducts#inspect) |
| [`endoflife-date/release`](../models/endoflife-date/release.md) | Answer a single-version question such as "is Python 3.9 still supported?" or "when does Ubuntu 22.04 reach end of life?". | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=endoflife-date%2Frelease#inspect) |

## Quick start

[Preview `endoflife-date/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=endoflife-date%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "endoflife-date/product", "product": "python"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
