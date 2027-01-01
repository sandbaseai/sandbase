# U-Haul API: 4 endpoints with pricing and code examples

Call 4 U-Haul endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`uhaul/get-location`](../models/uhaul/get-location.md) | You have an `entity_id` from `list_locations` (or a pasted uhaul.com/Locations/.../{id}/ URL) and need the location's profile. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uhaul%2Fget-location#inspect) |
| [`uhaul/get-location-reviews`](../models/uhaul/get-location-reviews.md) | You have a location `entity_id` and want its customer feedback. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uhaul%2Fget-location-reviews#inspect) |
| [`uhaul/search-truck-rates`](../models/uhaul/search-truck-rates.md) | The caller wants truck sizes, prices or availability for a move between two places or around one place on a date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uhaul%2Fsearch-truck-rates#inspect) |
| [`uhaul/suggest-locations`](../models/uhaul/suggest-locations.md) | Normalise a free-text place into the exact `pickup_location` / `dropoff_location` string before calling `search_truck_rates`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uhaul%2Fsuggest-locations#inspect) |

## Quick start

[Preview `uhaul/get-location` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=uhaul%2Fget-location) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uhaul/get-location", "entity_id": "002131"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
