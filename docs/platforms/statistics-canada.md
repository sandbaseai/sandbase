# Statistics Canada API: 7 endpoints with pricing and code examples

Call 7 Statistics Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`statcan/changed-tables`](../models/statcan/changed-tables.md) | To see what was published on a given day, or to check whether a table was refreshed before re-reading it. | about $0.01 per call |
| [`statcan/daily-release`](../models/statcan/daily-release.md) | To read or cite a StatCan release (CPI, Labour Force Survey, GDP) as published, and to find the tables behind it. | about $0.01 per call |
| [`statcan/daily-releases`](../models/statcan/daily-releases.md) | To see what Statistics Canada released most recently. | about $0.01 per call |
| [`statcan/search-tables`](../models/statcan/search-tables.md) | Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a table number; then… | about $0.01 per call |
| [`statcan/table-data`](../models/statcan/table-data.md) | To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts. | about $0.01 per call |
| [`statcan/table-metadata`](../models/statcan/table-metadata.md) | After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table number pasted from a… | about $0.01 per call |
| [`statcan/vector-data`](../models/statcan/vector-data.md) | When a vector id is already known (from table_data, a StatCan page or a citation), e.g. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/changed-tables", "date": "2026-10-23"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
