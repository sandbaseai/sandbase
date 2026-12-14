# INPI API: 7 endpoints with pricing and code examples

Call 7 INPI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`inpi/get-company`](../models/inpi/get-company.md) | When the 9-digit SIREN is known (from search_companies or a trademark holder's identifier). | about $0.01 per call |
| [`inpi/get-design`](../models/inpi/get-design.md) | When a design id from search_designs is known. | about $0.01 per call |
| [`inpi/get-patent`](../models/inpi/get-patent.md) | When the publication number with its country prefix is known. | about $0.01 per call |
| [`inpi/get-trademarks`](../models/inpi/get-trademarks.md) | After search_trademarks, or when the office code + application number is known. | about $0.01 per call |
| [`inpi/search-designs`](../models/inpi/search-designs.md) | Find designs by product name or applicant; chain `items[].id` into get_design. | about $0.01 per call |
| [`inpi/search-patents`](../models/inpi/search-patents.md) | Find patents by keyword, applicant or inventor; chain `items[].id` into get_patent. | about $0.01 per call |
| [`inpi/search-trademarks`](../models/inpi/search-trademarks.md) | Find trademarks by name, owner or Nice class, e.g. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-company", "siren": "900088022"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
