# USGS Earthquake Catalog API: 2 endpoints with pricing and code examples

Call 2 USGS Earthquake Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`earthquake-usgs/event`](../models/earthquake-usgs/event.md) | Look up one known earthquake's authoritative parameters and impact estimates: how strong the shaking was, the PAGER alert and whether… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=earthquake-usgs%2Fevent#inspect) |
| [`earthquake-usgs/search`](../models/earthquake-usgs/search.md) | Find earthquakes (or other seismic events) in a time window, region or magnitude range: recent significant quakes, a historical sequence,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=earthquake-usgs%2Fsearch#inspect) |

## Quick start

[Preview `earthquake-usgs/event` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=earthquake-usgs%2Fevent) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "earthquake-usgs/event", "id": "us6000jllz"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
