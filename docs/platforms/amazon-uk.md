# Amazon UK API: 5 endpoints with pricing and code examples

Call 5 Amazon UK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-co-uk/offer`](../models/amazon-co-uk/offer.md) | Get the featured buy-box offer for one Amazon.co.uk ASIN or product URL: GBP price, list price and discount, stock state and text, seller… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-uk%2Foffer#inspect) |
| [`amazon-co-uk/product`](../models/amazon-co-uk/product.md) | Get public Amazon.co.uk product details by ASIN or URL: title, brand, GBP price and list price, stock text, buy-box seller and shipper… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-uk%2Fproduct#inspect) |
| [`amazon-co-uk/review-summary`](../models/amazon-co-uk/review-summary.md) | Get the review summary the public Amazon.co.uk product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-uk%2Freview-summary#inspect) |
| [`amazon-co-uk/search`](../models/amazon-co-uk/search.md) | Search Amazon.co.uk by keyword and return one result page: ASIN, title, GBP price and list price, rating and rating count, Prime badge,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-uk%2Fsearch#inspect) |
| [`amazon-co-uk/suggestions`](../models/amazon-co-uk/suggestions.md) | Return Amazon.co.uk's public keyword autocomplete suggestions for a search prefix. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-uk%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-co-uk/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-co-uk%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-co-uk/offer", "asin": "B09B96TG33"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
