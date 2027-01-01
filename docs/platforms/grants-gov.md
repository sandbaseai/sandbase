# Grants.gov API: 3 endpoints with pricing and code examples

Call 3 Grants.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`grants/detail`](../models/grants/detail.md) | Full Grants.gov opportunity record by stable numeric ID: eligibility, funding amounts, deadlines, amendments, attachments. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=grants%2Fdetail#inspect) |
| [`grants/facets`](../models/grants/facets.md) | Filter vocabularies with live hit counts: statuses, agency codes (with sub-agencies), eligibility codes, funding categories and instruments. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=grants%2Ffacets#inspect) |
| [`grants/search`](../models/grants/search.md) | Search Grants.gov funding opportunities by keyword, agency, status, eligibility, funding category, assistance listing and posted-date… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=grants%2Fsearch#inspect) |

## Quick start

[Preview `grants/detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=grants%2Fdetail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "grants/detail", "opportunity_id": "363779"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
