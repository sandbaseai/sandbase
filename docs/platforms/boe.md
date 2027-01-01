# BOE API: 3 endpoints with pricing and code examples

Call 3 BOE endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`boe-es/daily-summary`](../models/boe-es/daily-summary.md) | Listing official publications, laws, appointments, or mercantile notices published on a specific date in BOE or BORME. | variable (reference: $0.002) |
| [`boe-es/get-legislation`](../models/boe-es/get-legislation.md) | Looking up the title, rank, department, effective date, consolidation status, and ELI/HTML URLs of a specific Spanish law. | variable (reference: $0.002) |
| [`boe-es/list-legislation`](../models/boe-es/list-legislation.md) | Browsing or paginating consolidated Spanish laws updated within a date window. | variable (reference: $0.002) |

## Quick start

[Preview `boe-es/daily-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=boe-es%2Fdaily-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boe-es/daily-summary", "date": "20250102"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
