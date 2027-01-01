# Etsy API: 12 endpoints with pricing and code examples

Call 12 Etsy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`etsy/category-listings`](../models/etsy/category-listings.md) | List product listings from a specified Etsy category path. Returns item titles, URLs, current and original pricing, shop identifiers,… | [variable (reference: $0.00107)](https://sandbaseai.github.io/cli/?model=etsy%2Fcategory-listings#inspect) |
| [`etsy/listing`](../models/etsy/listing.md) | You have a listing id or an etsy.com/listing/{id}/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etsy%2Flisting#inspect) |
| [`etsy/listing-variations`](../models/etsy/listing-variations.md) | A listing shows has_variation_pricing or you need the option values a buyer can pick. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etsy%2Flisting-variations#inspect) |
| [`etsy/product`](../models/etsy/product.md) | Look up one Etsy listing by id and get its price, images, description, rating, reviews count, shop, category, variations, stock, ship-from… | [variable (reference: $0.00187)](https://sandbaseai.github.io/cli/?model=etsy%2Fproduct#inspect) |
| [`etsy/reviews`](../models/etsy/reviews.md) | List customer feedback and ratings for a specific Etsy storefront using its shop name or URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=etsy%2Freviews#inspect) |
| [`etsy/search`](../models/etsy/search.md) | Search Etsy listings by keyword, the same results an Etsy search or /market page shows, with optional sort, price range and page, and get… | [variable (reference: $0.0009)](https://sandbaseai.github.io/cli/?model=etsy%2Fsearch#inspect) |
| [`etsy/search-suggestions`](../models/etsy/search-suggestions.md) | Expand or normalize a shopping query before looking for listings elsewhere. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etsy%2Fsearch-suggestions#inspect) |
| [`etsy/shop`](../models/etsy/shop.md) | Look up one Etsy shop by name and get its id, location, sales, active listings, rating, reviews count, followers, description, logo and… | [variable (reference: $0.0009)](https://sandbaseai.github.io/cli/?model=etsy%2Fshop#inspect) |
| [`etsy/shop-listings`](../models/etsy/shop-listings.md) | List one Etsy shop's active listings by shop name, a page at a time, and get title, price, original price and image for each listing in… | [variable (reference: $0.0009)](https://sandbaseai.github.io/cli/?model=etsy%2Fshop-listings#inspect) |
| [`etsy/shop-reviews`](../models/etsy/shop-reviews.md) | List customer reviews for an Etsy shop by shop name, sorted newest first. Each record includes the star rating, review text, reviewer… | [variable (reference: $0.00203)](https://sandbaseai.github.io/cli/?model=etsy%2Fshop-reviews#inspect) |
| [`etsy/shop-sections`](../models/etsy/shop-sections.md) | You have a shop_id from a listing and want the shop's catalog structure and active listing counts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etsy%2Fshop-sections#inspect) |
| [`etsy/similar-listings`](../models/etsy/similar-listings.md) | Fan out from one known listing to related listings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etsy%2Fsimilar-listings#inspect) |

## Quick start

[Preview `etsy/category-listings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=etsy%2Fcategory-listings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/category-listings", "category": "jewelry/necklaces"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
