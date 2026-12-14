# WIPO API: 5 endpoints with pricing and code examples

Call 5 WIPO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`wipo/get-coverage`](../models/wipo/get-coverage.md) | To list the office codes accepted by search_trademarks and see how fresh each collection is. | about $0.01 per call |
| [`wipo/get-database-stats`](../models/wipo/get-database-stats.md) | For the size of the database and the distribution of records by office or country. | about $0.01 per call |
| [`wipo/get-trademark`](../models/wipo/get-trademark.md) | After search_trademarks, with a result's st13. | about $0.01 per call |
| [`wipo/search-trademarks`](../models/wipo/search-trademarks.md) | Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record. | about $0.01 per call |
| [`wipo/suggest-terms`](../models/wipo/suggest-terms.md) | To expand a goods/services keyword before search_trademarks. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-coverage"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
