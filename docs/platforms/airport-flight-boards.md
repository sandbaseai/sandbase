# Airport Flight Boards API: 1 endpoints with pricing and code examples

Call 1 Airport Flight Boards endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`airportinfo-live/flight-status`](../models/airportinfo-live/flight-status.md) | Status, delay, cancellation or diversion of a specific flight into or out of a given airport on a given day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=airportinfo-live%2Fflight-status#inspect) |

## Quick start

[Preview `airportinfo-live/flight-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=airportinfo-live%2Fflight-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airportinfo-live/flight-status", "flight": "BA117"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
