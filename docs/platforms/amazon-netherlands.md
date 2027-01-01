# Amazon Netherlands API: 4 endpoints with pricing and code examples

Call 4 Amazon Netherlands endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-nl/offer`](../models/amazon-nl/offer.md) | Get the featured buy-box offer for one Amazon.nl ASIN or product URL: EUR price, list price and discount, stock state and text, seller and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-nl%2Foffer#inspect) |
| [`amazon-nl/product`](../models/amazon-nl/product.md) | Get public Amazon.nl product details by ASIN or URL: title, brand, EUR price and list price, stock text, buy-box seller and shipper… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-nl%2Fproduct#inspect) |
| [`amazon-nl/review-summary`](../models/amazon-nl/review-summary.md) | Get the review summary the public Amazon.nl product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-nl%2Freview-summary#inspect) |
| [`amazon-nl/search`](../models/amazon-nl/search.md) | Search Amazon.nl by keyword and return one result page: ASIN, title, EUR price and list price, rating and rating count, Prime badge,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-nl%2Fsearch#inspect) |

## Quick start

[Preview `amazon-nl/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-nl%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-nl/offer", "asin": "B09B8X9RGM"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
