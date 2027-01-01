# Turo API: 3 endpoints with pricing and code examples

Call 3 Turo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`turo/filters`](../models/turo/filters.md) | Read Turo's public US vehicle-type, sort and fuel labels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=turo%2Ffilters#inspect) |
| [`turo/search`](../models/turo/search.md) | Search US Turo rentals around coordinates with optional make, vehicle type and sort. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=turo%2Fsearch#inspect) |
| [`turo/vehicle`](../models/turo/vehicle.md) | Read one public US Turo vehicle URL: identity, listing status, location, specifications, rating and indicative daily price. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=turo%2Fvehicle#inspect) |

## Quick start

[Preview `turo/filters` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=turo%2Ffilters) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "turo/filters"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
