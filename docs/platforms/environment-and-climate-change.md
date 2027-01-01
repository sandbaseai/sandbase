# Environment and Climate Change API: 9 endpoints with pricing and code examples

Call 9 Environment and Climate Change endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`api-weather-gc-ca/air-quality`](../models/api-weather-gc-ca/air-quality.md) | Is the air quality safe today in a Canadian city, wildfire smoke, AQHI forecast. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fair-quality#inspect) |
| [`api-weather-gc-ca/city-weather`](../models/api-weather-gc-ca/city-weather.md) | Weather now and the forecast for a Canadian city or a coordinate in Canada. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fcity-weather#inspect) |
| [`api-weather-gc-ca/climate-daily`](../models/api-weather-gc-ca/climate-daily.md) | Past weather for a date or period at a Canadian station: how cold was it on a day, rainfall last month. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fclimate-daily#inspect) |
| [`api-weather-gc-ca/climate-monthly`](../models/api-weather-gc-ca/climate-monthly.md) | Get monthly climate summaries, normals, temperature extremes, and precipitation totals by ECCC station ID, filtered by start and end month. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fclimate-monthly#inspect) |
| [`api-weather-gc-ca/climate-normals`](../models/api-weather-gc-ca/climate-normals.md) | Typical climate of a place by month: normal January temperature, average annual snowfall, frost-free period. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fclimate-normals#inspect) |
| [`api-weather-gc-ca/climate-stations`](../models/api-weather-gc-ca/climate-stations.md) | Find the Climate ID for climate_daily, climate_monthly or climate_normals, or see which stations have data for a period. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fclimate-stations#inspect) |
| [`api-weather-gc-ca/find-cities`](../models/api-weather-gc-ca/find-cities.md) | Before city_weather when the user names a place loosely or you need every forecast location near a point. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Ffind-cities#inspect) |
| [`api-weather-gc-ca/marine-forecast`](../models/api-weather-gc-ca/marine-forecast.md) | Boating or shipping weather on Canadian coastal waters and the Great Lakes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fmarine-forecast#inspect) |
| [`api-weather-gc-ca/weather-alerts`](../models/api-weather-gc-ca/weather-alerts.md) | Is there a weather warning for this place or province right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather-gc-ca%2Fweather-alerts#inspect) |

## Quick start

[Preview `api-weather-gc-ca/air-quality` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=api-weather-gc-ca%2Fair-quality) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "api-weather-gc-ca/air-quality", "location_id": "FEUZB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
