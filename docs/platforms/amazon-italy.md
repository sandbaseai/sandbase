# Amazon Italy API: 4 endpoints with pricing and code examples

Call 4 Amazon Italy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-it/offer`](../models/amazon-it/offer.md) | Get the featured buy-box offer for one Amazon.it ASIN or product URL: EUR price, list price and discount, stock state and text, seller and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-it%2Foffer#inspect) |
| [`amazon-it/product`](../models/amazon-it/product.md) | Get public Amazon.it product details by ASIN or URL: title, brand, EUR price and list price, stock text, buy-box seller and shipper… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-it%2Fproduct#inspect) |
| [`amazon-it/review-summary`](../models/amazon-it/review-summary.md) | Get the review summary the public Amazon.it product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-it%2Freview-summary#inspect) |
| [`amazon-it/search`](../models/amazon-it/search.md) | Search Amazon.it by keyword and return one result page: ASIN, title, EUR price and struck list price, rating and rating count, Prime… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-it%2Fsearch#inspect) |

## Quick start

[Preview `amazon-it/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-it%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-it/offer", "asin": "B07MW7V3Y7"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
