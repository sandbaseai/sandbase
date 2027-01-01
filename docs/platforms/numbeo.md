# Numbeo API: 6 endpoints with pricing and code examples

Call 6 Numbeo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`numbeo/get-city-cost-of-living`](../models/numbeo/get-city-cost-of-living.md) | Per-item prices, rent and salary for a city, optionally converted to a currency of your choice. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Fget-city-cost-of-living#inspect) |
| [`numbeo/get-city-indices`](../models/numbeo/get-city-indices.md) | Get city quality-of-life scores, safety ratings, and purchasing power indices using a city name or city ID, complete with numeric values… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Fget-city-indices#inspect) |
| [`numbeo/get-country-cost-of-living`](../models/numbeo/get-country-cost-of-living.md) | National-level prices and the list of a country's cities Numbeo ranks (each with its city_slug for the detail functions). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Fget-country-cost-of-living#inspect) |
| [`numbeo/list-city-rankings`](../models/numbeo/list-city-rankings.md) | Get city cost of living rankings with comparative indices for rent, groceries, and purchasing power. Filter by country, UN region, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Flist-city-rankings#inspect) |
| [`numbeo/list-country-rankings`](../models/numbeo/list-country-rankings.md) | Compare countries' cost-of-living indices or find a country's rank. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Flist-country-rankings#inspect) |
| [`numbeo/search-cities`](../models/numbeo/search-cities.md) | First step when you only know a city name: resolve it to a city_id, then pass city_id to get_city_indices, get_city_cost_of_living or use… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=numbeo%2Fsearch-cities#inspect) |

## Quick start

[Preview `numbeo/get-city-cost-of-living` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=numbeo%2Fget-city-cost-of-living) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "numbeo/get-city-cost-of-living", "city": "Berlin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
