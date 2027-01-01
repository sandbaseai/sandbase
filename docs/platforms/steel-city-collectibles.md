# Steel City Collectibles API: 5 endpoints with pricing and code examples

Call 5 Steel City Collectibles endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`steelcitycollectibles/get-product`](../models/steelcitycollectibles/get-product.md) | After search_products, list_category or list_group_breaks with a result's `slug`, or when the user pastes a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steelcitycollectibles%2Fget-product#inspect) |
| [`steelcitycollectibles/list-category`](../models/steelcitycollectibles/list-category.md) | Browse a department instead of searching: 'all 2025 baseball boxes and cases, cheapest first'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steelcitycollectibles%2Flist-category#inspect) |
| [`steelcitycollectibles/list-group-breaks`](../models/steelcitycollectibles/list-group-breaks.md) | For live or upcoming group breaks rather than sealed product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steelcitycollectibles%2Flist-group-breaks#inspect) |
| [`steelcitycollectibles/related-products`](../models/steelcitycollectibles/related-products.md) | After get_product or a listing, with the numeric product `id`, to find the case/box/pack siblings and similar products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steelcitycollectibles%2Frelated-products#inspect) |
| [`steelcitycollectibles/search-products`](../models/steelcitycollectibles/search-products.md) | Start here for a product or set name ('2025 topps chrome baseball', 'pokemon prismatic evolutions'). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steelcitycollectibles%2Fsearch-products#inspect) |

## Quick start

[Preview `steelcitycollectibles/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=steelcitycollectibles%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steelcitycollectibles/get-product", "slug": "2026-leaf-spectacular-baseball-hobby-box"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
