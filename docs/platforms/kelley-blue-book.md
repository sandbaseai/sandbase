# Kelley Blue Book API: 3 endpoints with pricing and code examples

Call 3 Kelley Blue Book endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kbb/lease-deals`](../models/kbb/lease-deals.md) | Get Kelley Blue Book's current list of best lease deals near your ZIP code, with vehicle, monthly payment, down payment, term and expiry. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=kbb%2Flease-deals#inspect) |
| [`kbb/obd-codes`](../models/kbb/obd-codes.md) | Retrieve OBD-II diagnostic trouble code descriptions from KBB. Currently supports powertrain (P) codes only. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=kbb%2Fobd-codes#inspect) |
| [`kbb/years`](../models/kbb/years.md) | Retrieve all available vehicle model years from Kelley Blue Book in one round trip. Returns an array of integer years in descending order,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=kbb%2Fyears#inspect) |

## Quick start

[Preview `kbb/lease-deals` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kbb%2Flease-deals) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kbb/lease-deals"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
