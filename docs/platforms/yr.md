# Yr API: 7 endpoints with pricing and code examples

Call 7 Yr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yr-no/forecast`](../models/yr-no/forecast.md) | Forecast weather for any Yr location worldwide. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fforecast#inspect) |
| [`yr-no/location`](../models/yr-no/location.md) | Resolve or verify a location id (a 410 from the source is reported as not_found) and see which resources (forecast, observations, coast,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Flocation#inspect) |
| [`yr-no/nearby-stations`](../models/yr-no/nearby-stations.md) | Before reading observations for a place: see which station Yr will use, how far away it is, and pick a station id (5-*) to pin… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fnearby-stations#inspect) |
| [`yr-no/nowcast`](../models/yr-no/nowcast.md) | Compare observed station precipitation with what the radar sees right now, or answer 'will it rain in the next hour'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fnowcast#inspect) |
| [`yr-no/observations`](../models/yr-no/observations.md) | Actual measured precipitation, temperature, wind, humidity and snow depth. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fobservations#inspect) |
| [`yr-no/search-locations`](../models/yr-no/search-locations.md) | Turn a place name or a lat/lon into a Yr location id before calling any other function. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fsearch-locations#inspect) |
| [`yr-no/warnings`](../models/yr-no/warnings.md) | Current severe-weather warnings for Norway and its sea areas. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yr-no%2Fwarnings#inspect) |

## Quick start

[Preview `yr-no/forecast` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yr-no%2Fforecast) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yr-no/forecast", "location_id": "1-73738", "resolution": "daily"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
