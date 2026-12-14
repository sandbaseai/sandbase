# Recherche d'entreprises API: 3 endpoints with pricing and code examples

Call 3 Recherche d'entreprises endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`recherche-entreprises/get-company`](../models/recherche-entreprises/get-company.md) | Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call. | about $0.01 per call |
| [`recherche-entreprises/search-companies`](../models/recherche-entreprises/search-companies.md) | Screening and prospect lists of French companies: e.g. | about $0.01 per call |
| [`recherche-entreprises/search-near-point`](../models/recherche-entreprises/search-near-point.md) | Local market mapping: which companies operate establishments around an address or coordinates, e.g. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recherche-entreprises/get-company"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
