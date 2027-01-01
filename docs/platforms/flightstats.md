# FlightStats API: 1 endpoints with pricing and code examples

Call 1 FlightStats endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flightstats/flight-status`](../models/flightstats/flight-status.md) | Status, delay, gate or diversion of a specific flight. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flightstats%2Fflight-status#inspect) |

## Quick start

[Preview `flightstats/flight-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flightstats%2Fflight-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flightstats/flight-status", "flight": "BA285"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
