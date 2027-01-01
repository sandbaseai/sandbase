# Amazon Australia API: 5 endpoints with pricing and code examples

Call 5 Amazon Australia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-com-au/bestsellers`](../models/amazon-com-au/bestsellers.md) | List the current best-selling products of an Amazon.com.au department or browse node. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-au%2Fbestsellers#inspect) |
| [`amazon-com-au/product`](../models/amazon-com-au/product.md) | Look up one Amazon.com.au listing by ASIN or product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-au%2Fproduct#inspect) |
| [`amazon-com-au/reviews`](../models/amazon-com-au/reviews.md) | Retrieve customer review text, rating, date, verified-buy status and source links for an Amazon.com.au ASIN. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-au%2Freviews#inspect) |
| [`amazon-com-au/search`](../models/amazon-com-au/search.md) | Find Amazon.com.au products and their ASINs for a keyword; follow up with product or reviews. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-au%2Fsearch#inspect) |
| [`amazon-com-au/suggestions`](../models/amazon-com-au/suggestions.md) | Expand or correct a shopping keyword before searching Amazon.com.au. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-au%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-com-au/bestsellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-com-au%2Fbestsellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-com-au/bestsellers", "department": "electronics"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
