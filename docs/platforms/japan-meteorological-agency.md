# Japan Meteorological Agency API: 4 endpoints with pricing and code examples

Call 4 Japan Meteorological Agency endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jma-go-jp/get-forecast`](../models/jma-go-jp/get-forecast.md) | Get weather forecasts, precipitation probabilities, wind and wave conditions, and regional overviews for Japan by providing a six-digit… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=jma-go-jp%2Fget-forecast#inspect) |
| [`jma-go-jp/get-warnings`](../models/jma-go-jp/get-warnings.md) | Checking active meteorological warnings, special warnings, and advisories for a Japanese prefecture. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=jma-go-jp%2Fget-warnings#inspect) |
| [`jma-go-jp/list-areas`](../models/jma-go-jp/list-areas.md) | Finding the 6-digit JMA area code for a Japanese prefecture or city before calling get_forecast or get_warnings. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=jma-go-jp%2Flist-areas#inspect) |
| [`jma-go-jp/list-earthquakes`](../models/jma-go-jp/list-earthquakes.md) | Checking recent seismic activity in Japan with epicenter names, magnitudes, maximum JMA seismic intensities, and timestamps. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=jma-go-jp%2Flist-earthquakes#inspect) |

## Quick start

[Preview `jma-go-jp/get-forecast` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jma-go-jp%2Fget-forecast) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jma-go-jp/get-forecast"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
