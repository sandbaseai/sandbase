# Trendyol API: 17 endpoints with pricing and code examples

Call 17 Trendyol endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Trendyol in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Trendyol%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`trendyol/bought-together`](../models/trendyol/bought-together.md) | List complementary products bought together with a target Trendyol item using its product URL or ID. | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fbought-together#inspect) |
| [`trendyol/categories`](../models/trendyol/categories.md) | List Trendyol product categories, inspect subcategory hierarchies, or search category names across the catalog tree. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategories#inspect) |
| [`trendyol/category-products`](../models/trendyol/category-products.md) | List products from a specific Trendyol category, brand, or both, sorted by best sellers by default. | [$0.015166 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategory-products#inspect) |
| [`trendyol/category-rankings`](../models/trendyol/category-rankings.md) | List the top 100 products in a Trendyol category ranked by sales, views, saves, or reviews. | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategory-rankings#inspect) |
| [`trendyol/price-history`](../models/trendyol/price-history.md) | Get daily historical listed prices and discount window statistics for a Trendyol product by link or ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fprice-history#inspect) |
| [`trendyol/product-detail`](../models/trendyol/product-detail.md) | Look up full Trendyol product specifications, pricing, seller information, and customer review metrics using a product link or identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fproduct-detail#inspect) |
| [`trendyol/product-offers`](../models/trendyol/product-offers.md) | List all active seller offers for a single Trendyol product sorted from lowest to highest price. Provide a product URL or product ID to… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fproduct-offers#inspect) |
| [`trendyol/questions`](../models/trendyol/questions.md) | List customer inquiries and merchant responses for a specified Trendyol product link or ID. | [$0.008396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fquestions#inspect) |
| [`trendyol/related-products`](../models/trendyol/related-products.md) | List similar products displayed on a Trendyol product page using a product URL or product ID. | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Frelated-products#inspect) |
| [`trendyol/reviews`](../models/trendyol/reviews.md) | Retrieve buyer reviews, star ratings, and aggregate feedback metrics for a given Trendyol product URL or ID. | [$0.012646 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Freviews#inspect) |
| [`trendyol/search`](../models/trendyol/search.md) | Search products on Trendyol's Turkish store by keyword, price range, and sort preference. | [$0.015166 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fsearch#inspect) |
| [`trendyol/search-facets`](../models/trendyol/search-facets.md) | Get available search filters and associated product counts for any search keyword on Trendyol. Filter options include brands, categories,… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fsearch-facets#inspect) |
| [`trendyol/shop-info`](../models/trendyol/shop-info.md) | Look up public profile information for a Trendyol merchant using a store ID or store URL. | [$0.006583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-info#inspect) |
| [`trendyol/shop-product-reviews`](../models/trendyol/shop-product-reviews.md) | List product reviews across all items sold by a Trendyol store using a shop ID or store URL. Returns review text, scores, timestamps,… | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-product-reviews#inspect) |
| [`trendyol/shop-products`](../models/trendyol/shop-products.md) | List products sold by a specific Trendyol merchant, with options to filter by keyword and price range. | [$0.015166 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-products#inspect) |
| [`trendyol/shop-reviews`](../models/trendyol/shop-reviews.md) | Retrieve buyer ratings and reviews for a Trendyol store's customer service and delivery performance using a store ID or link. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-reviews#inspect) |
| [`trendyol/trending-keywords`](../models/trendyol/trending-keywords.md) | List current trending search terms on Trendyol in Turkey in ranked order, with an optional limit parameter. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=trendyol%2Ftrending-keywords#inspect) |

## Quick start

[Preview `trendyol/bought-together` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trendyol%2Fbought-together) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/bought-together", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
