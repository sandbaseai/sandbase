# Open-Meteo Previous Model Runs API: pricing, parameters and code examples

`open-meteo/previous-runs` · data API · Open-Meteo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/open-meteo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=open-meteo%2Fprevious-runs#inspect)

**Price:** $0.0001 per call · **Modes:** sync

Weather forecasts from earlier model runs for the same coordinates, to compare how forecasts changed day by day.

## Pricing

- **$0.0001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=open-meteo%2Fprevious-runs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=open-meteo%2Fprevious-runs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "open-meteo/previous-runs", "latitude": "52.52", "longitude": "13.41", "hourly": "temperature_2m_previous_day1", "forecast_days": 1}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('open-meteo/previous-runs', {'latitude': '52.52', 'longitude': '13.41', 'hourly': 'temperature_2m_previous_day1', 'forecast_days': 1})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("open-meteo/previous-runs", {
  "latitude": "52.52",
  "longitude": "13.41",
  "hourly": "temperature_2m_previous_day1",
  "forecast_days": 1
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "open-meteo/previous-runs", sandbase.Params{
		"latitude": "52.52",
		"longitude": "13.41",
		"hourly": "temperature_2m_previous_day1",
		"forecast_days": 1,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/open-meteo/previous-runs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `daily` | string |  | Comma-separated list of daily aggregation variables to return. Requires `timezone`. Common values: `temperature_2m_max`, `temperature_2m_min`, `temperature_2m_mean`, `precipitation_sum`, `rain_sum`, `snowfall_sum`,…  |
| `hourly` | string |  | Comma-separated list of hourly variables to return. Common values: `temperature_2m`, `relative_humidity_2m`, `dew_point_2m`, `apparent_temperature`, `precipitation`, `rain`, `showers`, `snowfall`, `weather_code`,…  |
| `models` | string |  | Comma-separated forecast models. Default best match.  |
| `end_date` | string |  | End of the interval, `yyyy-mm-dd` (ISO 8601).  |
| `latitude` | string | yes | WGS84 latitude of the location. Multiple coordinates can be comma-separated.  |
| `timezone` | string |  | IANA time zone name (e.g. `Europe/Berlin`) or `auto` to resolve from coordinates. Defaults to `GMT`.  |
| `longitude` | string | yes | WGS84 longitude of the location (negative for the Americas). Multiple coordinates can be comma-separated.  |
| `past_days` | integer |  | Number of past days to include (0-92). Default 0. default `0` |
| `start_date` | string |  | Start of the interval, `yyyy-mm-dd` (ISO 8601).  |
| `timeformat` | string |  | Time output format. Default `iso8601`. one of: `iso8601`, `unixtime`; default `"iso8601"` |
| `forecast_days` | integer |  | Number of forecast days to return (0-16). Default 7. default `7` |
| `cell_selection` | string |  | Grid-cell preference for the coordinate. Default `land`. one of: `land`, `sea`, `nearest`; default `"land"` |
| `wind_speed_unit` | string |  | Wind speed unit. Default `kmh`. one of: `kmh`, `ms`, `mph`, `kn`; default `"kmh"` |
| `temperature_unit` | string |  | Temperature unit. Default `celsius`. one of: `celsius`, `fahrenheit`; default `"celsius"` |
| `precipitation_unit` | string |  | Precipitation unit. Default `mm`. one of: `mm`, `inch`; default `"mm"` |

## Details

Returns weather forecasts that earlier model runs produced for a coordinate, so you can see what was predicted one or more days ahead. It needs `latitude` and `longitude`, plus the variables you want in `hourly` or `daily`.

### Use cases

- Compare the `temperature_2m` forecast made one day ahead with the forecast from other lead times to see how much it shifted.
- Check how stable a precipitation forecast was for a planned outdoor event in a given city.
- Build a chart of forecast error by lead time for a single location.
- Test whether a `previous_day` forecast would have given a different result for a past decision.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/open-meteo/previous-runs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"latitude": "52.52", "longitude": "13.41", "hourly": "temperature_2m_previous_day1", "forecast_days": 1}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `latitude` | string | Yes | WGS84 latitude of the location. Multiple coordinates can be comma-separated. |
| `longitude` | string | Yes | WGS84 longitude of the location (negative for the Americas). Multiple coordinates can be comma-separated. |
| `cell_selection` | string | No | Grid-cell preference for the coordinate. Default `land`. |
| `daily` | string | No | Comma-separated list of daily aggregation variables to return. Requires `timezone`. Common values: `temperature_2m_max`, `temperature_2m_min`, `temperature_2m_mean`, `precipitation_sum`, `rain_sum`, `snowfall_sum`, `weat |
| `end_date` | string | No | End of the interval, `yyyy-mm-dd` (ISO 8601). |
| `forecast_days` | integer | No | Number of forecast days to return (0-16). Default 7. |
| `hourly` | string | No | Comma-separated list of hourly variables to return. Common values: `temperature_2m`, `relative_humidity_2m`, `dew_point_2m`, `apparent_temperature`, `precipitation`, `rain`, `showers`, `snowfall`, `weather_code`, `pressu |
| `models` | string | No | Comma-separated forecast models. Default best match. |
| `past_days` | integer | No | Number of past days to include (0-92). Default 0. |
| `precipitation_unit` | string | No | Precipitation unit. Default `mm`. |
| `start_date` | string | No | Start of the interval, `yyyy-mm-dd` (ISO 8601). |
| `temperature_unit` | string | No | Temperature unit. Default `celsius`. |
| `timeformat` | string | No | Time output format. Default `iso8601`. |
| `timezone` | string | No | IANA time zone name (e.g. `Europe/Berlin`) or `auto` to resolve from coordinates. Defaults to `GMT`. |
| `wind_speed_unit` | string | No | Wind speed unit. Default `kmh`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "elevation": 38.0,
  "generationtime_ms": 7.387995719909668,
  "hourly": {
    "temperature_2m_previous_day1": [
      6.9
    ],
    "time": [
      "2026-11-03T00:00"
    ]
  },
  "hourly_units": {
    "temperature_2m_previous_day1": "°C",
    "time": "iso8601"
  },
  "latitude": 52.512604,
  "longitude": 13.419517,
  "timezone": "GMT",
  "timezone_abbreviation": "GMT",
  "utc_offset_seconds": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `hourly.time` | Hour timestamps for each value, in the format given by `hourly_units.time` (`iso8601` here). They are in the response `timezone`. |
| `hourly.temperature_2m_previous_day1` | Hourly temperature at 2 m as forecast one day earlier. Each value lines up with the same index in `hourly.time`. The name follows the requested variable, so other variables appear under their own names. |
| `hourly_units.temperature_2m_previous_day1` | Unit of the hourly temperature values, `°C` in this response. |
| `latitude / longitude` | Coordinates of the grid cell used for the forecast. They can differ slightly from the coordinates you sent. |
| `elevation` | Elevation of the selected grid cell, in the same call result as the coordinates. |
| `timezone / timezone_abbreviation` | Time zone used for the timestamps. It is `GMT` here because no `timezone` was sent. |
| `utc_offset_seconds` | Offset of the response time zone from UTC, in seconds. |
| `generationtime_ms` | Time the server took to produce the response, in milliseconds. |

### Notes

- Add `_previous_day1` and similar suffixes to a variable name, for example `temperature_2m_previous_day1`, to ask for an earlier run. Use the same pattern in `daily`, for example `temperature_2m_max_previous_day1`.
- `daily` needs `timezone`. Use an IANA name such as `Europe/Berlin` or `auto`.
- Choose the time range with `forecast_days` and `past_days`, or with `start_date` and `end_date` in `yyyy-mm-dd` format.
- For current forecasts without lead-time suffixes, call [Open-Meteo Weather Forecast](forecast.md). For past forecasts stored by date range, see [Open-Meteo Historical Forecast](historical-forecast.md).

### Pricing

$0.0001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/open-meteo/previous-runs.json`](../../../catalog/models/open-meteo/previous-runs.json) · Store page: https://www.sandbase.ai/model/open-meteo/previous-runs
