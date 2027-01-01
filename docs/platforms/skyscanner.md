# Skyscanner API: 4 endpoints with pricing and code examples

Call 4 Skyscanner endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`skyscanner/autocomplete`](../models/skyscanner/autocomplete.md) | Search for Skyscanner location suggestions including airports, cities, countries, and landmarks based on a text query. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=skyscanner%2Fautocomplete#inspect) |
| [`skyscanner/car-rental`](../models/skyscanner/car-rental.md) | Search car rental options across suppliers on Skyscanner using location identifiers and travel dates. Returns vehicle specifications,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=skyscanner%2Fcar-rental#inspect) |
| [`skyscanner/flights`](../models/skyscanner/flights.md) | Search flight itineraries, schedules, and ticket rates across travel agencies and airlines. Requires departure and arrival place… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=skyscanner%2Fflights#inspect) |
| [`skyscanner/hotels`](../models/skyscanner/hotels.md) | Search hotel listings, property details, and partner room rates for specific travel dates using Skyscanner location identifiers. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=skyscanner%2Fhotels#inspect) |

## Quick start

[Preview `skyscanner/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=skyscanner%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skyscanner/autocomplete", "q": "New York"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
