# EIA API: 3 endpoints with pricing and code examples

Call 3 EIA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eia/data`](../models/eia/data.md) | One page of observations from an EIA route (`<route>/data`) at a frequency, filtered by facet codes and a period range, sorted, with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eia%2Fdata#inspect) |
| [`eia/facet-values`](../models/eia/facet-values.md) | List every value of one facet on a route (for example `sectorid` on `electricity/retail-sales`, or `series` on `petroleum/pri/spt`) with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eia%2Ffacet-values#inspect) |
| [`eia/routes`](../models/eia/routes.md) | Navigate the EIA API v2 route hierarchy. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eia%2Froutes#inspect) |

## Quick start

[Preview `eia/data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eia%2Fdata) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eia/data", "frequency": "daily", "route": "petroleum/pri/spt"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
