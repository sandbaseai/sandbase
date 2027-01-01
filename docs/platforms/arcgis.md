# ArcGIS API: 3 endpoints with pricing and code examples

Call 3 ArcGIS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`arcgis/describe-layer`](../models/arcgis/describe-layer.md) | Before query_layer: find the right layer id in a service and the exact field names and codes for a where clause (zoning codes, flood zone… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=arcgis%2Fdescribe-layer#inspect) |
| [`arcgis/query-layer`](../models/arcgis/query-layer.md) | Search public ArcGIS layers using layer URLs, SQL where clauses, or coordinates to return tabular attribute records and WGS84 GeoJSON… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=arcgis%2Fquery-layer#inspect) |
| [`arcgis/search-datasets`](../models/arcgis/search-datasets.md) | Find which public ArcGIS layer holds the data (a county's parcels or zoning, FEMA flood zones, a park's trails, a city's permits) and get… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=arcgis%2Fsearch-datasets#inspect) |

## Quick start

[Preview `arcgis/describe-layer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=arcgis%2Fdescribe-layer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arcgis/describe-layer", "url": "https://services5.arcgis.com/7weheFjxuNkGGiZi/arcgis/rest/services/USA_Flood_Hazard_Areas_view/FeatureServer/0"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
