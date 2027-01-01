# Amazon Brazil API: 4 endpoints with pricing and code examples

Call 4 Amazon Brazil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-br/offer`](../models/amazon-br/offer.md) | Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-br%2Foffer#inspect) |
| [`amazon-br/product`](../models/amazon-br/product.md) | Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-br%2Fproduct#inspect) |
| [`amazon-br/review-summary`](../models/amazon-br/review-summary.md) | Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-br%2Freview-summary#inspect) |
| [`amazon-br/search`](../models/amazon-br/search.md) | Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-br%2Fsearch#inspect) |

## Quick start

[Preview `amazon-br/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-br%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/offer", "asin": "B09B8VGCR8"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
