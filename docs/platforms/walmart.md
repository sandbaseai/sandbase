# Walmart API: 11 endpoints with pricing and code examples

Call 11 Walmart endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`walmart/bestsellers`](../models/walmart/bestsellers.md) | List ranked bestseller products for a specific Walmart US category. Provide a category ID and an optional page token to navigate up to 25… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=walmart%2Fbestsellers#inspect) |
| [`walmart/categories`](../models/walmart/categories.md) | List categories from the Walmart US store taxonomy one level at a time using an optional category identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=walmart%2Fcategories#inspect) |
| [`walmart/category-products`](../models/walmart/category-products.md) | List product listings from a Walmart US category by category identifier, with options to sort and paginate through results. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=walmart%2Fcategory-products#inspect) |
| [`walmart/product`](../models/walmart/product.md) | Fetch a Walmart product page by URL and get full product details (title, price, availability, ratings, images, and specs) in one… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=walmart%2Fproduct#inspect) |
| [`walmart/product-reviews`](../models/walmart/product-reviews.md) | Get Walmart product reviews by product ID: overall rating, ratings histogram, top positive and negative reviews, and paginated review text… | [$0.015 per call](https://sandbaseai.github.io/cli/?model=walmart%2Fproduct-reviews#inspect) |
| [`walmart/scrape/product`](../models/walmart/scrape/product.md) | Extract structured data from a Walmart product page URL: name, current and list price, stock, delivery estimate, ratings and seller details. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=walmart%2Fscrape%2Fproduct#inspect) |
| [`walmart/search`](../models/walmart/search.md) | Search Walmart products by keyword with price, rating, reviews, seller and fulfillment badges, plus sorting, price filters and pagination. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=walmart%2Fsearch#inspect) |
| [`walmart/search-suggest`](../models/walmart/search-suggest.md) | Get search autocomplete suggestions and their rankings from the Walmart US store based on a partial keyword query. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=walmart%2Fsearch-suggest#inspect) |
| [`walmart/seller`](../models/walmart/seller.md) | Get a Walmart marketplace seller page by seller ID, with seller profile, rating, review count and the seller's product listings. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=walmart%2Fseller#inspect) |
| [`walmart/seller-products`](../models/walmart/seller-products.md) | List products sold by a specific Walmart Marketplace seller using their seller ID. Results include product identifiers, titles, prices,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=walmart%2Fseller-products#inspect) |
| [`walmart/store`](../models/walmart/store.md) | Look up details for a physical Walmart store by its store number. Returns location coordinates, physical address, contact details, retail… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=walmart%2Fstore#inspect) |

## Quick start

[Preview `walmart/bestsellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=walmart%2Fbestsellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "walmart/bestsellers", "category_id": "3944"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
