# Best Buy API: 12 endpoints with pricing and code examples

Call 12 Best Buy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`best-buy/product`](../models/best-buy/product.md) | Fetch a BestBuy.com product by URL and get title, price, brand, model, UPC, rating, description, and images in one normalized response. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=best-buy%2Fproduct#inspect) |
| [`best-buy/reviews`](../models/best-buy/reviews.md) | Pull a page of 10 customer reviews for any BestBuy.com product by URL, newest first or by relevance, helpfulness, or rating: rating,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=best-buy%2Freviews#inspect) |
| [`best-buy/search`](../models/best-buy/search.md) | Search BestBuy.com by keyword with optional sort, price-range, and page filters and get title, price, rating, and brand for each product… | [variable (reference: $0.0009)](https://sandbaseai.github.io/cli/?model=best-buy%2Fsearch#inspect) |
| [`bestbuy/availability`](../models/bestbuy/availability.md) | Get shipping, delivery and pickup promises for a SKU, ZIP code and store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Favailability#inspect) |
| [`bestbuy/pricing`](../models/bestbuy/pricing.md) | Get displayed US pricing, condition and mobile-contract terms. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fpricing#inspect) |
| [`bestbuy/product`](../models/bestbuy/product.md) | Get public Bestbuy product details, displayed price, images, variants and review totals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fproduct#inspect) |
| [`bestbuy/review-summary`](../models/bestbuy/review-summary.md) | Get the displayed rating and count; individual review text is not included. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Freview-summary#inspect) |
| [`bestbuy/reviews`](../models/bestbuy/reviews.md) | Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Freviews#inspect) |
| [`bestbuy/search`](../models/bestbuy/search.md) | Fetch one search page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fsearch#inspect) |
| [`bestbuy/stores`](../models/bestbuy/stores.md) | Find nearby open Best Buy stores by US ZIP code with names, street addresses, dated sales hours and distances in miles; use store_id for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fstores#inspect) |
| [`bestbuy/suggestions`](../models/bestbuy/suggestions.md) | Get autocomplete suggestions for a search prefix. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fsuggestions#inspect) |
| [`bestbuy/variations`](../models/bestbuy/variations.md) | List product variants and their attributes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bestbuy%2Fvariations#inspect) |

## Quick start

[Preview `best-buy/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=best-buy%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "best-buy/product", "url": "https://www.bestbuy.com/product/apple-airpods-5-true-wireless-active-noise-cancelling-earbuds-with-wireless-charging-case-white/JJGCQP634G/sku/6376564"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
