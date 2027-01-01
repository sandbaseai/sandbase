# Open Topo Data Elevation API API: 2 endpoints with pricing and code examples

Call 2 Open Topo Data Elevation API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`api-opentopodata/get-elevation`](../models/api-opentopodata/get-elevation.md) | Get the elevation of a single point using ETOPO1, SRTM, ASTER, or another public DEM dataset. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=api-opentopodata%2Fget-elevation#inspect) |
| [`api-opentopodata/get-elevations-batch`](../models/api-opentopodata/get-elevations-batch.md) | Query elevations for multiple points or an elevation profile in one API call. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=api-opentopodata%2Fget-elevations-batch#inspect) |

## Quick start

[Preview `api-opentopodata/get-elevation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=api-opentopodata%2Fget-elevation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "api-opentopodata/get-elevation", "lat": 10, "lon": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
