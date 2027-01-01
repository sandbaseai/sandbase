# Amazon Spain API: 5 endpoints with pricing and code examples

Call 5 Amazon Spain endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-es/offer`](../models/amazon-es/offer.md) | Get the featured buy-box offer for one Amazon.es ASIN or product URL: EUR price, list price and discount, stock state and text, seller and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-es%2Foffer#inspect) |
| [`amazon-es/product`](../models/amazon-es/product.md) | Get public Amazon.es product details by ASIN or URL: title, brand, EUR price and list price, stock text, buy-box seller and shipper… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-es%2Fproduct#inspect) |
| [`amazon-es/review-summary`](../models/amazon-es/review-summary.md) | Get the review summary the public Amazon.es product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-es%2Freview-summary#inspect) |
| [`amazon-es/search`](../models/amazon-es/search.md) | Search Amazon.es by keyword and return one result page: ASIN, title, EUR price and list price, rating and rating count, Prime badge,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-es%2Fsearch#inspect) |
| [`amazon-es/suggestions`](../models/amazon-es/suggestions.md) | Keyword autocomplete for the Amazon.es search box: the KEYWORD suggestions Amazon returns for a prefix (value, ref tag and a ready search… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-es%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-es/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-es%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-es/offer", "asin": "B08G9B22QS"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
