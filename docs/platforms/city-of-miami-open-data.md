# City of Miami Open Data API: 3 endpoints with pricing and code examples

Call 3 City of Miami Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`datahub-miamigis-opendata-arcgis/contractor-activity`](../models/datahub-miamigis-opendata-arcgis/contractor-activity.md) | Who is most active in Miami for a kind of work or period, or contractor market share; then search_permits with contractor for one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datahub-miamigis-opendata-arcgis%2Fcontractor-activity#inspect) |
| [`datahub-miamigis-opendata-arcgis/get-permit`](../models/datahub-miamigis-opendata-arcgis/get-permit.md) | A permit number from search_permits or a City document, when every published detail is needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datahub-miamigis-opendata-arcgis%2Fget-permit#inspect) |
| [`datahub-miamigis-opendata-arcgis/search-permits`](../models/datahub-miamigis-opendata-arcgis/search-permits.md) | Permits at a Miami address or folio, one contractor's Miami permits, new construction or roofing activity, or polling for what changed:… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datahub-miamigis-opendata-arcgis%2Fsearch-permits#inspect) |

## Quick start

[Preview `datahub-miamigis-opendata-arcgis/contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=datahub-miamigis-opendata-arcgis%2Fcontractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "datahub-miamigis-opendata-arcgis/contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
