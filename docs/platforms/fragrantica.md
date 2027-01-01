# Fragrantica API: 4 endpoints with pricing and code examples

Call 4 Fragrantica endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fragrantica/brand-perfumes`](../models/fragrantica/brand-perfumes.md) | Finding a perfume by brand and name, or ranking a brand's perfumes by how much they are reviewed. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=fragrantica%2Fbrand-perfumes#inspect) |
| [`fragrantica/brands`](../models/fragrantica/brands.md) | Finding how Fragrantica writes a brand before calling brand_perfumes. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=fragrantica%2Fbrands#inspect) |
| [`fragrantica/perfume`](../models/fragrantica/perfume.md) | Notes, accords, perfumer or overall rating of a perfume whose Fragrantica address or id is known. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=fragrantica%2Fperfume#inspect) |
| [`fragrantica/reviews`](../models/fragrantica/reviews.md) | What wearers say about a perfume and how long it lasts for them. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=fragrantica%2Freviews#inspect) |

## Quick start

[Preview `fragrantica/brand-perfumes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fragrantica%2Fbrand-perfumes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fragrantica/brand-perfumes", "brand": "Creed"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
