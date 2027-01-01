# eBay API: 12 endpoints with pricing and code examples

Call 12 eBay endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ebay/accepted-offers`](../models/ebay/accepted-offers.md) | Retrieve completed eBay sales and accepted Best Offer amounts for a search keyword. | [variable (reference: $0.003)](https://sandbaseai.github.io/cli/?model=ebay%2Faccepted-offers#inspect) |
| [`ebay/categories`](../models/ebay/categories.md) | List eBay marketplace categories filtered by regional site, tree level, parent category, or keyword. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ebay%2Fcategories#inspect) |
| [`ebay/product`](../models/ebay/product.md) | Get an eBay product by product ID: title, price, condition, quantity sold, item specifics, media, shipping, returns and seller details. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=ebay%2Fproduct#inspect) |
| [`ebay/product-reviews`](../models/ebay/product-reviews.md) | List customer reviews, rating breakdowns, and aggregate scores for an eBay catalog item using its product identifier. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=ebay%2Fproduct-reviews#inspect) |
| [`ebay/reviews`](../models/ebay/reviews.md) | Retrieve buyer feedback and review entries for specific eBay listings using a seller username and numeric item identifier. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ebay%2Freviews#inspect) |
| [`ebay/search`](../models/ebay/search.md) | Search eBay listings by keyword with price, condition, shipping, bids, time left and seller, plus condition, format, price and location… | [$0.015 per call](https://sandbaseai.github.io/cli/?model=ebay%2Fsearch#inspect) |
| [`ebay/search-suggest`](../models/ebay/search-suggest.md) | Get autocomplete search suggestions from eBay based on a partial or full search term. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ebay%2Fsearch-suggest#inspect) |
| [`ebay/seller-feedback`](../models/ebay/seller-feedback.md) | Look up feedback comments, detailed seller ratings, and historical score metrics for an eBay seller by username. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-feedback#inspect) |
| [`ebay/seller-listings`](../models/ebay/seller-listings.md) | List active items offered by an eBay seller using their username, returning item details, prices, conditions, and listing formats. | [variable (reference: $0.00213)](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-listings#inspect) |
| [`ebay/seller-sold`](../models/ebay/seller-sold.md) | List items sold by an eBay seller based on their received feedback records. Takes a seller username or store link with optional keyword… | [$0.003583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-sold#inspect) |
| [`ebay/sold-listings`](../models/ebay/sold-listings.md) | Retrieve recently sold eBay listings for any keyword with optional price-range, condition, category, sold-date, and sort filters, page by… | [variable (reference: $0.003)](https://sandbaseai.github.io/cli/?model=ebay%2Fsold-listings#inspect) |
| [`ebay/store`](../models/ebay/store.md) | List product listings from a specific eBay seller using their account username. Filter results by localized eBay domains and navigate… | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ebay%2Fstore#inspect) |

## Quick start

[Preview `ebay/accepted-offers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ebay%2Faccepted-offers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/accepted-offers", "query": "Gibson Les Paul Standard 60s"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
