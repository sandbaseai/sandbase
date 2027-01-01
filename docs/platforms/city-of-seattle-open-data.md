# City of Seattle Open Data API: 3 endpoints with pricing and code examples

Call 3 City of Seattle Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-seattle/contractor-activity`](../models/data-seattle/contractor-activity.md) | Who is most active in Seattle for a permit type, area or period; market share of contractors. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-seattle%2Fcontractor-activity#inspect) |
| [`data-seattle/get-permit`](../models/data-seattle/get-permit.md) | A permit number from search_permits, an SDCI link or a document, when every published detail is needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-seattle%2Fget-permit#inspect) |
| [`data-seattle/search-permits`](../models/data-seattle/search-permits.md) | Permit history at an address, a contractor's jobs, new permits or land use decisions since a date, large projects above a value. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-seattle%2Fsearch-permits#inspect) |

## Quick start

[Preview `data-seattle/contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-seattle%2Fcontractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-seattle/contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
