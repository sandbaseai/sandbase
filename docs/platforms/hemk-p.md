# Hemköp API: 9 endpoints with pricing and code examples

Call 9 Hemköp endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hemkop-se/get-category-tree`](../models/hemkop-se/get-category-tree.md) | Discover category paths for list_category_products when you do not have one from a product breadcrumb. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fget-category-tree#inspect) |
| [`hemkop-se/get-product`](../models/hemkop-se/get-product.md) | One known product from search_products, list_category_products, list_store_offers or a pasted hemkop.se/produkt/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fget-product#inspect) |
| [`hemkop-se/get-recipe`](../models/hemkop-se/get-recipe.md) | Full recipe from a search_recipes id or a hemkop.se/recept/ URL slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fget-recipe#inspect) |
| [`hemkop-se/get-store`](../models/hemkop-se/get-store.md) | Details for a store id from search_stores. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fget-store#inspect) |
| [`hemkop-se/list-category-products`](../models/hemkop-se/list-category-products.md) | Browse an assortment (all milk, all coffee) instead of searching by keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Flist-category-products#inspect) |
| [`hemkop-se/list-store-offers`](../models/hemkop-se/list-store-offers.md) | What is on offer this week at a given store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Flist-store-offers#inspect) |
| [`hemkop-se/search-products`](../models/hemkop-se/search-products.md) | Start here for a Swedish grocery price lookup: find a product code, then get_product for full details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fsearch-products#inspect) |
| [`hemkop-se/search-recipes`](../models/hemkop-se/search-recipes.md) | Find a recipe id for get_recipe. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fsearch-recipes#inspect) |
| [`hemkop-se/search-stores`](../models/hemkop-se/search-stores.md) | Get a store_id for list_store_offers or get_store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hemkop-se%2Fsearch-stores#inspect) |

## Quick start

[Preview `hemkop-se/get-category-tree` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hemkop-se%2Fget-category-tree) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hemkop-se/get-category-tree"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
