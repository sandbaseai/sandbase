# AccuWeather API: 3 endpoints with pricing and code examples

Call 3 AccuWeather endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`accuweather/list-cities`](../models/accuweather/list-cities.md) | List all provinces or major administrative divisions within a country by its ISO 2-letter code. Searches across regional browse pages to… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=accuweather%2Flist-cities#inspect) |
| [`accuweather/search-locations`](../models/accuweather/search-locations.md) | Search for location keys and metadata by query string. Returns matching cities with their AccuWeather location keys, geographic… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=accuweather%2Fsearch-locations#inspect) |
| [`accuweather/weather`](../models/accuweather/weather.md) | Get comprehensive weather data for a city including current conditions, daily and hourly forecasts, alerts, allergens, and radar metadata.… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=accuweather%2Fweather#inspect) |

## Quick start

[Preview `accuweather/list-cities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=accuweather%2Flist-cities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "accuweather/list-cities", "country_code": "US"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
