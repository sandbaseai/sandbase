# TikTok Shop API: 8 endpoints with pricing and code examples

Call 8 TikTok Shop endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tiktok-shop/categories`](../models/tiktok-shop/categories.md) | List the TikTok Shop category tree for a market: top-level categories with ids, slugs, and images, each with its child categories. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fcategories#inspect) |
| [`tiktok-shop/creator`](../models/tiktok-shop/creator.md) | TikTok Shop creator performance by handle: GMV range, promoted product count, brand collaborations, follower age/gender/location… | [variable (reference: $0.0055)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fcreator#inspect) |
| [`tiktok-shop/product`](../models/tiktok-shop/product.md) | Fetch TikTok Shop product details (title, price, sales, seller, and ratings) from a product URL. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fproduct#inspect) |
| [`tiktok-shop/product-reviews`](../models/tiktok-shop/product-reviews.md) | Fetch customer reviews for a TikTok Shop product by URL (rating, text, reviewer, country, and verified-buyer flag). | [variable (reference: $0.00095)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fproduct-reviews#inspect) |
| [`tiktok-shop/search`](../models/tiktok-shop/search.md) | Search TikTok Shop products by keyword across 15 countries: price, sales, rating, and seller info per product, in one normalized response. | [variable (reference: $0.00095)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fsearch#inspect) |
| [`tiktok-shop/search-suggestions`](../models/tiktok-shop/search-suggestions.md) | Get TikTok Shop search autocomplete terms for a keyword: the long-tail queries shoppers actually type, for keyword and demand research. | [variable (reference: $0.00095)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fsearch-suggestions#inspect) |
| [`tiktok-shop/shop-products`](../models/tiktok-shop/shop-products.md) | List every product of a TikTok Shop store by URL (title, price, sales, and rating per product plus shop-level stats) with cursor pagination. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fshop-products#inspect) |
| [`tiktok-shop/user-showcase`](../models/tiktok-shop/user-showcase.md) | List the TikTok Shop products a creator showcases (title, price, rating, and sales per product). | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=tiktok-shop%2Fuser-showcase#inspect) |

## Quick start

[Preview `tiktok-shop/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tiktok-shop%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok-shop/categories", "region": "US"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
