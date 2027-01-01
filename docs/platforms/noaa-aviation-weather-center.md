# NOAA Aviation Weather Center API: 4 endpoints with pricing and code examples

Call 4 NOAA Aviation Weather Center endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aviationweather/get-metar`](../models/aviationweather/get-metar.md) | Checking current airport weather conditions (temperature, dewpoint, wind, visibility, altimeter, flight category, clouds, raw METAR) for… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aviationweather%2Fget-metar#inspect) |
| [`aviationweather/get-station`](../models/aviationweather/get-station.md) | Resolving an airport or weather reporting station's ICAO/IATA/FAA/WMO codes, name, coordinates, elevation, state, country, and supported… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aviationweather%2Fget-station#inspect) |
| [`aviationweather/get-taf`](../models/aviationweather/get-taf.md) | Retrieving airport terminal weather forecasts (valid period, forecast segments, wind, visibility, clouds, and raw TAF text) for ICAO… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aviationweather%2Fget-taf#inspect) |
| [`aviationweather/list-sigmets`](../models/aviationweather/list-sigmets.md) | Monitoring active en-route aviation weather hazards such as turbulence, icing, volcanic ash, or convective activity across international… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aviationweather%2Flist-sigmets#inspect) |

## Quick start

[Preview `aviationweather/get-metar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aviationweather%2Fget-metar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aviationweather/get-metar", "ids": "KJFK"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
