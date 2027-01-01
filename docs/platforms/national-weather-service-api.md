# National Weather Service API API: 4 endpoints with pricing and code examples

Call 4 National Weather Service API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`api-weather/alert`](../models/api-weather/alert.md) | Read the full text of an alert returned by alerts_active or alerts_history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather%2Falert#inspect) |
| [`api-weather/observations`](../models/api-weather/observations.md) | Readings from the last hours or days at a station (temperature, wind, rain, pressure every few minutes to hourly). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather%2Fobservations#inspect) |
| [`api-weather/observations-latest`](../models/api-weather/observations-latest.md) | What is the weather right now (observed temperature, wind, humidity, conditions) at this field, parcel or point, or at a known station… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather%2Fobservations-latest#inspect) |
| [`api-weather/stations`](../models/api-weather/stations.md) | Which observation stations are near this field or in this state, and their ids for observations and observations_latest; or resolve known… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-weather%2Fstations#inspect) |

## Quick start

[Preview `api-weather/alert` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=api-weather%2Falert) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "api-weather/alert", "id": "urn:oid:2.49.0.1.840.0.54c55d6453185bf21e82229f097e92614ee6ff6c.001.1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
