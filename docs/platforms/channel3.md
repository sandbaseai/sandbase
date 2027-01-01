# Channel3 API: 22 endpoints with pricing and code examples

Call 22 Channel3 endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Channel3 in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Channel3%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`channel3-catalog/brands-list`](../models/channel3-catalog/brands-list.md) | Use to see the leading brands in a category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fbrands-list#inspect) |
| [`channel3-catalog/brands-search`](../models/channel3-catalog/brands-search.md) | Use to turn a brand name into the Channel3 brand id the product filters take. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fbrands-search#inspect) |
| [`channel3-catalog/categories-all`](../models/channel3-catalog/categories-all.md) | Use to walk Channel3's category taxonomy, starting from the roots. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fcategories-all#inspect) |
| [`channel3-catalog/categories-details`](../models/channel3-catalog/categories-details.md) | Use to read a category's children and the attributes its products carry. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fcategories-details#inspect) |
| [`channel3-catalog/categories-search`](../models/channel3-catalog/categories-search.md) | Use to turn words into the category slug the product filters take. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fcategories-search#inspect) |
| [`channel3-catalog/merchants-get`](../models/channel3-catalog/merchants-get.md) | Use to check one retailer's coverage from its domain or Channel3 id. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fmerchants-get#inspect) |
| [`channel3-catalog/merchants-search`](../models/channel3-catalog/merchants-search.md) | Use to check whether Channel3 covers a retailer and to get the website id the product filters take. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fmerchants-search#inspect) |
| [`channel3-catalog/products-browse`](../models/channel3-catalog/products-browse.md) | Use for a grid of a brand's, a retailer's or a category's top products when there is no search phrase. | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fproducts-browse#inspect) |
| [`channel3-catalog/products-lookup`](../models/channel3-catalog/products-lookup.md) | Use to turn a product page URL into structured product data: price, availability, brand, images and offers. | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fproducts-lookup#inspect) |
| [`channel3-catalog/products-search`](../models/channel3-catalog/products-search.md) | Use to find products to buy across retailers from a description, or products that look like an image (pass image_url). | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fproducts-search#inspect) |
| [`channel3-catalog/products-search-by-image`](../models/channel3-catalog/products-search-by-image.md) | Use when you have a photo or product image and want products that look like it. | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fproducts-search-by-image#inspect) |
| [`channel3/brands`](../models/channel3/brands.md) | List top brands, optionally only those selling given categories, with cursor paging. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fbrands#inspect) |
| [`channel3/brands-search`](../models/channel3/brands-search.md) | Find brands by name or keyword, optionally within categories, to filter product searches. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fbrands-search#inspect) |
| [`channel3/browse`](../models/channel3/browse.md) | Page through products for a set of brands, retailers or categories, with offers. | [$0.007 per call](https://sandbaseai.github.io/cli/?model=channel3%2Fbrowse#inspect) |
| [`channel3/categories`](../models/channel3/categories.md) | List product categories page by page, optionally only the top-level ones. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fcategories#inspect) |
| [`channel3/categories-search`](../models/channel3/categories-search.md) | Find product categories by keyword or meaning, to filter product searches by slug. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fcategories-search#inspect) |
| [`channel3/image-search`](../models/channel3/image-search.md) | Find products across retailers that match an image URL, with offers. | [$0.007 per call](https://sandbaseai.github.io/cli/?model=channel3%2Fimage-search#inspect) |
| [`channel3/lookup`](../models/channel3/lookup.md) | Resolve a retailer product-page URL to a canonical product with offers and variants. | [$0.007 per call](https://sandbaseai.github.io/cli/?model=channel3%2Flookup#inspect) |
| [`channel3/search`](../models/channel3/search.md) | Search products across retailers by text or image URL, with offers and pagination. | [$0.007 per call](https://sandbaseai.github.io/cli/?model=channel3%2Fsearch#inspect) |
| [`channel3/similar`](../models/channel3/similar.md) | Find products similar to a given product, in the same category, with offers. | [$0.007 per call](https://sandbaseai.github.io/cli/?model=channel3%2Fsimilar#inspect) |
| [`channel3/websites`](../models/channel3/websites.md) | List top retailers, optionally only those selling given categories, with cursor paging. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fwebsites#inspect) |
| [`channel3/websites-search`](../models/channel3/websites-search.md) | Find retailers by name or domain, optionally within categories, to filter product search. | [$0 per run](https://sandbaseai.github.io/cli/?model=channel3%2Fwebsites-search#inspect) |

## Quick start

[Preview `channel3-catalog/brands-list` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=channel3-catalog%2Fbrands-list) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3-catalog/brands-list"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
