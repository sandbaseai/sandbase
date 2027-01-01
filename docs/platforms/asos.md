# ASOS API: 2 endpoints with pricing and code examples

Call 2 ASOS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`asos/product`](../models/asos/product.md) | Fetch an ASOS product by URL from any of its 11 country stores and get title, price, brand, colour, description, images, and per-size… | [variable (reference: $0.0009)](https://sandbaseai.github.io/cli/?model=asos%2Fproduct#inspect) |
| [`asos/search`](../models/asos/search.md) | Search ASOS by keyword in any of its 11 country stores with optional sort, price-range, and page filters and get title, price, brand, and… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=asos%2Fsearch#inspect) |

## Quick start

[Preview `asos/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=asos%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "asos/product", "url": "https://www.asos.com/pullbear/pullbear-casual-trainers-in-white/prd/211299341"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
