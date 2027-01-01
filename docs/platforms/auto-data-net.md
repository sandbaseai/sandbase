# Auto-Data.net API: 5 endpoints with pricing and code examples

Call 5 Auto-Data.net endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`auto-data/get-brand-models`](../models/auto-data/get-brand-models.md) | Get all vehicle models for an automotive manufacturer using a brand slug or URL. Filter results by text query and limit the returned model… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=auto-data%2Fget-brand-models#inspect) |
| [`auto-data/get-car-specs`](../models/auto-data/get-car-specs.md) | Reading detailed technical data for a specific vehicle modification URL or car_slug. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=auto-data%2Fget-car-specs#inspect) |
| [`auto-data/get-model-generations`](../models/auto-data/get-model-generations.md) | Get vehicle model generations, production year spans, body styles, and engine modification lists using a model slug or full URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=auto-data%2Fget-model-generations#inspect) |
| [`auto-data/list-brands`](../models/auto-data/list-brands.md) | Discovering brand slugs and numeric brand_id values for get_brand_models or search_cars. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=auto-data%2Flist-brands#inspect) |
| [`auto-data/search-cars`](../models/auto-data/search-cars.md) | Finding vehicle modifications across brands or within a brand matching technical specs such as minimum horsepower, electric/hybrid… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=auto-data%2Fsearch-cars#inspect) |

## Quick start

[Preview `auto-data/get-brand-models` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=auto-data%2Fget-brand-models) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "auto-data/get-brand-models", "brand_slug": "abarth-brand-200"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
