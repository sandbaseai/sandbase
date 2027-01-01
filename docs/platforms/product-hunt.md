# Product Hunt API: 10 endpoints with pricing and code examples

Call 10 Product Hunt endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`product-hunt/category-posts`](../models/product-hunt/category-posts.md) | List recent product launches for a specific Product Hunt category. Requires a valid category slug and accepts an optional result count… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-hunt%2Fcategory-posts#inspect) |
| [`product-hunt/comments`](../models/product-hunt/comments.md) | List discussion comments and threads from a Product Hunt post or product page. Supply a target Product Hunt URL and optional pagination… | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=product-hunt%2Fcomments#inspect) |
| [`product-hunt/leaderboard`](../models/product-hunt/leaderboard.md) | Get the top 50 Product Hunt launches for a specific week, month, or year. Accepts an optional date string and period type, defaulting to… | [$0.037188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-hunt%2Fleaderboard#inspect) |
| [`product-hunt/post-detail`](../models/product-hunt/post-detail.md) | Get the current vote count, status, and metadata for an individual Product Hunt launch using its numeric post ID. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-hunt%2Fpost-detail#inspect) |
| [`product-hunt/profile`](../models/product-hunt/profile.md) | Get profile metadata, launch details, and community ratings for a Product Hunt listing using its page URL. | [$0.004167 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-hunt%2Fprofile#inspect) |
| [`product-hunt/reviews`](../models/product-hunt/reviews.md) | Retrieve star ratings, user feedback, pros, and cons for products on Product Hunt using a product URL. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=product-hunt%2Freviews#inspect) |
| [`product-hunt/trending`](../models/product-hunt/trending.md) | List trending products from Product Hunt over a selectable lookback window up to 30 days. Results include product names, taglines, URLs,… | [$0.002084–$0.004168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=product-hunt%2Ftrending#inspect) |
| [`producthunt/get-leaderboard`](../models/producthunt/get-leaderboard.md) | Pull ranked Product Hunt launches, upvote totals, comment counts, and maker profiles filtered by date, time period, and topic slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=producthunt%2Fget-leaderboard#inspect) |
| [`producthunt/list-category-products`](../models/producthunt/list-category-products.md) | List products, review counts, and category metadata from Product Hunt by category slug or URL with optional sorting and pagination… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=producthunt%2Flist-category-products#inspect) |
| [`producthunt/search-products`](../models/producthunt/search-products.md) | Search Product Hunt products by keyword query. Get names, taglines, website URLs, review metrics, and follower counts across paginated… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=producthunt%2Fsearch-products#inspect) |

## Quick start

[Preview `product-hunt/category-posts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=product-hunt%2Fcategory-posts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-hunt/category-posts", "category": "developer-tools"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
