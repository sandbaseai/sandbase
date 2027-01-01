# Target API: 3 endpoints with pricing and code examples

Call 3 Target endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`target/product`](../models/target/product.md) | Fetch a Target.com product by URL and get title, price, brand, rating, description, and images in one normalized response. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=target%2Fproduct#inspect) |
| [`target/reviews`](../models/target/reviews.md) | Pull a page of 10 customer reviews for any Target.com product by URL, newest first or by helpfulness or rating: rating, title, text, date,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=target%2Freviews#inspect) |
| [`target/search`](../models/target/search.md) | Search Target products by keyword with TCIN, brand, price, sale price, rating, reviews and pickup, delivery and shipping availability. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=target%2Fsearch#inspect) |

## Quick start

[Preview `target/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=target%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "target/product", "url": "https://www.target.com/p/mr-coffee-12c-programmable-drip-coffee-maker-stainless-steel-finish/-/A-91863920"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
