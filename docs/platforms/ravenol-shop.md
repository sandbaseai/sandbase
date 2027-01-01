# Ravenol Shop API: 7 endpoints with pricing and code examples

Call 7 Ravenol Shop endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ravenol-shop-de/find-vehicle-types`](../models/ravenol-shop-de/find-vehicle-types.md) | Search vehicle entries by text query and category to get matching brands, models, production year ranges, and unique vehicle type… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Ffind-vehicle-types#inspect) |
| [`ravenol-shop-de/get-product`](../models/ravenol-shop-de/get-product.md) | Get specifications, datasheets, pack sizes, and availability for lubricants from ravenol-shop.de using an article ID, order number, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Fget-product#inspect) |
| [`ravenol-shop-de/get-vehicle-oil-recommendations`](../models/ravenol-shop-de/get-vehicle-oil-recommendations.md) | After find_vehicle_types: which RAVENOL oils and fluids the shop recommends for a specific engine type, with fill quantities. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Fget-vehicle-oil-recommendations#inspect) |
| [`ravenol-shop-de/list-category`](../models/ravenol-shop-de/list-category.md) | List products, packaging options, and breadcrumb structures from ravenol-shop.de category pages using a category URL with optional… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Flist-category#inspect) |
| [`ravenol-shop-de/related-products`](../models/ravenol-shop-de/related-products.md) | Alternatives or companions for a product you already have the detail URL of (same category or often-bought-together items). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Frelated-products#inspect) |
| [`ravenol-shop-de/search-products`](../models/ravenol-shop-de/search-products.md) | Start here to find a RAVENOL product by name, oil type, viscosity (`5W-30`) or specification and get its detail URL / article_id for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Fsearch-products#inspect) |
| [`ravenol-shop-de/suggest-terms`](../models/ravenol-shop-de/suggest-terms.md) | Turn a partial or uncertain product name into the terms the shop's own search suggests, then call search_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ravenol-shop-de%2Fsuggest-terms#inspect) |

## Quick start

[Preview `ravenol-shop-de/find-vehicle-types` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ravenol-shop-de%2Ffind-vehicle-types) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ravenol-shop-de/find-vehicle-types", "query": "Golf VII"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
