# CarGurus API: 6 endpoints with pricing and code examples

Call 6 CarGurus endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`cargurus/get-listing`](../models/cargurus/get-listing.md) | After search_listings, to read the full record of one vehicle. | about $0.01 per call |
| [`cargurus/list-makes`](../models/cargurus/list-makes.md) | To enumerate makes or find a make's id for list_models and search_listings. | about $0.01 per call |
| [`cargurus/list-models`](../models/cargurus/list-models.md) | After list_makes or suggest_vehicles, to pick the model entity_id for search_listings or model_owner_reviews. | about $0.01 per call |
| [`cargurus/model-owner-reviews`](../models/cargurus/model-owner-reviews.md) | Research on a model's owner satisfaction, keyed by the model_id of a search result or suggestion. | about $0.01 per call |
| [`cargurus/search-listings`](../models/cargurus/search-listings.md) | Finding used vehicles for sale near a US ZIP code, comparing prices against CarGurus' market value, or enumerating trims and counts for a… | about $0.01 per call |
| [`cargurus/suggest-vehicles`](../models/cargurus/suggest-vehicles.md) | To turn a vehicle name typed by a user into the entity_id / make_model_trim_paths that search_listings and model_owner_reviews take. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/get-listing"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
