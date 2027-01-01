# Mercado Libre Argentina API: 4 endpoints with pricing and code examples

Call 4 Mercado Libre Argentina endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mercadolibre-com-ar/get-category`](../models/mercadolibre-com-ar/get-category.md) | Inspecting a Mercado Libre Argentina category's active item volume, subcategory tree, or required product specification attributes. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=mercadolibre-com-ar%2Fget-category#inspect) |
| [`mercadolibre-com-ar/get-locations`](../models/mercadolibre-com-ar/get-locations.md) | Resolving official Mercado Libre Argentina state and city IDs for regional catalog or classifieds filtering. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=mercadolibre-com-ar%2Fget-locations#inspect) |
| [`mercadolibre-com-ar/get-site-overview`](../models/mercadolibre-com-ar/get-site-overview.md) | Discovering Mercado Libre Argentina root category IDs, currencies, and accepted payment methods. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=mercadolibre-com-ar%2Fget-site-overview#inspect) |
| [`mercadolibre-com-ar/search-domains`](../models/mercadolibre-com-ar/search-domains.md) | Mapping a product query or title to the exact Mercado Libre Argentina category ID, domain ID, and inferred brand/spec attributes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mercadolibre-com-ar%2Fsearch-domains#inspect) |

## Quick start

[Preview `mercadolibre-com-ar/get-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mercadolibre-com-ar%2Fget-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercadolibre-com-ar/get-category", "category_id": "MLA1055"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
