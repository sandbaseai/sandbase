# Amazon Brazil API: 4 endpoints with pricing and code examples

Call 4 Amazon Brazil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`amazon-br/offer`](../models/amazon-br/offer.md) | Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller… | about $0.01 per call |
| [`amazon-br/product`](../models/amazon-br/product.md) | Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper… | about $0.01 per call |
| [`amazon-br/review-summary`](../models/amazon-br/review-summary.md) | Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | about $0.01 per call |
| [`amazon-br/search`](../models/amazon-br/search.md) | Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge,… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/offer"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
