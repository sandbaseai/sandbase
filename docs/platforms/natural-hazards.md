# Natural Hazards API: 20 endpoints with pricing and code examples

Call 20 Natural Hazards endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Natural Hazards in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Natural%20Hazards%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`natural-hazards/airport-briefing`](../models/natural-hazards/airport-briefing.md) | Look up current weather observations and terminal forecasts for an airport using its IATA or ICAO code. Returns raw and parsed METAR and… | [$0.001249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairport-briefing#inspect) |
| [`natural-hazards/airport-weather`](../models/natural-hazards/airport-weather.md) | Get current METAR weather observations or TAF forecasts for up to 20 airport locations specified by ICAO code. | [$0.010188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairport-weather#inspect) |
| [`natural-hazards/airports`](../models/natural-hazards/airports.md) | Search worldwide airports, heliports, and landing strips by name, code, country, or facility type. Returns geographic coordinates,… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairports#inspect) |
| [`natural-hazards/aviation-hazards`](../models/natural-hazards/aviation-hazards.md) | List active SIGMET and AIRMET advisories or nearby pilot weather reports filtered by hazard type, bulletin scope, or airport station code. | [$0.058791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Faviation-hazards#inspect) |
| [`natural-hazards/earthquake-detail`](../models/natural-hazards/earthquake-detail.md) | Get seismic metrics, shaking intensity, and event metadata for an individual earthquake using its unique event identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquake-detail#inspect) |
| [`natural-hazards/earthquake-stats`](../models/natural-hazards/earthquake-stats.md) | Get earthquake counts grouped by magnitude range and alert status over recent days or a defined date window. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquake-stats#inspect) |
| [`natural-hazards/earthquakes`](../models/natural-hazards/earthquakes.md) | Search global earthquake records by magnitude, location, alert level, and date range. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquakes#inspect) |
| [`natural-hazards/event-categories`](../models/natural-hazards/event-categories.md) | List the classification categories for natural hazards, providing identifiers and definitions for filtering event feeds. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fevent-categories#inspect) |
| [`natural-hazards/japan-areas`](../models/natural-hazards/japan-areas.md) | List meteorological forecast areas across Japan along with their standard regional area codes. Filter entries by Japanese or English names… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-areas#inspect) |
| [`natural-hazards/japan-forecast`](../models/natural-hazards/japan-forecast.md) | Retrieve three-day weather, wind, and wave forecasts in Japanese for specific regions across Japan using a six-digit regional code. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-forecast#inspect) |
| [`natural-hazards/japan-quake-detail`](../models/natural-hazards/japan-quake-detail.md) | Get seismic intensity levels by prefecture, epicenter details, and tsunami advisories for a specific Japanese earthquake using its report… | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-quake-detail#inspect) |
| [`natural-hazards/japan-quakes`](../models/natural-hazards/japan-quakes.md) | List recent earthquake reports across Japan with intensity measurements, with options to filter by epicenter keyword and minimum magnitude. | [$0.048 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-quakes#inspect) |
| [`natural-hazards/japan-volcanoes`](../models/natural-hazards/japan-volcanoes.md) | List active volcanic eruption warnings across Japan with alert levels and affected municipalities using optional Japanese keywords and… | [$0.018479 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-volcanoes#inspect) |
| [`natural-hazards/japan-warnings`](../models/natural-hazards/japan-warnings.md) | Look up active weather warnings and advisories in force for a specific area of Japan using its six-digit region code. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-warnings#inspect) |
| [`natural-hazards/natural-events`](../models/natural-hazards/natural-events.md) | List active and concluded natural hazard events including wildfires, storms, volcanoes, and sea ice. Filter by category, open or closed… | [$0.048 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fnatural-events#inspect) |
| [`natural-hazards/nearby-airports`](../models/natural-hazards/nearby-airports.md) | List the closest airports to a specified geographic coordinate pair, ordered by distance. | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fnearby-airports#inspect) |
| [`natural-hazards/significant-earthquakes`](../models/natural-hazards/significant-earthquakes.md) | List earthquakes classified as significant by the USGS across a designated timeframe such as the past hour, day, week, or month. Filter… | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fsignificant-earthquakes#inspect) |
| [`natural-hazards/space-weather`](../models/natural-hazards/space-weather.md) | Retrieve recent space weather alert messages or storm scales from yesterday to three days ahead. | [$0.020897 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fspace-weather#inspect) |
| [`natural-hazards/space-weather-summary`](../models/natural-hazards/space-weather-summary.md) | Get current space weather conditions including solar storm scales, solar wind speed, the planetary Kp index, and recent alert summaries… | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fspace-weather-summary#inspect) |
| [`natural-hazards/tsunami-earthquakes`](../models/natural-hazards/tsunami-earthquakes.md) | List earthquakes flagged by the USGS for potential oceanic association based on lookback days and minimum magnitude thresholds. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=natural-hazards%2Ftsunami-earthquakes#inspect) |

## Quick start

[Preview `natural-hazards/airport-briefing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=natural-hazards%2Fairport-briefing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/airport-briefing", "airport_code": "PVG"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
