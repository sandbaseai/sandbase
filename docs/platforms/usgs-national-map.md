# USGS National Map API: 3 endpoints with pricing and code examples

Call 3 USGS National Map endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nationalmap/get-elevation`](../models/nationalmap/get-elevation.md) | Looking up the exact ground elevation in meters or feet for any U.S. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nationalmap%2Fget-elevation#inspect) |
| [`nationalmap/list-datasets`](../models/nationalmap/list-datasets.md) | Discovering dataset tags (such as US Topo or 3DEP Elevation) and metadata before searching for downloadable National Map products. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nationalmap%2Flist-datasets#inspect) |
| [`nationalmap/search-products`](../models/nationalmap/search-products.md) | Finding downloadable GeoTIFF, GeoPDF, or LAZ geospatial tiles for a specific dataset, bounding box, or search query. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nationalmap%2Fsearch-products#inspect) |

## Quick start

[Preview `nationalmap/get-elevation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nationalmap%2Fget-elevation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nationalmap/get-elevation", "latitude": 45.533062, "longitude": -107.392493}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
