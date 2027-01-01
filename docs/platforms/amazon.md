# Amazon API: 26 endpoints with pricing and code examples

Call 26 Amazon endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Amazon in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Amazon%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon/asins`](../models/amazon/asins.md) | Look up to 10 Amazon products in one call by ASIN (title, brand, price, ratings, images, and attributes) as normalized JSON. | [variable (reference: $0.0033)](https://sandbaseai.github.io/cli/?model=amazon%2Fasins#inspect) |
| [`amazon/autocomplete`](../models/amazon/autocomplete.md) | Get Amazon search box suggestions for a partial keyword, optionally for a specific Amazon domain and department. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fautocomplete#inspect) |
| [`amazon/best-sellers`](../models/amazon/best-sellers.md) | Get the Amazon Best Sellers list for a category path in a chosen marketplace country, with rank, title, price, rating and ASIN, page by… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fbest-sellers#inspect) |
| [`amazon/bulk-search-volume`](../models/amazon/bulk-search-volume.md) | Look up estimated search volume for up to 20 search terms on the Amazon US store. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fbulk-search-volume#inspect) |
| [`amazon/categories`](../models/amazon/categories.md) | List one tier of the Amazon US Best Sellers category tree per request using an optional parent category identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fcategories#inspect) |
| [`amazon/category-products`](../models/amazon/category-products.md) | Get paginated Amazon products for a numeric category node in a selected country marketplace, with configurable result sorting. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fcategory-products#inspect) |
| [`amazon/deals`](../models/amazon/deals.md) | List today's Amazon deals for one marketplace and get ASIN, title, deal price, list price, discount, deal type, badge and image for each… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=amazon%2Fdeals#inspect) |
| [`amazon/fresh`](../models/amazon/fresh.md) | Search Amazon Fresh grocery products for a delivery ZIP code, with title, price, unit price, rating and availability. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=amazon%2Ffresh#inspect) |
| [`amazon/keyword-intersections`](../models/amazon/keyword-intersections.md) | Get shared search keywords and rank positions for 2 to 10 Amazon ASINs. Evaluates overlapping keywords from each product's 200… | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fkeyword-intersections#inspect) |
| [`amazon/offers`](../models/amazon/offers.md) | List every offer for one Amazon product by ASIN or product URL, the Buy Box first and then the other sellers, and get price, condition,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=amazon%2Foffers#inspect) |
| [`amazon/pharmacy-product`](../models/amazon/pharmacy-product.md) | Retrieve medication details, dosage forms, variant combinations, and supply options by ASIN. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fpharmacy-product#inspect) |
| [`amazon/pharmacy-search`](../models/amazon/pharmacy-search.md) | Search Amazon Pharmacy for medications using keywords, category filters, and delivery zip codes. Retrieve product listings with drug… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fpharmacy-search#inspect) |
| [`amazon/product`](../models/amazon/product.md) | Get an Amazon product by ASIN: title, brand, price, rating, reviews, images, variants, availability, purchase options, about-this-item and… | [$0.015 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct#inspect) |
| [`amazon/product-competitors`](../models/amazon/product-competitors.md) | Look up competing product ASINs and keyword-overlap metrics for a given Amazon US item. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct-competitors#inspect) |
| [`amazon/product-detail`](../models/amazon/product-detail.md) | Get details for an Amazon product identified by ASIN in a selected country marketplace. Use it to look up a known listing for catalog… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct-detail#inspect) |
| [`amazon/product-stock`](../models/amazon/product-stock.md) | Look up current Buy Box inventory levels for an Amazon item using its product link or ASIN. | [$0.008396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct-stock#inspect) |
| [`amazon/promotion`](../models/amazon/promotion.md) | Get promotion terms, schedules, savings, and qualifying products from an Amazon promotion page using a promotion ID. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fpromotion#inspect) |
| [`amazon/rank-overview`](../models/amazon/rank-overview.md) | Look up organic keyword ranking metrics and estimated search volume for up to 20 Amazon US product ASINs. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Frank-overview#inspect) |
| [`amazon/ranked-keywords`](../models/amazon/ranked-keywords.md) | List search keywords for which a specific Amazon product ranks using its ASIN. | [$0.42–$2.1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=amazon%2Franked-keywords#inspect) |
| [`amazon/ratings`](../models/amazon/ratings.md) | Look up product ratings, star distributions, and review feedback summaries for an Amazon product using its URL or ASIN. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fratings#inspect) |
| [`amazon/reviews`](../models/amazon/reviews.md) | Pull customer reviews for any Amazon product by ASIN or URL: rating, title, text, date, and verified-buyer badge. | [variable (reference: $0.016)](https://sandbaseai.github.io/cli/?model=amazon%2Freviews#inspect) |
| [`amazon/search`](../models/amazon/search.md) | Search Amazon by keyword: organic results with ASIN, title, price, old price, rating, reviews, Prime and delivery info, plus sponsored… | [$0.015 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fsearch#inspect) |
| [`amazon/search-products`](../models/amazon/search-products.md) | Search Amazon marketplace products by keyword or ASIN with country, sort, condition, Prime-only, deals, and page controls. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=amazon%2Fsearch-products#inspect) |
| [`amazon/seller`](../models/amazon/seller.md) | Look up one Amazon seller by seller ID and get its name, star rating, positive feedback percentage, feedback counts for the last 30 days,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=amazon%2Fseller#inspect) |
| [`amazon/seller-products`](../models/amazon/seller-products.md) | List one Amazon seller's storefront by seller ID, a page at a time, and get ASIN, title, price, list price, rating, reviews count, image,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=amazon%2Fseller-products#inspect) |
| [`amazon/seller-reviews`](../models/amazon/seller-reviews.md) | List customer feedback entries and ratings for an Amazon US merchant using a seller ID. Results return newest first with up to five… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=amazon%2Fseller-reviews#inspect) |

## Quick start

[Preview `amazon/asins` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon%2Fasins) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/asins", "asins": ["B09G9FPHY6"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
