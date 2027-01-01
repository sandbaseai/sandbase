# FlightAware API: 1 endpoints with pricing and code examples

Call 1 FlightAware endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flightaware/flights-status`](../models/flightaware/flights-status.md) | Get one flight's status by flight number and date: scheduled, estimated and actual times, delay, gates, cancelled or diverted, and for a… | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=flightaware%2Fflights-status#inspect) |

## Quick start

[Preview `flightaware/flights-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flightaware%2Fflights-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flightaware/flights-status", "ident": "UAL1234"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
