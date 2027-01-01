# noon API: 3 endpoints with pricing and code examples

Call 3 noon endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`noon/browse-category`](../models/noon/browse-category.md) | Enumerate products of a known noon category or brand, follow breadcrumbs from a product, or list a category's facet values. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=noon%2Fbrowse-category#inspect) |
| [`noon/get-product`](../models/noon/get-product.md) | Read the price, availability, specifications and ratings of a specific noon product, after search_products or browse_category returned its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=noon%2Fget-product#inspect) |
| [`noon/search-products`](../models/noon/search-products.md) | Find noon products by keyword, compare prices across sellers' offers in a category, or discover facet codes for filtering. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=noon%2Fsearch-products#inspect) |

## Quick start

[Preview `noon/browse-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=noon%2Fbrowse-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "noon/browse-category", "category_path": "home-and-kitchen/home-appliances-31235/small-appliances"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
