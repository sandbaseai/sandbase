# Campspot API: 5 endpoints with pricing and code examples

Call 5 Campspot endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`campspot/get-park`](../models/campspot/get-park.md) | Details for a park found through search_parks, suggest_locations, list_parks' booking slugs or a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=campspot%2Fget-park#inspect) |
| [`campspot/get-park-availability`](../models/campspot/get-park-availability.md) | After search_parks or get_park, to see which site types and campsites a park has free for given dates and what they cost. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=campspot%2Fget-park-availability#inspect) |
| [`campspot/list-parks`](../models/campspot/list-parks.md) | Enumerate every park on the marketplace or find a park by a word in its slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=campspot%2Flist-parks#inspect) |
| [`campspot/search-parks`](../models/campspot/search-parks.md) | Find parks near a place or coordinates, optionally for a date range and party. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=campspot%2Fsearch-parks#inspect) |
| [`campspot/suggest-locations`](../models/campspot/suggest-locations.md) | Turn free text ('Austin', 'Yellowstone', a park name) into coordinates or a park_id before search_parks or get_park. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=campspot%2Fsuggest-locations#inspect) |

## Quick start

[Preview `campspot/get-park` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=campspot%2Fget-park) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "campspot/get-park", "slug": "rayfordcrossing"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
