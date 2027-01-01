# carsales.com.au API: 7 endpoints with pricing and code examples

Call 7 carsales.com.au endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`carsales-com-au/list-makes`](../models/carsales-com-au/list-makes.md) | Start here to turn a brand name into the `make` slug that list_models, model_overview and owner_reviews take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Flist-makes#inspect) |
| [`carsales-com-au/list-models`](../models/carsales-com-au/list-models.md) | After list_makes, to pick the `model` slug for model_overview, owner_reviews or variant_specs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Flist-models#inspect) |
| [`carsales-com-au/model-overview`](../models/carsales-com-au/model-overview.md) | For a make/model from list_models: pricing, trims and a few live listings in one call; the `badges[].variant_id` feeds variant_specs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Fmodel-overview#inspect) |
| [`carsales-com-au/owner-reviews`](../models/carsales-com-au/owner-reviews.md) | Owner sentiment and ratings for a vehicle; use `year` to narrow, since the page inlines at most 10 reviews. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Fowner-reviews#inspect) |
| [`carsales-com-au/related-articles`](../models/carsales-com-au/related-articles.md) | Recent carsales editorial coverage of a vehicle; takes display names (`Toyota`, `RAV4`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Frelated-articles#inspect) |
| [`carsales-com-au/stock-for-sale`](../models/carsales-com-au/stock-for-sale.md) | A quick look at what is for sale for a make/model with real listing ids; takes display names (`Toyota`, `RAV4`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Fstock-for-sale#inspect) |
| [`carsales-com-au/variant-specs`](../models/carsales-com-au/variant-specs.md) | After model_overview: take `badges[].variant_id` (or the badge `url`) to read the variant's complete specs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsales-com-au%2Fvariant-specs#inspect) |

## Quick start

[Preview `carsales-com-au/list-makes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=carsales-com-au%2Flist-makes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "carsales-com-au/list-makes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
