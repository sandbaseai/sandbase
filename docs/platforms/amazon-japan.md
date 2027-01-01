# Amazon Japan API: 5 endpoints with pricing and code examples

Call 5 Amazon Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-co-jp/offer`](../models/amazon-co-jp/offer.md) | Get the featured buy-box offer for one Amazon.co.jp ASIN or product URL: JPY price, list price and discount, stock state and text, seller… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-jp%2Foffer#inspect) |
| [`amazon-co-jp/product`](../models/amazon-co-jp/product.md) | Get public Amazon.co.jp product details by ASIN or URL: title, brand, JPY price and list price for delivery to Tokyo 100-0001, stock text,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-jp%2Fproduct#inspect) |
| [`amazon-co-jp/review-summary`](../models/amazon-co-jp/review-summary.md) | Get the review summary the public Amazon.co.jp product page shows: average rating, rating count, the 5-to-1 star histogram and the top… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-jp%2Freview-summary#inspect) |
| [`amazon-co-jp/search`](../models/amazon-co-jp/search.md) | Search Amazon.co.jp by keyword and return one result page: ASIN, title, JPY price and list price for delivery to Tokyo 100-0001, rating… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-jp%2Fsearch#inspect) |
| [`amazon-co-jp/suggestions`](../models/amazon-co-jp/suggestions.md) | Return Amazon.co.jp's public keyword autocomplete suggestions for a search prefix. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-co-jp%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-co-jp/offer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-co-jp%2Foffer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-co-jp/offer", "asin": "B0C93G2M83"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
