# Capterra API: 4 endpoints with pricing and code examples

Call 4 Capterra endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`capterra/category-products`](../models/capterra/category-products.md) | Retrieve products listed within a specific software category. Returns product names, numeric IDs, URL slugs, and full URLs. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=capterra%2Fcategory-products#inspect) |
| [`capterra/product-details`](../models/capterra/product-details.md) | Retrieve detailed information about a specific software product, including description, overall rating, review count, and feature list.… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=capterra%2Fproduct-details#inspect) |
| [`capterra/product-reviews`](../models/capterra/product-reviews.md) | Pull Capterra software reviews for any product: overall and sub-ratings, pros and cons, reviewer job title, company size, and industry as… | [variable (reference: $0.0077)](https://sandbaseai.github.io/cli/?model=capterra%2Fproduct-reviews#inspect) |
| [`capterra/search-software`](../models/capterra/search-software.md) | Search for software products by keyword. Returns matching products with name, numeric ID, URL slug, and full URL. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=capterra%2Fsearch-software#inspect) |

## Quick start

[Preview `capterra/category-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=capterra%2Fcategory-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "capterra/category-products", "category_slug": "accounting"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
