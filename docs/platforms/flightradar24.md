# Flightradar24 API: 1 endpoints with pricing and code examples

Call 1 Flightradar24 endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flightradar24/flights`](../models/flightradar24/flights.md) | Get live flights from Flightradar24 by airport, flight number, airline, aircraft type or map bounds, with position, altitude, speed, route… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=flightradar24%2Fflights#inspect) |

## Quick start

[Preview `flightradar24/flights` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flightradar24%2Fflights) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flightradar24/flights", "airport": "AUS"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
