# Statistics Canada API: 7 endpoints with pricing and code examples

Call 7 Statistics Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`statcan/changed-tables`](../models/statcan/changed-tables.md) | To see what was published on a given day, or to check whether a table was refreshed before re-reading it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Fchanged-tables#inspect) |
| [`statcan/daily-release`](../models/statcan/daily-release.md) | To read or cite a StatCan release (CPI, Labour Force Survey, GDP) as published, and to find the tables behind it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Fdaily-release#inspect) |
| [`statcan/daily-releases`](../models/statcan/daily-releases.md) | To see what Statistics Canada released most recently. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Fdaily-releases#inspect) |
| [`statcan/search-tables`](../models/statcan/search-tables.md) | Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a table number; then… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Fsearch-tables#inspect) |
| [`statcan/table-data`](../models/statcan/table-data.md) | To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Ftable-data#inspect) |
| [`statcan/table-metadata`](../models/statcan/table-metadata.md) | After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table number pasted from a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Ftable-metadata#inspect) |
| [`statcan/vector-data`](../models/statcan/vector-data.md) | Pull time series observations and metadata for up to 50 Statistics Canada vectors using vector IDs, date ranges, or recent period counts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=statcan%2Fvector-data#inspect) |

## Quick start

[Preview `statcan/changed-tables` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=statcan%2Fchanged-tables) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/changed-tables", "date": "2026-10-23"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
