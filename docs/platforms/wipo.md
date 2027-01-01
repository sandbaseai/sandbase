# WIPO API: 5 endpoints with pricing and code examples

Call 5 WIPO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`wipo/get-coverage`](../models/wipo/get-coverage.md) | To list the office codes accepted by search_trademarks and see how fresh each collection is. | variable (reference: $0.01) |
| [`wipo/get-database-stats`](../models/wipo/get-database-stats.md) | For the size of the database and the distribution of records by office or country. | variable (reference: $0.01) |
| [`wipo/get-trademark`](../models/wipo/get-trademark.md) | After search_trademarks, with a result's st13. | variable (reference: $0.01) |
| [`wipo/search-trademarks`](../models/wipo/search-trademarks.md) | Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record. | variable (reference: $0.01) |
| [`wipo/suggest-terms`](../models/wipo/suggest-terms.md) | To expand a goods/services keyword before search_trademarks. | variable (reference: $0.01) |

## Quick start

[Preview `wipo/get-coverage` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wipo%2Fget-coverage) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-coverage"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
