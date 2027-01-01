# Brooks Running API: 8 endpoints with pricing and code examples

Call 8 Brooks Running endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`brooksrunning/browse-category`](../models/brooksrunning/browse-category.md) | When you have a category id such as mens-shoes-road-running-shoes (the category URL path with slashes replaced by hyphens, or a group_id… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fbrowse-category#inspect) |
| [`brooksrunning/list-products`](../models/brooksrunning/list-products.md) | Enumerate the whole US catalog (a few hundred masters) to feed product_detail; use search_products or browse_category for relevance-ranked… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Flist-products#inspect) |
| [`brooksrunning/product-detail`](../models/brooksrunning/product-detail.md) | One known pid (from search_products, browse_category, list_products or a brooksrunning.com PDP URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fproduct-detail#inspect) |
| [`brooksrunning/product-questions`](../models/brooksrunning/product-questions.md) | Questions people asked about a pid and the answers Brooks or other customers gave. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fproduct-questions#inspect) |
| [`brooksrunning/product-reviews`](../models/brooksrunning/product-reviews.md) | Customer opinions and fit feedback for a pid. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fproduct-reviews#inspect) |
| [`brooksrunning/review-summary`](../models/brooksrunning/review-summary.md) | Aggregate rating and fit information for a pid; cheaper than paging product_reviews. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Freview-summary#inspect) |
| [`brooksrunning/search-products`](../models/brooksrunning/search-products.md) | Start here for a free-text query such as 'ghost' or 'trail shoes'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fsearch-products#inspect) |
| [`brooksrunning/suggest`](../models/brooksrunning/suggest.md) | Get query autocomplete suggestions and matching product previews for Brooks Running search boxes using a text prefix and optional result… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brooksrunning%2Fsuggest#inspect) |

## Quick start

[Preview `brooksrunning/browse-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=brooksrunning%2Fbrowse-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brooksrunning/browse-category", "category_id": "mens-shoes-road-running-shoes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
