# Printify POD Product & API: 4 endpoints with pricing and code examples

Call 4 Printify POD Product & endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`printify/list-brands`](../models/printify/list-brands.md) | List Printify blank product brands with names, IDs, slugs, and catalog URLs. Filter results by brand name substring and set record limits. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=printify%2Flist-brands#inspect) |
| [`printify/list-categories`](../models/printify/list-categories.md) | Browsing Printify apparel, accessories, and home-living catalog category paths. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=printify%2Flist-categories#inspect) |
| [`printify/list-print-providers`](../models/printify/list-print-providers.md) | Discovering Printify print provider IDs, slugs, names, and profile URLs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=printify%2Flist-print-providers#inspect) |
| [`printify/search-blueprints`](../models/printify/search-blueprints.md) | Finding Printify blueprint IDs, blank brands, product slugs, and catalog URLs by keyword or brand. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=printify%2Fsearch-blueprints#inspect) |

## Quick start

[Preview `printify/list-brands` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=printify%2Flist-brands) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "printify/list-brands"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
