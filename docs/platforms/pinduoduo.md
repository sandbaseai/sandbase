# Pinduoduo API: 17 endpoints with pricing and code examples

Call 17 Pinduoduo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Pinduoduo in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Pinduoduo%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pinduoduo/categories`](../models/pinduoduo/categories.md) | List Pinduoduo product categories arranged in a flattened three-level hierarchy. Filter by a top-level category identifier to inspect a… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fcategories#inspect) |
| [`pinduoduo/category-products`](../models/pinduoduo/category-products.md) | List Pinduoduo products within a designated category, returning pricing tiers, sales metrics, and merchant details. | [$0.008334 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fcategory-products#inspect) |
| [`pinduoduo/channel-feed`](../models/pinduoduo/channel-feed.md) | List product listings from a specific Pinduoduo channel section using its channel identifier. Returns paginated product details including… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fchannel-feed#inspect) |
| [`pinduoduo/channels`](../models/pinduoduo/channels.md) | List navigation sections and subsection hierarchies across Pinduoduo channels with an optional result limit. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fchannels#inspect) |
| [`pinduoduo/flash-sales`](../models/pinduoduo/flash-sales.md) | List active limited-time flash sale products from Pinduoduo with an optional result count limit. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fflash-sales#inspect) |
| [`pinduoduo/home-feed`](../models/pinduoduo/home-feed.md) | List products featured on the standard Pinduoduo mobile home page using page tokens for pagination. | [$0.015 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fhome-feed#inspect) |
| [`pinduoduo/live-ranking`](../models/pinduoduo/live-ranking.md) | List currently active broadcast rooms on the Pinduoduo live channel with viewer metrics and shop identifiers. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Flive-ranking#inspect) |
| [`pinduoduo/product-detail`](../models/pinduoduo/product-detail.md) | Retrieve detailed product information, pricing tiers, stock levels, and SKU specifications from Pinduoduo using a product ID or link. | [$0.008334 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fproduct-detail#inspect) |
| [`pinduoduo/reviews`](../models/pinduoduo/reviews.md) | List buyer reviews for a specific Pinduoduo product by product ID or product URL, with options to filter by review type or tag. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Freviews#inspect) |
| [`pinduoduo/search`](../models/pinduoduo/search.md) | Search for products on Pinduoduo by keyword and retrieve product listings with pricing, sales estimates, and shop identifiers. Supports… | [$0.008334 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsearch#inspect) |
| [`pinduoduo/search-suggest`](../models/pinduoduo/search-suggest.md) | Get search autocomplete suggestions and trending query tags from Pinduoduo for a given text prefix. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsearch-suggest#inspect) |
| [`pinduoduo/selection-categories`](../models/pinduoduo/selection-categories.md) | List Pinduoduo selection categories and promotional classifications across multiple tiers, with an optional record limit. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fselection-categories#inspect) |
| [`pinduoduo/shop-info`](../models/pinduoduo/shop-info.md) | Retrieve profile information, follower counts, sales volume labels, and category catalogs for a Pinduoduo shop using its shop ID or store… | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fshop-info#inspect) |
| [`pinduoduo/shop-products`](../models/pinduoduo/shop-products.md) | Lists products on sale from a specific Pinduoduo shop using its shop ID or store URL. | [$0.008334 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fshop-products#inspect) |
| [`pinduoduo/subsidy-check`](../models/pinduoduo/subsidy-check.md) | Look up whether specific Pinduoduo products participate in the Ten Billion Subsidy programme using product IDs or product links. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsubsidy-check#inspect) |
| [`pinduoduo/subsidy-products`](../models/pinduoduo/subsidy-products.md) | List products featured in the Pinduoduo Ten Billion Subsidy section with optional item truncation. Accepts an optional limit parameter to… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsubsidy-products#inspect) |
| [`pinduoduo/trending-searches`](../models/pinduoduo/trending-searches.md) | List the trending search keywords displayed under the Pinduoduo search box along with their ranking and search box placeholder text. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=pinduoduo%2Ftrending-searches#inspect) |

## Quick start

[Preview `pinduoduo/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pinduoduo%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
